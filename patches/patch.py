#!/usr/bin/env python3
"""Samsung Music 16.2.47.3 (One UI 9.5 beta) port patches.
Lessons from Gallery port: enumerate ALL Samsung framework refs first
(72 stub classes generated from exact call-site signatures), neutralise
sem* methods AND sem* fields on android.* classes, and choose SEM values
by tracing branches: SEM_PLATFORM_INT>=160000 selects SEP 160 series in
SearchCompat; SEM_INT thresholds in app are small (3101/3501), 160000
passes them. Zero was NOT used (Gallery Ged crash).
Manifest: uses-library com.samsung.device required=true blocks install on
non-Samsung -> false. Other Samsung uses-libraries already optional.
No secmedia provider needed: app queries MediaStore directly (no
content://secmedia references in dex).
"""
import os, re, shutil, sys
root = sys.argv[1]
OPTIMIZE = '--no-optimize' not in sys.argv[2:]
manifest = os.path.join(root, 'AndroidManifest.xml')
s = open(manifest).read()
s = s.replace('<uses-library android:name="com.samsung.device" android:required="true"/>',
              '<uses-library android:name="com.samsung.device" android:required="false"/>')
s = re.sub(r'(<uses-feature android:name="com\.samsung[^"]*")/>', r'\1 android:required="false"/>', s)
open(manifest, 'w').write(s)
yml = os.path.join(root, 'apktool.yml')
if os.path.exists(yml):
    y = open(yml).read()
    y = re.sub(r'targetSdkVersion:.*', 'targetSdkVersion: 34', y)
    y = re.sub(r'minSdkVersion:.*', 'minSdkVersion: 28', y)
    open(yml, 'w').write(y)
smali_dirs = sorted(d for d in os.listdir(root) if d.startswith('smali'))
dest = os.path.join(root, smali_dirs[-1])
shutil.copytree(os.path.join(os.path.dirname(__file__), 'stubs'),
                dest, dirs_exist_ok=True)

SEM_FIELD = re.compile(
    r'(?P<indent>[ ]*)sget(?P<obj>-object)? (?P<reg>[vp]\d+), '
    r'Landroid/os/(?:Build\$VERSION|UserHandle);->(?P<field>SEM\w+):[\w/$;]+')

def sem_value(field):
    if field in ('SEM_PLATFORM_INT', 'SEM_INT'):
        return '0x27100'  # 160000 = One UI 7
    if field == 'SEM_FIRST_SDK_INT':
        return '0x22'     # 34
    return '0x0'
SEM_CALL = re.compile(
    r'(?P<indent>[ ]*)invoke-(?:static|virtual|direct|super|interface)'
    r'(?P<range>/range)? \{(?P<regs>[^}]*)\}, '
    r'Landroid/[\w/$]+;->(?P<name>sem\w+)\((?P<params>[^)]*)\)(?P<ret>[\w/\[\];$]+)\n'
    r'(?P<mid>(?:[ ]*\.line \d+\n|[ ]*\n)*)'
    r'(?P<move>[ ]*move-result(?P<wide>-wide|-object)? (?P<mreg>[vp]\d+)\n)?')
# builder-style calls whose result is chained: return the receiver
RETURN_RECEIVER = {'semSetPopOverOptions', 'semSetChooserPopOverPosition',
                   'semAddTag'}

def fix_sem_call(m):
    indent, name, ret = m.group('indent'), m.group('name'), m.group('ret')
    if name == 'semSetMarginsRelative':
        return m.group(0).replace('semSetMarginsRelative', 'setMarginsRelative')
    if ret == 'V':
        return f'{indent}nop\n'
    mreg = m.group('mreg')
    if not mreg:  # result ignored
        return f'{indent}nop\n'
    if name in RETURN_RECEIVER:
        receiver = m.group('regs').split(',')[0].strip().split(' ')[0]
        if '..' in receiver:
            receiver = receiver.split('..')[0].strip()
        return f'{indent}move-object {mreg}, {receiver}\n'
    if ret in 'JD':
        return f'{indent}const-wide/16 {mreg}, 0x0\n'
    return f'{indent}const/4 {mreg}, 0x0\n'

