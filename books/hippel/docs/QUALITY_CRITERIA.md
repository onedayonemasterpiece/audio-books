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

Use the book-wide editorial [consistency ledger](../editorial/CONSISTENCY_LEDGER.md) for all recurring names, case forms, terms, capitalization and stress. Review gender, number, case government, pronoun antecedents and participle agreement before each new read-script is frozen.

## 2. Narrator and dramatic delivery

| Dimension | 1 — unacceptable | 3 — usable with edits | 5 — release quality |
|---|---|---|---|
| Engagement | Flat or robotic | Holds attention intermittently | Invites the listener into the story |
| Naturalness | Synthetic or conversationally inappropriate | Mostly plausible | Sounds like a skilled audiobook narrator |
| Expressiveness | No tonal variation or excessive theatrics | Some effective emphasis | Controlled dynamics, clear rhetorical turns |
| Pace and breathing | Rushed, sluggish, or breathless | Several pacing fixes needed | Comfortable pace; long sentences remain intelligible |
| Irony and humour | Misses or exaggerates the author's irony | Some comic turns land | Dry, intelligent irony; no parody |

### Measured pace gate

- Preferred rate: 100–115 words/minute for each logical paragraph group.
- Review band: 90–120 words/minute. A turn outside the band is a hold and must be regenerated at source.
- Difference between consecutive logical turns above 12% triggers review even when both rates are individually in range.
- Any clear acceleration near the end of a chunk is a defect. Do not waive it because a following paragraph is slower.
- Do not use post-generation time-stretch, Rubber Band, playback-speed changes or pitch/formant processing to force a target rate. Adjust the generation-time direction and chunk boundaries, then render a new take.

## 3. Audio engineering

- No clipped syllables at the beginning or end.
- No missing chunks, duplicated chunks, digital clicks, or sudden level changes.
- No unexpected noise or codec artefacts.
- Voice level is stable and comfortable.
- Paragraph gaps sound intentional.
- Raw audio is preserved; edits are reversible and logged.
- Every paragraph turn is saved independently at its server completion event.
- The assembled PCM must reconstruct exactly from the original native turns and documented silence only.
- Final MP3 must pass ffprobe and a full FFmpeg decode with error-fatal mode; decoded duration must match the container duration.
- The final ten expected words must be recovered contiguously by independent ASR from the final MP3, and the final expected word must be present.

## 4. Transcript audit

The mandatory independent transcript check is performed on the final encoded MP3 using Google Live input-audio transcription (currently gemini-3.5-transcribe-live). The generator's same-session transcript is diagnostic only and does not replace independent ASR.

Compare the source text with the independent transcript after conservative normalization of case, punctuation, and ё/е. Target sequence similarity is at least 0.97, with no unexplained omissions, additions, repetitions or reordering. Mark every mismatch as one of:

- confirmed spoken omission;
- confirmed spoken insertion / paraphrase;
- likely transcription (ASR) error;
- pronunciation / proper-name ambiguity;
- unresolved — needs human listening.

Do not automatically correct the transcript to match the source. It is an observation of the generated take, not proof of what was actually spoken. Rare compounds and proper names require targeted listening when the transcript differs.

## 5. Human acoustic sign-off

ASR is not an echo detector and PCM assembly checks do not prove the absence of doubled speech inside a model-generated turn. A human listener must review the complete assembled MP3 and record timestamped observations for:

- voice and timbre consistency from beginning to end;
- echo/doubled speech, phase artifacts, clicks, clipping, breaths and noise;
- naturalness of joins and paragraph spacing;
- first and final syllables, sentence endings and final word;
- proper names, rare vocabulary, stress and inflection;
- pace, breathing and literary delivery.

Never claim that the assistant or a human listener auditioned a file unless it actually happened. Where a reliable audition path is unavailable, record human_audition=not_performed; the take is not accepted.

## 6. Minimum release threshold

For a pilot passage: no score below 4 for word fidelity, Russian pronunciation, naturalness, or engagement; average at least 4 across all dimensions; and no unresolved textual deviation. The mandatory MP3 decode, independent-ASR ending check, pace gate and human acoustic sign-off must all pass. If any critical dimension fails, rerender or switch to conventional TTS rather than hiding the defect with editing.

## 7. Listener notes

Record:
- strongest moment;
- weakest phrase and timestamp;
- any incorrect stress, odd ending, or strange pronunciation;
- where the pace or intonation distracted from meaning;
- whether the listener would continue to the next section;
- the one change to test in the next take.

## 8. Current test disposition

