---
name: script-humanize
description: >-
  Humanizes scripts, articles, essays, and drafts in both English and Hindi
  (Devanagari & Hinglish) by eliminating LLM writing tells cataloged in
  Wikipedia's Signs of AI Writing (WP:AISIGNS), Manual of Style (WP:MOS),
  Words to Watch (WP:WATCH), and Hindi Wikipedia's style guides
  (विकिपीडिया:शैली मार्गदर्शक & लेखन शैली). Activate whenever drafting,
  rewriting, or auditing scripts (YouTube, Reels, podcasts, narration) or
  prose to sound authentically human rather than robotic or translated.
---

# Script Humanize (English + Hindi / Hinglish)

Transform robotic, template-driven AI drafts into crisp, natural human writing—grounded in **English Wikipedia's** *Signs of AI Writing* (`WP:AISIGNS`), *Manual of Style* (`WP:MOS`), and **Hindi Wikipedia's** *शैली मार्गदर्शक* and *लेखन शैली*.

## 1. Choose the Target Mode First

Before rewriting or drafting, lock which voice the piece needs:

1. **Spoken Script Mode (YouTube, Reels, Shorts, Podcasts, Dubbing):**
   - Write for the **ear**, not the eye. Keep sentences short (`5–16` words), punchy, and breathable.
   - Use natural contractions in English (`don't`, `it's`, `you'll`) and natural spoken Hindi/Hinglish (`ज़रूरत`, `दिखता है`, `असल बात ये है कि`) rather than stiff textbook phrasing.
   - Drive momentum with causal links (*"But / So / Here's why"* | *"लेकिन / इसलिए / तभी"*), never static essay transitions.
2. **Clean Prose / Article Mode (Blogs, Docs, Wikipedia, Essays):**
   - Follow Wikipedia's core standard: **neutral, direct, verifiable, and plain**.
   - One clear idea per paragraph. Put the main point in sentence one, back it up with concrete facts/examples, and stop—no filler wrap-ups.

## 2. Six-Step Humanization Workflow

Apply these steps in order to any English, Hindi, or Hinglish text:

### Step 1: Strip Chatbot & Template Leakage
- Delete conversational wrappers (*"Certainly!"*, *"Here is a..."*, *"I hope this helps!"*, *"ज़रूर, यहाँ प्रस्तुत है..."*).
- Remove artificial summary headings or closing crutches (*"In conclusion,"*, *"Overall,"*, *"To summarize,"*, *"निष्कर्ष:"*, *"संक्षेप में कहें तो..."*).
- Replace rigid `- **Bold Label:** explanation` bullet templates with flowing paragraphs unless a true reference list is genuinely needed.
- Cut decorative emojis from serious prose and switch Title Case Subheadings to normal sentence case where appropriate.

### Step 2: Restore Direct Verbs (Kill Copula Avoidance)
AI dodges simple verbs (`is`, `has`, `was`, `है`, `था`) in favor of inflated substitutes. Restore plain verbs:
- **English:** Replace *serves as, stands as, marks, represents, boasts, functions as* → **`is`, `has`, `built`, `started`, `runs`**.
- **Hindi:** Replace *महत्वपूर्ण भूमिका निभाता है, एक प्रमुख उदाहरण प्रस्तुत करता है* → **`है`, `काम आता है`, `बदल देता है`, `असर डालता है`**.

### Step 3: Remove Puffery, Peacock Words & Translationese
- **English (`WP:AISIGNS` / `WP:WATCH`):** Cut unattributed hype (*delve, tapestry, testament, landscape, pivotal, watershed, vibrant, intricate, showcase, foster, underscore, realm, beacon, nestled in the heart of*). Replace vague weasel phrases (*"some experts believe"*, *"widely regarded as"*) with a named source or a specific fact.
- **Hindi (Anti-Translationese):** Cut English-calqued clichés (*गहराई से समझते हैं, तेज़ी से बदलते परिदृश्य में, यह इस बात का प्रमाण है, दिमाग में रखें*). Use natural native phrasing (*बारीकी से देखते हैं, आज के दौर में, ध्यान रखें*).
- **Register Match:** For Hindi scripts/everyday articles, replace stiff hyper-Sanskritized words (*आवश्यकता, प्रदान करना, समाधान करना*) with natural Khari Boli (*ज़रूरत, देना, हल करना*). Keep standard Hindi (`खड़ीबोली`) and Devanagari पूर्णविराम (`।`) for formal/encyclopedic Hindi prose.

### Step 4: Break Formulaic AI Syntax
- **Kill Negative Parallelisms:** Stop repeating *"It's not just X—it's Y"* or *"न केवल X, बल्कि Y भी"* as a rhetorical crutch. State Y directly.
- **Break the Rule of Three:** Don't force every description into three adjectives or three bullet points (*"fast, reliable, and scalable"*). Use two, one, or four when reality calls for it.
- **Stop Synonym Cycling (Elegant Variation):** Do not rotate awkward aliases for the same subject (*the company → the tech giant → the innovator → the platform*). Repeat the clear noun or pronoun (`it`, `the company`, `कंपनी`).
- **Cut Tacked-On Participles:** Delete empty `-ing` clauses hanging off sentence ends (*"..., highlighting the team's commitment to innovation"*).
- **Cut Em-Dash & Range Spam:** Replace excessive `—` pauses with commas, periods, or parentheses; delete false ranges (*"from local cafés to global movements"*).

### Step 5: Engineer Natural Burstiness & Rhythm
Real human writing has uneven rhythm (**high burstiness**), whereas unedited AI stays flat (`18–25` words per sentence):
- Alternate short `3–7` word punches with `14–26` word developed sentences.
- Vary sentence openings—don't start three sentences in a row with `[Subject] + [Verb]` or literal connectors (*Moreover, Furthermore, Additionally* | *इसके अलावा, दूसरी ओर, परिणामस्वरूप*).
- Read spoken scripts out loud mentally: if a line takes two breaths or feels stiff on the tongue, split it.

### Step 6: Run the Bilingual Audit Script
Run the bundled analyzer on any `.md` or `.txt` draft to catch leftover AI tells and check sentence-length burstiness:

```bash
python scripts/audit_text.py path/to/draft.md
```

Fix any flagged clusters, then do a final human read-through—aiming for **concrete facts, plain verbs, and natural cadence**, not mechanical synonym swapping.

## Detailed Reference Guides
- English Wikipedia rules, full banned-cliché replacements, and before/after rewrites: [references/wikipedia-english-rules.md](./references/wikipedia-english-rules.md)
- Hindi Wikipedia style rules, anti-translationese dictionary, and Hindi/Hinglish rewrites: [references/wikipedia-hindi-rules.md](./references/wikipedia-hindi-rules.md)
