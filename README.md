# Samsung Music port (16.2.47.3 One UI 9.5 beta)
Port for non-Samsung arm64 Android 16 (CMF Phone 1). Samsung-signed APK
fetched hash-verified; patches: com.samsung.device uses-library optional,
72 generated stubs for Samsung framework classes, sem* methods/fields
neutralised, SEM_PLATFORM_INT/SEM_INT=160000 (branch-traced).
Public repo: signing keystore artifact/secret is effectively public.
Not device-tested by CI.

## Optimization (2026-12-30)
Unoptimized port was 39.9 MB: dex 12.2+10.0 MB stored uncompressed,
resources.arsc 11.7 MB (~140 locales), armeabi-v7a libs, 4.19M smali
.line debug directives, and Samsung's baseline.prof invalid for the
reassembled dex (checksum mismatch -> ignored by ART).
`patches/patch.py` now also (disable with `--no-optimize`):
- drops `values-<locale>` except fa + en* (default and non-locale
  qualifiers kept) -> arsc ~3.8 MB
- drops non-arm64 native libs
- strips smali debug directives -> dex raw ~18.4 MB (from 22.2 MB)
- v1 (JAR) signing off (minSdk 28; v2+v3 only, drops ~0.32 MB of
  MANIFEST.MF/PORT.SF digests)
- compresses dex in the zip; stores .so uncompressed page-aligned with
  extractNativeLibs=false (arsc stays stored+aligned, Android 11+ rule)
CI regenerates the baseline profile with profgen (rules dumped from the
original APK, re-emitted against the optimized dex), builds both
variants, and the emulator smoke job measures cold-start TotalTime
(median of 5, after speed-profile compile) before/after plus the
launch/no-crash check on the optimized build.
