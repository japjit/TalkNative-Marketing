#!/bin/zsh
# Captures raw Mac app windows using the DEBUG screenshot harness (TalkNative/ScreenshotDemo.swift).
# The app is built WITHOUT the App Sandbox and run with CFFIXED_USER_HOME pointing at build/mac-home,
# so the seeded data never touches your real Talk Native data. It is signed to run locally, without the
# App Group entitlement, so no provisioning profile is needed (the widgets aren't part of these captures). Usage: Marketing/tools/capture-mac.sh [screen ...]
set -e
ROOT=${0:A:h:h:h}
DERIVED=$ROOT/build/mac
HOME_DIR=$ROOT/build/mac-home
OUT=$ROOT/Marketing/Raw-Mac
if (( $# )); then SCREENS=($@); else SCREENS=(home talk check fill flip flip-setup vocabulary); fi

if [[ -z $SKIP_BUILD ]]; then
  xcodebuild -project $ROOT/TalkNative.xcodeproj -scheme TalkNative -configuration Debug -destination 'platform=macOS' \
    -derivedDataPath $DERIVED ENABLE_APP_SANDBOX=NO \
    CODE_SIGN_ENTITLEMENTS= CODE_SIGN_STYLE=Manual CODE_SIGN_IDENTITY=- PROVISIONING_PROFILE_SPECIFIER= build -quiet
fi
mkdir -p "$HOME_DIR/Library/Application Support" "$HOME_DIR/Documents" $OUT
python3 $ROOT/Marketing/tools/make_check_history.py "$HOME_DIR/Library/Application Support/CheckHistory.json"
cp $ROOT/Marketing/seed/demo-photo.png $ROOT/Marketing/seed/demo-translations.json "$HOME_DIR/Documents/"

for s in $SCREENS; do
  # Per-screen window options (see ScreenshotDemo.snapshotIfAsked).
  case $s in
    home) EXTRA=() ;;
    flip-setup|fill-setup) EXTRA=(-demoScrollTop YES) ;;
    *) EXTRA=() ;;
  esac
  rm -f $OUT/$s.png
  # Unsandboxed runs share these preferences; a window frame saved by the last launch changes the next one's size.
  defaults delete ~/Library/Preferences/com.tulsi.TalkNative.plist >/dev/null 2>&1 || true
  open -n -W --env CFFIXED_USER_HOME=$HOME_DIR --stderr $ROOT/build/mac-$s.log $DERIVED/Build/Products/Debug/TalkNative.app --args \
    -demoScreen $s -demoSnapshot $OUT/$s.png -demoDelay ${DELAY:-10} $EXTRA -inputLocale en-US -outputLocale fr-FR -cefrLevel 1 \
    -onboardingShown YES -aiDisclaimerAcknowledgedAt 1796000000 -reminderPromptShown YES -subscribed YES \
    -sentenceCards.verbs "$(cat $ROOT/Marketing/seed/verb-selection.txt)"
  if [[ -f $OUT/$s.png ]]; then echo "captured $s"; else echo "FAILED $s: $(grep demo: $ROOT/build/mac-$s.log)"; fi
done
defaults delete ~/Library/Preferences/com.tulsi.TalkNative.plist >/dev/null 2>&1 || true
rm -f ~/Library/Preferences/com.tulsi.TalkNative.plist $ROOT/default.profraw
