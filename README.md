# Script Humanize

A bilingual (**English + Hindi / Hinglish**) writing & script-humanization skill grounded in Wikipedia's real editorial standards:

- **English Wikipedia:** [`Wikipedia:Signs of AI writing`](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (`WP:AISIGNS`), [`Manual of Style`](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style) (`WP:MOS`), and [`Words to watch`](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Words_to_watch) (`WP:WATCH`).
- **Hindi Wikipedia:** [`विकिपीडिया:शैली मार्गदर्शक`](https://hi.wikipedia.org/wiki/%E0%A4%B5%E0%A4%BF%E0%A4%95%E0%A4%BF%E0%A4%AA%E0%A5%80%E0%A4%A1%E0%A4%BF%E0%A4%AF%E0%A4%BE:%E0%A4%B6%E0%A5%88%E0%A4%B2%E0%A5%80_%E0%A4%AE%E0%A4%BE%E0%A4%B0%E0%A5%8D%E0%A4%97%E0%A4%A6%E0%A4%B0%E0%A5%8D%E0%A4%B6%E0%A4%95) and [`विकिपीडिया:लेखन शैली`](https://hi.wikipedia.org/wiki/%E0%A4%B5%E0%A4%BF%E0%A4%95%E0%A4%BF%E0%A4%AA%E0%A5%80%E0%A4%A1%E0%A4%BF%E0%A4%AF%E0%A4%BE:%E0%A4%B2%E0%A5%87%E0%A4%96%E0%A4%A8_%E0%A4%B6%E0%A5%88%E0%A4%B2%E0%A5%80), paired with anti-translationese Hindi/Hinglish craft.

---

## Why This Exists

AI drafts fail in both languages for predictable reasons:
- **In English:** Inflated copulas (*"serves as a testament"*), empty `-ing` clauses (*"..., highlighting a broader shift"*), buzzwords (*delve, tapestry, landscape*), compulsive Rule-of-Three lists, and flat 20-word sentence cadence.
- **In Hindi / Hinglish:** Literal **Translationese** (*"महत्वपूर्ण भूमिका निभाता है"*, *"गहराई से समझते हैं"*, *"न केवल X बल्कि Y भी"*), stacked essay connectors (*"इसके अलावा"*, *"परिणामस्वरूप"*), hyper-Sanskritized verbs in casual scripts, and robotic *"निष्कर्ष:"* endings.

**Script Humanize** turns those tells into concrete, natural human writing across two modes:
1. **Spoken Script Mode** — YouTube videos, Reels/Shorts, podcasts, voiceovers.
2. **Clean Prose Mode** — Articles, blogs, docs, essays, and encyclopedic entries.

---

## Repository Structure

```text
script-humanize/
├── SKILL.md                             # Core skill instructions (Antigravity / AI agents)
├── README.md                            # Project overview & usage
├── references/
│   ├── wikipedia-english-rules.md       # WP:AISIGNS + WP:MOS English guide & rewrites
│   └── wikipedia-hindi-rules.md         # Hindi Wikipedia + anti-translationese guide
├── scripts/
│   └── audit_text.py                    # Zero-dependency bilingual AI-tell & burstiness linter
└── examples/
    ├── sample_ai_draft.md               # Bilingual AI draft for testing
    └── sample_humanized.md              # Rewritten human output
```

---

## Quick Start

### 1. Use as an Antigravity Skill
Copy this folder into your global or workspace skills directory:
```bash
# Global (all projects)
~/.gemini/config/skills/script-humanize/

# Or workspace-specific
.agents/skills/script-humanize/
```

### 2. Run the Bilingual Audit CLI
Check any English, Hindi, or Hinglish `.md`/`.txt` draft for AI patterns and sentence-length burstiness:

```bash
python scripts/audit_text.py examples/sample_ai_draft.md
python scripts/audit_text.py examples/sample_humanized.md
```

---

## License

MIT
