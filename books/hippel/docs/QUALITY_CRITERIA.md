# Quality criteria — Russian literary audiobook

Use this rubric for every take. Score each dimension from 1 to 5 and write concrete examples. A technical API success is not a quality score.

## 1. Russian language and textual fidelity

| Dimension | 1 — unacceptable | 3 — usable with edits | 5 — release quality |
|---|---|---|---|
| Word fidelity | Missing, invented, or replaced phrases | Small isolated deviations | Exact reviewed text; no unexplained changes |
| Stress and pronunciation | Frequent wrong stress or distorted endings | A few awkward words | Natural standard Russian, clear names and compounds |
| Syntax and phrasing | Breaks grammatical relationships | Some pauses feel misplaced | Long periods remain clear; clauses breathe naturally |
| Historical / unusual vocabulary | Terms are mangled or modernized incorrectly | Some words need phonetic direction | Deliberate terms are clear and consistently pronounced |
| Punctuation and paragraphing | Stops, dashes, and quotations are ignored | Some unnatural pauses | Pauses support syntax, irony, and paragraph structure |

## 2. Narrator and dramatic delivery

| Dimension | 1 — unacceptable | 3 — usable with edits | 5 — release quality |
|---|---|---|---|
| Engagement | Flat or robotic | Holds attention intermittently | Invites the listener into the story |
| Naturalness | Synthetic or conversationally inappropriate | Mostly plausible | Sounds like a skilled audiobook narrator |
| Expressiveness | No tonal variation or excessive theatrics | Some effective emphasis | Controlled dynamics, clear rhetorical turns |
| Pace and breathing | Rushed, sluggish, or breathless | Several pacing fixes needed | Comfortable pace; long sentences remain intelligible |
| Irony and humour | Misses or exaggerates the author's irony | Some comic turns land | Dry, intelligent irony; no parody |

## 3. Audio engineering

- No clipped syllables at the beginning or end.
- No missing chunks, duplicated chunks, digital clicks, or sudden level changes.
- No unexpected noise or codec artefacts.
- Voice level is stable and comfortable.
- Paragraph gaps sound intentional.
- Raw audio is preserved; edits are reversible and logged.

## 4. Transcript audit

Compare the source text with the model's output transcription. Mark every mismatch as one of:

- confirmed spoken omission;
- confirmed spoken insertion / paraphrase;
- likely transcription (ASR) error;
- pronunciation / proper-name ambiguity;
- unresolved — needs human listening.

Do not automatically correct the transcript to match the source. It is an observation of the generated take, not proof of what was actually spoken.

## 5. Minimum release threshold

For a pilot passage: no score below 4 for word fidelity, Russian pronunciation, naturalness, or engagement; average at least 4 across all dimensions; and no unresolved textual deviation. If any critical dimension fails, rerender or switch to conventional TTS rather than hiding the defect with editing.

## 6. Listener notes

Record:
- strongest moment;
- weakest phrase and timestamp;
- any incorrect stress, odd ending, or strange pronunciation;
- where the pace or intonation distracted from meaning;
- whether the listener would continue to the next section;
- the one change to test in the next take.