The preferred 2026-12-29 candidate is the one-turn version: both paragraphs are generated in one persistent Algenib Live session as one text turn. It measured 113.44 WPM; PCM analysis found a native internal paragraph pause of about 700 ms. The final MP3 passed full FFmpeg decode and independent Google Live transcription (121/121 words, 0.9917 similarity, final ten words contiguous, final word «порядку»). One compound remains an ASR/pronunciation ambiguity («древнейших-придревнейших» → «древнейших-предревнейших»). Human review for echo/timbre and naturalness of the pause remains outstanding. See the [one-turn run receipt](../runs/2026-12-29-two-paragraph-one-turn-native-live-qa.json), [one-turn restore context](RESTORE_CONTEXT_2026-12-29_ONE_TURN.md), and [production workflow](PRODUCTION_WORKFLOW.md).


## 7. Run provenance and final-file completeness gate (added 2026-12-30)

A pace or text-integrity score is admissible only when its input provenance is exact:

- The run receipt must bind one immutable run-specific chunk-map snapshot and one exact text hash to each generated WAV.
- Turn word count must come from the exact submitted text for that WAV. A current or later chunk map must never be applied to an older run.
- Missing source-text-to-WAV binding means pace = UNKNOWN; it is not acceptable to infer rates from turn numbers alone.
- Independent Google Live ASR must consume the delivered final MP3. If a single long input is truncated, transcribe segments extracted from the decoded final MP3 using recorded sample offsets. Per-turn ASR of original generation WAVs is useful diagnostic evidence, but it does not replace final-MP3 ASR.
- The complete final-MP3 transcript must be aligned with the full source; every span and final word must be present. Keep substitutions separate from deletions/insertions.
- A full-file ASR request that ends early is FAIL, even if an aligned partial transcript looks plausible.
- Machine checks do not certify acoustic qualities. Echo/doubling, stable narrator timbre, pause naturalness and rare pronunciation still require human audition.

This gate supplements the pace bands and all signal/assembly checks above; it does not relax them.


## 8. Recorded full-scope Take5 result (2026-12-30)

The complete 18-turn §§1–3 Algenib Live run is a measured **pace FAIL**, despite passing full decode and WAV assembly reconstruction.

- Median 120.59 WPM; minimum 90.88; maximum 154.85; first-to-last increase +35.13%.
- 9/18 turns exceed the outer 90–120 WPM review band; 3 more are in the review band; only 6/18 fall in the preferred 100–115 WPM band.
- An explicit local request for 95–100 WPM did not reliably constrain the generated pace.
- Independent Google Live transcription of all 18 segments cut from the decoded final MP3 supports structural completeness to the final word, but 33 canonicalized replacement spans remain for lexical / pronunciation review.
- No human acoustic sign-off was performed; echo/doubling, narrator timbre, natural pauses and proper-name/Latin pronunciation remain UNKNOWN.

This result must not be accepted as a master and demonstrates that a persistent Gemini Live session plus natural-language pace requests is insufficient for full-book narration. Prefer a separately validated exact-recitation TTS model only after the central resource-control policy explicitly authorizes that model. The first `gemini-3.8-flash-tts` / Algenib A/B probe was rejected before provider send with `RESOURCE_UNKNOWN_MODEL`; do not bypass the guard.


## 7. Additional release checks from owner listening review (2026-12-30)

Add four explicit checks to every human listening pass:
1. Articulation of compounds and consonant endings, especially «вкривь-вкось» / «вкось»; no swallowed or blurred second component.
2. Natural, non-uniform pauses at logical boundaries, clause changes, parentheses and semicolon-separated catalogues. Avoid both flat monotony and mechanical stopping after every sentence.
3. Selective semantic accents and restrained, text-supported dry irony; neither constant emphasis nor comic overacting.
4. Source-scope closure: the final phrase of the delivered MP3 must match the end of the complete intended source range. A matching last ten words or a high ASR similarity within an intentionally truncated sample does not establish that the source range itself was complete.

Owner's subjective judgement on Take5: overall voice and perceived pace are good/comfortable. Preserve the tempo while refining phrasing; do not globally slow it.


## Take6d observed result — 2026-12-30

A complete combined §§1–4 diagnostic candidate now exists. Full MP3 decode passed and the final source sentence is complete. However, the three new logical turns measured 93.10, 144.90 and 107.64 WPM; the middle turn fails the 90–120 WPM outer band. Independent ASR of the delivered final MP3 is not verified and human listening has not been performed. This candidate must not be accepted as the master until the fast turn is addressed through source re-synthesis (never post-generation time stretching), independent MP3 ASR passes, and a human audition signs off.


## Take6e pace and transcription status — 2026-12-30

Take6e (two sequential turns, 54 / 98 words) is the most even current candidate. Its rates are 113.25 and 121.31 WPM; turn 2 is still HOLD because it exceeds the 120-WPM outer band. Full MP3 decode passed and the final frozen source sentence is complete. Independent ASR of the final MP3 has only verified the first 54-word segment (0.9515 sequence similarity); the second 98-word segment's guarded ASR lease expired before a transcript arrived. Human listening is still pending. Do not classify as a quality pass or accepted master.