SEM_FIELD_ACCESS = re.compile(
    r'(?P<indent>[ ]*)(?P<op>[is](?:get|put)(?P<kind>-boolean|-byte|-char'
    r'|-short|-object|-wide)?) (?P<reg>[vp]\d+)(?:, [vp]\d+)?, '
    r'Landroid/[\w/$]+;->sem[A-Z]\w*:[\w/\[\];$]+')

def fix_sem_field(m):
    indent, op, reg = m.group('indent'), m.group('op'), m.group('reg')
    if 'put' in op:
        return f'{indent}nop'
    if m.group('kind') == '-wide':
        return f'{indent}const-wide/16 {reg}, 0x0'
    return f'{indent}const/4 {reg}, 0x0'

# --- Optimization (default; --no-optimize reproduces the original port) ---
# Profile of the unoptimized port (39.9 MB): classes.dex 12.2 MB +
# classes2.dex 10.0 MB stored uncompressed, resources.arsc 11.7 MB
# (317 values dirs, ~140 locales), armeabi-v7a libs 0.63 MB compressed,
# 4.19M smali .line debug directives, and Samsung's baseline.prof invalid
# for the reassembled dex (checksum mismatch -> ignored by ART; the
# workflow regenerates it with profgen against the final dex).
# Safe wins, no feature/Persian loss:
#  * drop values-<locale> except fa + en* (default + non-locale
#    qualifiers kept: night/ldrtl/sw*/h*/w*/v*/density/land/round...)
#  * drop non-arm64 native libs (target device is arm64)
#  * strip smali debug directives (.line/.local/.source/.prologue...)
#  * compress dex in the zip (extracted to vdex at install; arsc stays
#    stored+aligned as Android 11+ requires), store .so uncompressed
#    page-aligned with extractNativeLibs=false (mmap, no extraction)
DEBUG_DIRECTIVE = re.compile(
    r'^[ ]*\.(?:line \d+|local |end local|restart local|source |'
    r'prologue|epilogue).*\n', re.M)
LOCALE_DIR = re.compile(
    r'^values-(?:b\+.*|([a-z]{2,3})(?:-r[A-Z]{2})?(?:-v\d+)?)$')
if OPTIMIZE:
    s = open(manifest).read()
    s = s.replace('android:extractNativeLibs="true"',
                  'android:extractNativeLibs="false"')
    open(manifest, 'w').write(s)
    if os.path.exists(yml):
        y = open(yml).read()
        y = y.replace('- dex\n', '- so\n')
        open(yml, 'w').write(y)
    removed_locales = 0
    res = os.path.join(root, 'res')
    for d in os.listdir(res):
        m = LOCALE_DIR.match(d)
        if m and (m.group(1) or '') not in ('fa', 'en'):
            shutil.rmtree(os.path.join(res, d))
            removed_locales += 1
    removed_libs = []
    lib = os.path.join(root, 'lib')
    if os.path.isdir(lib):
        for d in os.listdir(lib):
            if d != 'arm64-v8a':
                shutil.rmtree(os.path.join(lib, d))
                removed_libs.append(d)
    print(f'optimize: removed {removed_locales} locale dirs, '
          f'lib dirs {removed_libs}, extractNativeLibs=false, '
          f'dex compressed, .so stored')

changed = 0
for d in smali_dirs:
    for dp, _, fs in os.walk(os.path.join(root, d)):
        for f in fs:
            if not f.endswith('.smali'):
                continue
            p = os.path.join(dp, f)
            t = open(p, errors='ignore').read()
            orig = t
            t = t.replace('LOCALIZED_NATURAL', 'LOCALIZED')
            t = SEM_FIELD.sub(
                lambda m: (f"{m.group('indent')}const/4 {m.group('reg')}, 0x0"
                           if m.group('obj') else
                           f"{m.group('indent')}const {m.group('reg')}, "
                           f"{sem_value(m.group('field'))}"), t)
            t = SEM_CALL.sub(fix_sem_call, t)
            t = SEM_FIELD_ACCESS.sub(fix_sem_field, t)
            if OPTIMIZE:
                t = DEBUG_DIRECTIVE.sub('', t)
            if t != orig:
                open(p, 'w').write(t)
                changed += 1
print(f'patched manifest + stubs into {dest}; sem-neutralised {changed} files')
