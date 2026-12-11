#!/bin/zsh
# Captures raw app screens from the iOS Simulator using the DEBUG screenshot harness
# (TalkNative/ScreenshotDemo.swift). Usage: Marketing/tools/capture.sh [screen ...]
# Env: DEVICE (simulator UDID or name, default "iPhone 18 Pro Max"), DERIVED (derived data dir).
set -e
ROOT=${0:A:h:h:h}
DEVICE=${DEVICE:-"iPhone 18 Pro Max"}
DERIVED=${DERIVED:-$ROOT/build/screenshots}
OUT=${OUT:-$ROOT/Marketing/Raw}
BUNDLE=com.tulsi.TalkNative
if (( $# )); then SCREENS=($@); else SCREENS=(home talk check fill flip flip-setup vocabulary camera); fi

if [[ -z $SKIP_BUILD ]]; then
  xcodebuild -project $ROOT/TalkNative.xcodeproj -scheme TalkNative -configuration Debug \
    -destination "platform=iOS Simulator,name=$DEVICE" -derivedDataPath $DERIVED build -quiet
fi
xcrun simctl boot "$DEVICE" 2>/dev/null || true
xcrun simctl bootstatus "$DEVICE" -b >/dev/null
xcrun simctl install "$DEVICE" $DERIVED/Build/Products/Debug-iphonesimulator/TalkNative.app
for s in all microphone; do xcrun simctl privacy "$DEVICE" grant $s $BUNDLE || true; done
xcrun simctl ui "$DEVICE" appearance light
xcrun simctl status_bar "$DEVICE" override --time 9:41 --batteryState discharging --batteryLevel 100 \
  --cellularBars 4 --wifiBars 3 --dataNetwork wifi

# Seed data: Check history, Camera photo and translations, settings.
DATA=$(xcrun simctl get_app_container "$DEVICE" $BUNDLE data)
mkdir -p "$DATA/Library/Application Support" "$DATA/Documents"
python3 $ROOT/Marketing/tools/make_check_history.py "$DATA/Library/Application Support/CheckHistory.json"
cp $ROOT/Marketing/seed/demo-photo.png $ROOT/Marketing/seed/demo-translations.json "$DATA/Documents/"
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE inputLocale en-US
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE outputLocale fr-FR
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE cefrLevel -int 1
# First-run screens (Help tour, AI notice, reminder prompt) are already seen, so they don't cover the captures.
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE onboardingShown -bool true
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE aiDisclaimerAcknowledgedAt -float 1796000000
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE reminderPromptShown -bool true
# Debug builds only: skip the subscription paywall.
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE subscribed -bool true
# Verb picker: every -er verb (group fully picked) plus a few être verbs (group partly picked).
xcrun simctl spawn "$DEVICE" defaults write $BUNDLE sentenceCards.verbs "$(cat $ROOT/Marketing/seed/verb-selection.txt)"

mkdir -p $OUT
for s in $SCREENS; do
  xcrun simctl terminate "$DEVICE" $BUNDLE 2>/dev/null || true
  xcrun simctl launch "$DEVICE" $BUNDLE -demoScreen $s >/dev/null
  sleep ${WAIT:-6}
  xcrun simctl io "$DEVICE" screenshot $OUT/$s.png >/dev/null 2>&1
  echo "captured $s"
done
xcrun simctl terminate "$DEVICE" $BUNDLE 2>/dev/null || true
