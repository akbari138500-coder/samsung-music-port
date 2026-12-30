#!/usr/bin/env python3
"""Replace assets/dexopt/baseline.prof(m) in an APK zip, stored
(uncompressed), preserving every other entry's compression type.
Usage: inject_profile.py in.apk out.apk baseline.prof baseline.profm
Run before zipalign + signing; dex bytes are untouched so the profile's
dex checksums stay valid."""
import sys, zipfile

src, dst, prof, profm = sys.argv[1:5]
replace = {'assets/dexopt/baseline.prof': prof,
           'assets/dexopt/baseline.profm': profm}
zin = zipfile.ZipFile(src)
zout = zipfile.ZipFile(dst, 'w')
for item in zin.infolist():
    if item.filename in replace:
        continue
    data = zin.read(item.filename)
    info = zipfile.ZipInfo(item.filename, date_time=item.date_time)
    info.compress_type = item.compress_type
    info.external_attr = item.external_attr
    zout.writestr(info, data, compresslevel=9)
for name, path in replace.items():
    info = zipfile.ZipInfo(name)
    info.compress_type = zipfile.ZIP_STORED
    zout.writestr(info, open(path, 'rb').read())
zout.close()
print('injected baseline profile into', dst)
