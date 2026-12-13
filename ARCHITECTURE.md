# Voice DNA Builder

```mermaid
flowchart TD
  Skill["SKILL.md · interview and assembly"] --> Extract["extract_telegram.py · select messages and flatten entities"]
  Skill --> Analyze["analyze_corpus.py · rhythm, vocabulary and style report"]
  Extract --> Corpus["UTF-8 samples separated by ---"]
  Corpus --> Analyze
  Skill --> Guide["extraction-guide · interview, mapping and profile schema"]
  Skill --> Template["skill-template · output structure"]
  Skill --> Rules["universal-anti-slop · writing rules"]
  Analyze --> Report["Markdown report"]
  Report --> Guide
  Extract --> Std["Python standard library"]
  Analyze --> Std
  Tests["test_voice.py · CLI and parsing contracts"] --> Extract
  Tests --> Analyze
```

## Review and priorities

Non-merge history through 74838e1 gives SKILL.md five changes, the analyzer, template and guide three each, and the exporter one. The analyzer is the most frequently changed executable. All five findings tie on file churn. In descending order of repeated work on large inputs, with implementation order in parentheses, they are

- Word ranking materialized two filtered lists and lowercased normalized tokens again (5).
- Sentence openings tokenized every word to use only the first (2).
- Separator detection repeated a pattern in a search and split (4).
- Median calculation retained two lists of lengths (3).
- Sample filtering trimmed nonempty samples twice (1).

Review against main found no layer skips or local import cycles. Single-caller helpers such as read_input handle a distinct stdin or file boundary. Existing functions, flags, report sections and the upper middle value for even samples stay intact. No new production abstraction or dependency.

## Verification

| Measure | 74838e1 | After |
|---|---:|---:|
| unittest cases | 0 | 5 |
| Largest tracked text file, analyzer lines | 392 | 389 |
| Files above 500 lines | 0 | 0 |
| Import cycles | 0 | 0 |

Run `python3 -m unittest discover` from the root. The five cases passed before edits and after each change. A three-sample synthetic Russian and English corpus produced byte-identical Markdown at each step.
