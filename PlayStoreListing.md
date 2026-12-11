# Talk Native: Google Play listing

The Android counterpart of `AppStoreListing.md`. Character counts are checked against Play Console limits (see the
table at the end). What differs from the App Store: no Apple Watch, Mac, Spotlight or Siri, no shake-to-report;
Chat and Check run on Gemini Nano instead of Apple Intelligence; the subscription is billed by Google Play.

## App name (30 max)

Talk Native

## Short description (80 max)

Speak French with an AI partner that corrects you. Drill 500+ verbs, any level.

## Full description (4,000 max)

Talk Native helps you speak French: out loud, in real sentences, with help on every line.

CHAT
Have a live voice conversation with an on-device AI partner pitched at your level, from A1 to B2. Every turn shows:
• A translation of what you and your partner said
• "Try": a corrected version of your sentence when something was off
• Your sentence in other tenses, so you learn more than one way to say it
• New words from your partner's reply
Misheard? Tap your own bubble to fix what the app heard, and the conversation picks up from there. Stuck for something to say? Pick a topic from your interests or tap a suggested reply.

CHECK
Speak or type in English or French, or a mix of both. Talk Native translates it or corrects it, with formal, informal and slang versions, and a short note on what changed. Ask "how do I say…" or "what's the word for…" and get a straight answer.

QUIZ
Fill-in-the-blank sentence cards built on more than 500 French verbs: verb gaps, preposition gaps, être or avoir, and full-sentence translation. Choose your tenses (présent, passé composé, imparfait, futur simple, plus-que-parfait) and your verbs by level, A1 to B2, or by group: -er, -ir, -re, -oir, être verbs, irregular verbs or the Top 25. Answers are graded instantly, a slip in a verb gets a line saying why, and cards you miss come back.

FLIP
No-typing flash cards from the same verbs and sentences, or from your own word lists. Read the front, flip, and say whether you knew it. Go English to French, French to English, or mixed, and bookmark a card to practice it again.

VOCABULARY
Look up French or English words and short phrases in the built-in dictionary, then save them to your own list, which sorts itself into topics like food, travel and family. Each word shows its gender and plural, conjugation tables for verbs, example sentences and other ways to say it. Make your own lists of words and bookmarked cards, and practice any list in Flip and Quiz.

CAMERA
Point your phone at a sign, menu or notice and see the French translated right on top of the text.

WORD OF THE MOMENT
A new word at your level on your home screen, four times a day, with its meaning and an example sentence. Tap it for sentences, pictures and saving it to your list, and the next word takes its place.

ALSO
• Choose your level, voice and speaking speed
• Practice reminders, and a short tour of every feature in Help
• Print & Export: save your conversations, Check history and saved words as a spreadsheet or PDF, or print them
• Learning another language? Quiz and Flip also have verb cards for Spanish, German, Italian, Portuguese, English (US and UK), Japanese, Korean and Chinese: switch the learning language in Settings
• Talk Native's screens are in English, French, Spanish, German, Italian, Portuguese, Japanese, Korean and Chinese
• Send feedback to the developer from Settings

Chat and Check use Gemini Nano, Google's on-device AI, so they need a phone that supports it. Everything else works on any phone that runs the app.

SUBSCRIPTION
Try everything free for 7 days. After the trial, Talk Native Plus is $12.99 a year (or the local equivalent) and unlocks every feature. Google Play charges your account when the trial ends. The subscription renews automatically each year until you cancel; cancel anytime in Google Play at least a day before the trial or year ends, and you won't be charged again.

Privacy Policy: https://japjit.github.io/TalkNative-Marketing/privacy.html

## Subscription (Play Console)

Set up in Play Console → the app → Monetize with Play → Products → Subscriptions. Play Console only lets you create
it after a build with the Billing Library has been uploaded to a testing track. The app reads the price and the
trial from Play, so only the IDs are in code (`Subscription.kt`).

| Setting | Value |
|---------|-------|
| Product ID | `talknative_plus` (must match `Subscription.PRODUCT_ID`) |
| Name | Talk Native Plus |
| Benefits | Every Talk Native feature · Chat and Check with corrections · 500+ verbs in Quiz and Flip |
| Base plan ID | `yearly` (must match `Subscription.BASE_PLAN_ID`) |
| Base plan type | Auto-renewing, billing period 1 year, grace period on (7 days), account hold on |
| Price | $12.99 (USD); let Play set the other countries' prices from it |
| Offer | ID `free-trial`, eligibility "New customer acquisition: never had this subscription", phase: free trial, 7 days |

Also:
- **Privacy policy**: host `Marketing/privacy.html` (it covers both apps) and enter its URL in App content → Privacy policy.
- **Data safety**: "No data collected" and "No data shared". The app has no server; speech recognition, translation
  and billing are Google's own services, and feedback goes in an email the learner sends themself.
- **Signing**: enrol in Play App Signing and create an upload key; put it in `Android/keystore.properties` (see
  `app/build.gradle.kts`) so `./gradlew bundleRelease` signs the bundle.
- **License testers** (Settings → License testing): add your Google account to buy the trial without being charged,
  with renewals every few minutes.
- **Content rating**: questionnaire; no user-generated content shared with others, no ads.
- **Target audience**: 13+ (the AI partner's replies aren't moderated for children).
- **App access** for review: "Open the app and start the 7-day free trial with a license test account; everything is
  then unlocked. Chat and Check need a phone with Gemini Nano, such as a Pixel 9 or later."

## Screenshots

`Screenshots/Android/`: four phone screenshots (1080 × 1920) and the feature graphic (1024 × 500), made by
`python3 Marketing/tools/compose-android.py` from the captures in `Raw-Android/`, with the App Store set's captions
and colours. Play rejects screenshots whose long side is more than twice the short side, and raw captures are taller
than that, so always compose them.

To recapture on the emulator (Debug build; `subscribed` skips the paywall, `screen` opens `talk`, `check`, `fill`,
`flip`, `vocabulary`, `camera` or `settings`):

    adb shell am start -n com.tulsi.talknative/.MainActivity --ez subscribed true --es screen fill
    adb exec-out screencap -p > Marketing/Raw-Android/fill.png

`fill-card` and `flip-card` are a card after tapping Start (Quiz answered "depuis", to show a correction). Chat and
Check aren't captured: the emulator has no Gemini Nano.

## Length check

| Field | Limit | Length |
|-------|------:|-------:|
| App name | 30 | 11 |
| Short description | 80 | 79 |
| Full description | 4,000 | 3,464 |
