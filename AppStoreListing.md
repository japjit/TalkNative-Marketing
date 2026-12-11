# Talk Native: App Store listing

Character counts are checked against App Store Connect limits (see the table at the end).

## App name (30 max)

Talk Native

## Subtitle (30 max)

Speak French with confidence

## Promotional text (170 max)

Practice real French conversation with an AI partner that corrects you as you speak. Drill 500+ verbs, build your word lists, and translate signs with your camera.

## Description (4,000 max)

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
Look up French or English words and short phrases in the built-in dictionary, then save them to your own list, which sorts itself into topics like food, travel and family. Each word shows its gender and plural, conjugation tables for verbs, example sentences and other ways to say it. Make your own lists of words and bookmarked cards, and practice any list in Flip and Quiz. Find words from Spotlight and Siri too.

CAMERA
Point your iPhone at a sign, menu or notice and see the French translated live, right on top of the text. Take a photo to keep the translated version.

WORD OF THE MOMENT
A new word at your level on your Home Screen, Lock Screen or Mac desktop, four times a day, with its meaning and an example sentence. Tap it for sentences, pictures and saving it to your list, and the next word takes its place.

APPLE WATCH
Look words up on your wrist by speaking, scribbling or typing, hear how they sound, and see them in sentences. Word of the moment sits under the search field and in the Smart Stack.

ALSO
• Choose your level, voice and speaking speed
• Practice reminders, and a short tour of every feature in Help
• Print & Export: save your conversations, Check history and saved words as a spreadsheet or PDF, or print them
• Learning another language? Quiz and Flip also have verb cards for Spanish, German, Italian, Portuguese, English (US and UK), Japanese, Korean and Chinese: switch the learning language in Settings
• Talk Native's screens are in English, French, Spanish, German, Italian, Portuguese, Japanese, Korean and Chinese
• Send feedback from Settings, or shake your iPhone to report a bug

Talk Native uses Apple Intelligence for Chat and Check, so those features need a device that supports Apple Intelligence, with it turned on. Everything else works on any device that runs the app.

SUBSCRIPTION
Try everything free for 7 days. After the trial, Talk Native Plus is $12.99 a year (or the local equivalent) and unlocks every feature on iPhone, iPad, Mac and Apple Watch. Payment is charged to your Apple Account when you confirm. The subscription renews automatically unless you cancel at least 24 hours before the end of the current period. Manage or cancel it in your Apple Account settings, or from Settings in the app.

Terms of Use: https://japjit.github.io/TalkNative-Marketing/terms.html
Privacy Policy: https://japjit.github.io/TalkNative-Marketing/privacy.html

## Subscription (App Store Connect)

Set up in App Store Connect → the app → Monetization → Subscriptions. The app reads the price and the trial from
StoreKit, so none of this is in code except the product ID.

| Setting | Value |
|---------|-------|
| Subscription group | Talk Native Plus |
| Product ID | `com.tulsi.TalkNative.plus.yearly` (must match `Subscription.yearlyProductID`) |
| Reference name | Talk Native Plus Yearly |
| Duration | 1 year |
| Price | $12.99 (USD), with Apple's automatic prices for other countries |
| Introductory offer | Free trial, 1 week, new subscribers, all countries |
| Display name | Talk Native Plus (Yearly) |
| Description | Every Talk Native feature, renewed each year. |
| Family Sharing | Off (it can't be turned off again once on) |

Also:
- **Privacy Policy URL**: `Marketing/privacy.html` is published from the public japjit/TalkNative-Marketing repo (GitHub Pages); enter its URL in App Information. The app links to
  `Subscription.privacyURL` (`https://japjit.github.io/TalkNative-Marketing/privacy.html`); change that constant if you host it elsewhere.
- **License agreement**: keep Apple's standard EULA. The description links to `terms.html` (published from TalkNative-Marketing) as the Terms of Use: it applies Apple's EULA and adds no reverse engineering, no scraping and no automated use. The app's paywall still links to Apple's EULA (`Subscription.termsURL`).
- **Review screenshot** for the subscription: the paywall (run from Xcode, which uses `TalkNative.storekit`).
- **First submission**: add the subscription to the app version under In-App Purchases and Subscriptions, so it's reviewed with it.
- **Review notes**: "Talk Native is free to try for 7 days through the yearly subscription's introductory offer.
  Use a Sandbox account to start the trial on the opening screen. Restore Purchases is on that screen and in Settings."

## Keywords (100 max, comma-separated)

french,verbs,conjugation,flashcards,translate,speaking,grammar,vocabulary,dictionary,tutor,camera

## What's New (4,000 max)

App Store Connect doesn't ask for What's New on version 1.0, the first release. Use this for the first update after
it, trimmed to what that update changes.

• New Vocabulary tile: look up words in a built-in French dictionary, save them, and they sort themselves into topics
• Practice your saved words in Flip and Fill
• 200 French verbs (up from 75), with A1–B2 level filters to pick verbs at your level
• Verb practice in more languages: Fill and Flip now cover Spanish, German, Italian, Portuguese, English (US and UK), Japanese, Korean and Chinese
• Tap something you said in Talk to fix what was heard
• Shake your iPhone to report a bug
• Word of the moment widget for the Home Screen, Lock Screen and Mac desktop: a new word at your level, and the next one as soon as you open it
• Apple Watch app: look words up on your wrist and keep Word of the moment in the Smart Stack

## Screenshot captions (in order)

| # | File | Caption | Subcaption |
|---|------|---------|------------|
| 1 | 01-talk | Talk French out loud | A live conversation partner that translates, corrects and teaches as you go. |
| 2 | 02-check | Say it right | Speak or type in either language. Get formal, informal and slang versions. |
| 3 | 03-fill | Nail every verb | Fill-in-the-blank cards for 500+ French verbs, graded instantly. |
| 4 | 04-flip | Review, no typing | Flip, check yourself, and missed cards come back. |
| 5 | 05-vocabulary | Build your word list | Look up words and save them. They sort into topics for you. |
| 6 | 06-camera | Read any sign | Point your camera at French text and see it in English. (iPhone and iPad only) |
| 7 | 07-verbs | Pick your verbs | Choose from 500+ verbs by level, A1 to B2, or by ending. |
| 8 | 08-home | Six ways to practice | Chat, Check, Quiz, Flip, Vocabulary and Camera. (iPhone only) |
| 9 | 09-widgets | A word at a glance | Word of the moment on your Home Screen. Tap it and the next one is ready. (iPhone only) |
| 9 | 09-word-of-the-moment | A new word whenever you look | Add the Word of the moment widget. Click it for sentences, pictures and saving. (Mac only) |

Apple Watch (`Screenshots/Watch/`, captions in `tools/frames-watch.json`):

| # | File | Caption | Subcaption |
|---|------|---------|------------|
| 1 | 01-lookup | Look it up on your wrist | Speak, scribble or type. |
| 2 | 02-word | Hear how it sounds | Meaning, level and a tap to listen. |
| 3 | 03-sentences | See it in sentences | Real examples in every tense. |
| 4 | 04-today | A new word at your level | Open it and the next one is ready. |

## Length check

| Field | Limit | Length |
|-------|------:|-------:|
| App name | 30 | 11 |
| Subtitle | 30 | 28 |
| Promotional text | 170 | 163 |
| Description | 4,000 | 3,989 |
| Keywords | 100 | 97 |
