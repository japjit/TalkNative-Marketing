# Marketing

App Store screenshots and listing copy for Talk Native.

- `Screenshots/6.3in/` — 1206×2622 (App Store Connect's "iPhone with Dynamic Island (medium display)" slot, 6.1"/6.3")
- `Screenshots/6.9in/` — 1320×2868 (iPhone 6.9" display)
- `Screenshots/6.5in/` — 1284×2778 (iPhone 6.5" display)
- `Screenshots/iPad-13in/` — 2064×2752 (iPad 13" display; no Home frame, since the tile grid leaves the iPad screen mostly empty)
- `AppStoreListing.md` — name, subtitle, promotional text, description, keywords, What's New
- `Screenshots/Mac/` — 2880×1800 (Mac App Store, 16:10; no Camera frame). `09-word-of-the-moment` is Mac-only: the
  word opened from the Word of the moment widget.
- `09-widgets` (iPhone only) is the Home Screen with the medium and small Word of the moment widgets. `Raw/widgets.png`
  was captured by hand on the iPhone 18 Pro Max Simulator after a `capture.sh` run: touch and hold the Home Screen,
  Edit → Add Widget, search for Talk Native, add the small and medium sizes, remove the Maps and Calendar widgets,
  then `xcrun simctl io <device> screenshot`.
- `10-search` and `11-word` (iPhone only): a Spotlight search for "cheese" (Talk Native shows le fromage) and a word
  page a result opens. Built by `tools/compose_search.py` from real Simulator captures (`Raw/spotlight.png`, `Raw/word-detail.png`),
  cropped to the search field, the Talk Native section and the word's header, so other apps', web and image results
  stay out. To recapture: run the app once, go to the Home Screen so it indexes its words, then search.
- `Screenshots/Watch/` — 416×496 (Apple Watch 46mm): lookup, a word, its sentences and today's word. Captions are in `tools/frames-watch.json`.
- `Raw/`, `Raw-iPad/`, `Raw-Mac/`, `Raw-Watch/` — the unframed captures the frames are built from

## Regenerating

```bash
Marketing/tools/capture.sh
```

```bash
DEVICE="iPad Pro 13-inch (M5)" OUT=$PWD/Marketing/Raw-iPad Marketing/tools/capture.sh home talk check fill flip flip-setup camera
```

```bash
Marketing/tools/capture-mac.sh
```

```bash
python3 Marketing/tools/compose.py
```

`Raw-Watch/` was captured by hand from the Apple Watch Series 12 (46mm) Simulator with
`xcrun simctl io <watch> screenshot`: run the watch app, then look up "cat", open today's word and scroll to its
sentences. The watch Simulator ignores status-bar overrides,
so its clock shows the real time.

`capture.sh` builds the Debug app, boots the iPhone 18 Pro Max simulator (1320×2868 native), seeds data, and
launches the app once per screen with `-demoScreen <name>` (home, talk, check, fill, flip, flip-setup, camera,
settings, word). That launch argument is read by the DEBUG-only harness in `TalkNative/ScreenshotDemo.swift`; Release
builds don't include it. Pass screen names to capture only some; `SKIP_BUILD=1` reuses the last build. When two simulators share a name (one per
iOS version), build for one by its UDID and pass that UDID as `DEVICE` with `SKIP_BUILD=1`.

`compose.py` renders `tools/frames.json` (caption, colors, which raw screen) through headless Google Chrome.
Edit captions there.

## What is seeded and why

The Simulator can't run the microphone, Apple's Translation framework or (reliably) Apple Intelligence, so:

- **Chat** (`talk`): the conversation, its corrections, other tenses and new words are set by `ScreenshotDemo.seedTalk`,
  in the same shape the app produces.
- **Check**: history comes from `seed/check-entries.json`, written to the app's `CheckHistory.json`.
- **Camera**: `seed/demo-photo.png` (rendered from `seed/sign-photo.html`) is read with the app's real text
  recognition and overlay; the translations come from `seed/demo-translations.json`.
- **Quiz** (`fill`) and **Flip** use the app's own cards and grading; the harness only answers the first card.
- In demo mode, permission prompts and the Simulator's "translation not supported" sheet are skipped.
- `capture.sh` marks the Help tour, the AI notice and the reminder prompt as already seen, so they don't cover the screens.
- Both capture scripts also pass `subscribed` (honoured in Debug builds only) so the subscription paywall is skipped. On the iOS simulator it stays set: `xcrun simctl spawn <device> defaults delete com.tulsi.TalkNative subscribed` brings the paywall back.

## Mac captures

`capture-mac.sh` builds the Mac app without the App Sandbox and runs it with `CFFIXED_USER_HOME=build/mac-home`,
so the seeded Check history never touches your real data (the sandboxed app keeps its data in its container).
The harness sizes the window to 1200×760 points and saves it at 2× from inside the app (`-demoSnapshot`), so no
Screen Recording permission is needed. Fill and Flip sessions are sheets on the Mac; the harness draws the sheet
over the window. Leave the Mac alone while it runs: macOS lets the app come to the front, and be captured with colored window
buttons, only when you aren't using another app. Unsandboxed runs write `~/Library/Preferences/com.tulsi.TalkNative.plist`; the script deletes it before each
launch and at the end.
