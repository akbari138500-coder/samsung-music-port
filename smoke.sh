#!/bin/bash
# Emulator smoke + cold-start before/after. Run as one script:
# android-emulator-runner executes its `script:` input line-by-line,
# so multi-line shell functions must live in a file.
PKG=com.sec.android.app.music
: > startup.txt
measure() {
  LABEL="$1"; APK="$2"
  echo "== $LABEL: $APK" | tee -a startup.txt
  START=$(date +%s%3N)
  adb install -r -g "$APK" || { echo "FAIL: install $LABEL" | tee -a startup.txt; exit 1; }
  echo "install_ms=$(( $(date +%s%3N) - START ))" | tee -a startup.txt
  ACT=$(adb shell cmd package resolve-activity --brief -c android.intent.category.LAUNCHER $PKG | tail -1 | tr -d '\r')
  echo "activity=$ACT" | tee -a startup.txt
  adb shell am start -W -n "$ACT" | grep -E 'TotalTime|WaitTime' | tee -a startup.txt
  sleep 5; adb shell am force-stop $PKG; sleep 1
  adb shell cmd package compile -m speed-profile -f $PKG || true
  TIMES=""
  for i in 1 2 3 4 5; do
    T=$(adb shell am start -W -n "$ACT" | grep TotalTime | grep -o '[0-9]*' | tail -1)
    echo "cold_start_${i}_ms=$T" | tee -a startup.txt
    TIMES="$TIMES $T"
    sleep 3; adb shell am force-stop $PKG; sleep 1
  done
  MED=$(echo $TIMES | tr ' ' '\n' | sort -n | sed -n 3p)
  echo "${LABEL}_cold_start_median_ms=$MED" | tee -a startup.txt
}
measure unoptimized SamsungMusic-16.2.47.3-unoptimized.apk
measure optimized SamsungMusic-16.2.47.3-port.apk
cat startup.txt
adb logcat -c
adb shell monkey -p $PKG -c android.intent.category.LAUNCHER 1
sleep 20
adb exec-out screencap -p > smoke.png
adb logcat -d > logcat.txt
grep -A 40 "FATAL EXCEPTION" logcat.txt || true
adb shell pidof $PKG || { echo "FAIL: process dead after launch"; exit 1; }
if grep -q "FATAL EXCEPTION" logcat.txt; then echo "FAIL: crash in logcat"; exit 1; fi
echo "OK: alive after 20s"
