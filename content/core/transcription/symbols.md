---
title: "Symbol reference"
order: 16
topic: symbols
---

The enriched transcription of KIParla includes a number of symbols that mark interactional and prosodic features. Here's a recap. (#TODO: add link to description of every case)

| Symbol | Meaning | Explanation |
|----|----|----|
| `,` | Weakly rising intonation | At the end of a token, marks weakly rising intonation. |
| `?` | Rising intonation | At the end of a token, marks rising intonation. |
| `.` | Falling intonation | At the end of a token, marks falling intonation. |
| `:` | Prolonged sound | A stretched sound, placed after the prolonged vowel or consonant. The number of colons reflects the length of the prolongation. |
| `=` | Prosodically linked tokens | No gap or pause between the two tokens it joins (latching). |
| `(.)` | Short pause | A brief interval, usually between 0.08 and 0.2 seconds. |
| `TEXT` | Higher volume | Words in uppercase are pronounced louder than the surrounding speech. |
| `tex~` | Interrupted token | A trailing `~` marks a cut-off token, usually a false start. |
| `°text°` | Lower volume | Text between degree signs is pronounced more quietly than surrounding speech. |
| `>text<` | Faster pace | Text between inward-pointing arrows is spoken more quickly. |
| `<text>` | Slower pace | Text between outward-pointing arrows is spoken more slowly. |
| `[text]` | Overlapping speech | Text in square brackets overlaps with another speaker’s bracketed text. |
| `(text)` | Hard-to-understand span | Text in round brackets is the transcriber’s best guess at unclear speech. |
| `w(x)w` | Phonetically reduced form | Round brackets inside or touching a word enclose sounds of the canonical form that were not pronounced (`c(io)è` = "cioè" heard as "cè"). Resolved to the canonical spelling when whitelisted; otherwise read as a hard-to-understand span. |
| `xxx` | Non-comprehensible sequence | Unintelligible speech. The number of `x`s roughly matches the number of syllables. |
| `((text))` | Non-verbal behaviour | Double parentheses enclose transcriber comments and non-verbal behaviour (laughter, sighs, coughs, …), described in Italian. `((canta))` / `((legge))` close a sung or read unit; musical inserts, background noise and group actions go on a separate `environment` tier. |
| `#word` | Non-Italian token | Marks a token that is certainly not Italian (dictionary test; geographic synonyms count as Italian and are not marked). |
| `#*word` | Token of undecidable code | The token can be assigned to more than one language. |
| `$word` | Nonce | An emerging or non-standard form; not a code change. |
| `# word word word` | Underspecified variation | At the start of a unit: at least one word is in another code, not specified which. |
| `#_ word word word` | Non-Italian stretch | Everything from the marker to the end of the unit is in a code other than Italian, equivalent to `#word #word #word`. |
