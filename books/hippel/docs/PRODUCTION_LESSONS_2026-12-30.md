# Production lessons — Hippel audiobook

**Date:** 2026-12-30  
**Canonical branch:** `book/hippel`  
**Status:** operating record for the §§1–3 pilot and the eventual full-book production

## 1. Resolve the requested unit before preparing audio

The owner's request for “three paragraphs” was clarified by context to mean **three consecutive numbered sections** of the book, not three short prose paragraphs and not an abbreviated sample of two already-heard paragraphs.

Current pinned pilot scope:
- §1 «Имя» — 83 words, 1 source paragraph.
- §2 «Семья» — 422 words, 8 source paragraphs.
- §3 «Родословное древо» — 845 words, 15 source paragraphs.
- Total: **1,350 words, 24 source paragraphs**, represented in the current revision by 18 whole-paragraph turns.

At the target 105–112 WPM, expected speech duration is approximately 12.1–12.9 minutes before structural pauses. Never describe a 60-second excerpt as a representative delivery of this scope.

## 2. Source and editorial preparation

Before every new scope:
1. Pin repository, commit, file path, Git blob SHA, raw source-slice SHA-256, and stress-marked script SHA-256.
2. Keep canonical lexical text separate from stress/pronunciation markup. Acute stress marks and formatting may be added, but words, morphology, punctuation and order must remain identical unless a human-approved editorial revision is logged.
3. Review agreement, declension, case government, participle agreement, pronoun antecedents, quotation and parenthesis scope, recurring names, theological/historical terms, numerals and foreign-language phrases.
4. Extend `editorial/CONSISTENCY_LEDGER.md` before freezing the next read-script. Carry all approved decisions forward; unresolved names and pronunciation stay explicitly open-review.
5. Run a lexical-fidelity diff after removing only allowed stress markup/formatting. A changed lexical word creates a new source revision and invalidates affected audio.

The §§1–3 preparation pins:
- Source: `onedayonemasterpiece/idea-hub`, commit `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`
- Path: `work/hippel-kreuz-und-querzue-ru/parts/001.md`
- Blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`
- Raw §§1–3 slice SHA-256: `434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02`
- Stress-marked script SHA-256: `23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f`
- Current 18-turn map SHA-256: `e743e16ead67bb56f9b38a25c3fb9de8c1224f15db3fa3cf6a6976a432f5d3ae`

## 3. Synthesis lessons

- Keep Algenib as the default narrator and use `gemini-3.8-live`.
- One coherent take uses one guarded `audiobooks` lease, one persistent provider task/WebSocket and a fixed voice/instruction; submit each next whole-paragraph turn only after server `turn_complete`.
- Keep whole paragraphs intact. The current 24 source paragraphs map to 18 turns; do not split sentences to make transport easier.
- A global or local tempo prompt is not a measured result. Compute WPM per turn from the exact submitted text and its own WAV duration.
- The prompt should explicitly prohibit end acceleration, lost endings, paraphrase, repetition of previous turns, and pronunciation drift; still judge only by receipts and audio.
- If guarded admission returns `RESOURCE_CONSUMER_BUSY`, do not bypass the guard, change the consumer, or create an alternate path to the provider. Confirm the previous job's terminal state and no uncertain operation, then make a fresh guarded attempt when the proper consumer is actually available.
- If session state is lost, preserve the raw turn WAVs and trace. Do not silently reconnect and append without marking a new session/take and reviewing timbre continuity.

## 4. Immutable run provenance — critical lesson

An earlier take used a 17-turn chunk map. The map was later revised to 18 turns, but some audit scripts continued to read the shared, now-current 18-turn map while calculating pace for older numbered WAVs. The resulting WPM report did not prove which text had actually been sent for each old WAV.

This is a provenance failure, not a harmless reporting detail:
- Never mutate the shared chunk map in place while any take depends on it.
- At the start of each take, persist an immutable run-scoped snapshot containing the exact full script, ordered chunks, paragraph ranges, per-turn text, word counts, per-turn SHA-256 values, source commit/blob and map SHA.
- Emit a `turn_input_submitted` event before every provider input and include run ID, turn number, paragraph IDs, word count and text SHA. At `turn_saved`, carry the same text SHA plus PCM/WAV bytes, sample count, duration and WAV SHA.
- All pace calculations must join the WAV with this run-scoped text SHA. Never join `turn-07.wav` to whichever chunk map happens to exist today.
- If the binding cannot be recovered, report pace as UNKNOWN. Do not invent a rate and do not use an audit script whose source-map version is not pinned.

For the old partial preview, the 11 preserved WAVs belong to an earlier run/map revision. The independent ASR transcript and MP3 decode/assembly evidence are retained as partial diagnostics, but the newer 18-turn pace calculator is not a valid way to recompute their per-turn WPM. The earlier WPM values in the restore note must remain provisional until the exact original run inputs are independently recovered.

## 5. Post-generation QA: required independent passes

### Container / decode
- Run `ffprobe` on the exact MP3 to be delivered; record codec, rate, channels, duration, bytes and SHA-256.
- Decode the entire file with FFmpeg using fatal-error mode (`-xerror`); require non-empty output and a duration matching the container within 150 ms.

### Independent transcription
- The independent recognizer is Google Live `gemini-3.5-transcribe-live`, not the synthesis model's transcript.
- The input under test is the final delivered MP3. If a full-asset request truncates, mark it failed and transcribe MP3-derived audio segments from the decoded PCM at recorded turn offsets.
- Compare the ordered full text to the pinned source with conservative normalization; report token totals, sequence similarity, insertions/deletions/substitutions, start/end checks, last ten contiguous words and final word.
- Preserve each ASR response and segment receipt. A transcription which ended early is not a pass. A per-turn ASR on original WAVs is a separate generation diagnostic, not final encoded-file verification.

### Audio assembly and signal
- Preserve every raw turn WAV, event trace and output transcript before assembly.
- Assemble only in source order. Target 500 ms intra-section pauses and 900 ms numbered-section boundaries by calculating the deficit after native leading/trailing silence; never blindly append a fixed duration.
- Reconstruct the assembled PCM independently from saved WAVs and gap receipts; require byte identity with the WAV master.
- Inspect exact repeated windows, sample peaks/clipping, RMS, DC offset, leading/trailing silence, pauses and boundary transients. Report measured data, not just PASS.
- No time stretching, playback-rate changes, crossfades, normalization, limiting, denoising, compression, pitch/formant alteration or other post-generation sound changes without explicit owner authorization. Rubber Band is prohibited by default.

### Human listening
Machine checks do not detect everything. A human must review the final MP3 for Algenib timbre stability, double/echo impression, naturalness of pauses, sentence phrasing, endings, and rare names/compounds/Latin. Do not claim human audition unless it actually occurred.

## 6. Failure modes already observed

| Failure | Lesson |
|---|---|
| A one-shot full-section or full-long-text request sounded rushed toward the end | One continuous multi-minute text request does not guarantee steady pace; use whole-paragraph turns in one persistent session. |
| Separate provider sessions per chunk changed timbre | Keep one persistent session for a coherent take; any reconnect is a separately reviewed event. |
| 16 sentence-level turns produced broad pace drift and user-disliked joins | Never split sentence-by-sentence; use complete paragraphs or adjacent paragraph groups. |
| Rubber Band/time-stretch and limiting caused poor joins/doubled impression and were not authorized | Do not use any post-generation tempo/signal processing unless the owner explicitly authorizes a reversible experiment. |
| A full-file Live ASR request stopped mid-§2 | Mark the full request FAIL; transcribe segments extracted from the final decoded MP3 and check the final words. |
| NumPy was unavailable in the host environment | Keep audit routines dependency-light; standard-library PCM16 RMS is sufficient for basic energy scans. |
| An ASR adapter did not pass through the audio file path | Verify the exact submitted MP3/segment path, bytes and SHA before the model call. |
| JSONL trace separators were escaped instead of real newlines | Parse the trace strictly as JSON Lines and verify each row/event. |
| Shared transport telemetry labeled the voice Aoede while the generation config sent Algenib | Treat the explicit `speechConfig`/runner configuration as authoritative; record the telemetry mismatch. |
| Mutable shared chunk map was reused for older WAV pace audit | Freeze an immutable map and text snapshot per run; otherwise pace is UNKNOWN. |

## 7. Current handoff state (2026-12-30, superseding earlier checkpoints)

- Take5 is a **complete diagnostic recording** of §§1–3: all 18 turns were generated and independently checked against the exact final MP3. Technical decode/assembly and structural coverage passed, but the pace gate failed (9 HOLD / 3 REVIEW / 6 PREFERRED). It is not an accepted master.
- Take6e is a **complete diagnostic candidate** covering §§1–4: it reuses the 18 Take5 turns and appends two §4 turns. Its exact final MP3 has now been independently transcribed in 20/20 MP3-derived segments, in four guarded `audiobooks` batches. Full-sequence ASR similarity is 0.968528 against the required 0.970000, so the strict ASR gate is FAIL. The final ten words and final word are exact; pure insertions/deletions are zero, but substitutions remain for editorial/listener review.
- Whole-master pace across Take6e is 10 HOLD / 3 REVIEW / 7 PREFERRED. Human listening has not been performed. Take6e is therefore not an accepted master.
- The private QA package is verified and ready: https://www.kaggle.com/datasets/zigomaro/hippel-take6e-final-mp3-asr-qa-20261230. The separate private audio package remains https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230.
- The earlier 11-turn preview and failed Take4 attempts remain historical diagnostics only; their status must not overwrite the complete Take5 / Take6e evidence.
- The next acceptance step is a human audition of the final Take6e MP3, focusing on Algenib continuity, echo/doubling, pauses, §4 name chain and participles, Latin `Seniori Familiae`, and the substitutions listed in the ASR report. Do not edit the canonical source from ASR alone. Do not apply post-generation tempo changes. A new synthesis take is not justified until the owner reviews these findings and the pace-control strategy.

## 8. Required handoff package for every pilot / book section

Every handoff must provide:
- exact scope, word count, paragraph count, and expected duration;
- pinned source and read-script hashes;
- run ID, immutable turn-map snapshot hash and per-turn text/audio hash pairs;
- per-turn pace table with provenance, not just a global average;
- full provider event trace and all raw turn WAVs;
- final MP3 metadata, SHA-256, full-decode result;
- independent final-MP3 Google Live transcript and word-diff receipt;
- signal/assembly audit and actual gap measurements;
- explicit PASS / FAIL / UNKNOWN for each gate;
- human-audition status, without claiming review that did not occur.

Do not hand off only an audio URL or only a status sentence.


## 9. Take5 — complete §§1–3 run and independent final-MP3 audit (2026-12-30)

### Run identity and disposition

- Task/run ID: `52a0a2db-cc45-4227-b215-8b6efec8fd6f`; runner: `run_sections_01_03_persistent_live_take5.py`.
- Model/voice: `gemini-3.8-live` / Algenib; one normal guarded `audiobooks` lease, one persistent provider session, no reconnect.
- Frozen run-input snapshot SHA-256: `83cb4137b52347f827b525e775405a46cbd413f682f4393b85e9910eff81445c`.
- 18/18 `turn_input_submitted` and 18/18 `turn_saved`; each saved WAV is bound to the exact submitted text by the same SHA-256 and snapshot hash.
- Complete scope: 1,350 source words, 24 source paragraphs, three numbered sections, 18 whole-paragraph/group turns.
- MP3 SHA-256: `645830adfaf5efb4284409f81fb61a5c7471951d4fd2ea32a173dbe544cb9d4f`; 13,517,324 bytes; 675.790 seconds; 24 kHz mono.
- **Disposition: diagnostic-only, not an accepted master.** All source text is present in the generated take, but pace fails badly.

### Exact turn pace table

WPM is calculated only from the immutable run snapshot's exact turn text and the corresponding WAV duration:

| Turn | Scope | Words | Seconds | WPM | Gate |
|---:|---|---:|---:|---:|---|
| 1 | §1 p1 | 83 | 54.80 | 90.88 | REVIEW |
| 2 | §2 p1 | 66 | 36.62 | 108.14 | PREFERRED |
| 3 | §2 p2 | 55 | 29.05 | 113.60 | PREFERRED |
| 4 | §2 p3 | 63 | 33.38 | 113.24 | PREFERRED |
| 5 | §2 p4 | 68 | 33.58 | 121.50 | HOLD |
| 6 | §2 p5 | 31 | 15.22 | 122.21 | HOLD |
| 7 | §2 p6–7 | 76 | 41.80 | 109.09 | PREFERRED |
| 8 | §2 p8 | 63 | 25.58 | 147.77 | HOLD |
| 9 | §3 p1 | 90 | 45.12 | 119.68 | REVIEW |
| 10 | §3 p2–3 | 103 | 54.25 | 113.92 | PREFERRED |
| 11 | §3 p4–5 | 95 | 44.91 | 126.92 | HOLD |
| 12 | §3 p6 | 64 | 32.93 | 116.61 | REVIEW |
| 13 | §3 p7–8 | 99 | 44.73 | 132.80 | HOLD |
| 14 | §3 p9 | 78 | 41.62 | 112.45 | PREFERRED |
| 15 | §3 p10 | 107 | 41.46 | 154.85 | HOLD |
| 16 | §3 p11–12 | 87 | 38.04 | 137.22 | HOLD |
| 17 | §3 p13–14 | 80 | 38.39 | 125.03 | HOLD |
| 18 | §3 p15 | 42 | 20.52 | 122.81 | HOLD |

Summary: median 120.59 WPM; minimum 90.88; maximum 154.85; first-to-last increase +35.13%; 9 HOLD, 3 REVIEW, 6 PREFERRED. Several short/local pace prompts (including 95–100 WPM) did not constrain actual output. The failure is systematic, not just one bad paragraph. A long persistent Live session therefore cannot be treated as a reliable audiobook pace controller. Never hide this behind the overall mean and never repair it by time-stretching.

### Independent transcription of the delivered MP3

This is the first full pilot where the independent recognizer was applied to the delivered MP3 rather than to the original generation WAVs:

1. The MP3 was fully decoded with FFmpeg to mono 24-kHz PCM.
2. The decoded MP3 PCM was cut into 18 segments using the exact turn sample lengths and the recorded gap deficits.
3. All 18 MP3-derived segments were streamed to the independent Google Live model `gemini-3.5-transcribe-live`, one admitted segment at a time; original provider WAVs were not used as ASR inputs.
4. Every segment produced non-empty final transcription text. The recognizer did not emit server `turn_complete` for these segments; each result was settled after at least eight seconds of transcription quiet. This settlement mode is recorded in the receipts and must not be misreported as a server turn-complete event.
5. Canonical full-sequence alignment after normalizing case, punctuation, stress marks, ё/е, dotted initials, and joined number strings: 1,325 source tokens, 1,327 ASR tokens, similarity 0.97662, 1,295 equal tokens, 33 replacement operations, zero pure deletion operations and zero pure insertion operations.
6. The final ten words are contiguous and exact; the final word is recognized as «одной». Segment coverage reached 18/18, including the final paragraph.
7. This supports structural completeness/no major truncation of the final encoded file, but **does not establish verbatim lexical correctness**. All 33 replacement spans require review as ASR error, inflection/name ambiguity, word-boundary segmentation, or possible spoken deviation. See the per-segment JSON, canonicalized alignment, and boundary checks.

### Decode, assembly and signal QA

- `ffprobe` succeeded and full FFmpeg decode with `-xerror -err_detect explode` succeeded.
- MP3 decoded frame count and duration exactly matched the WAV master.
- The WAV master was independently reconstructed from all 18 original turn WAVs and the saved gap deficits; PCM was byte-identical.
- 17 inter-turn gaps were measured and reconciled with 500-ms within-section and 900-ms section-boundary acoustic targets.
- Peak −0.389 dBFS; RMS −16.261 dBFS; clipped samples 0; DC offset −75.822 dBFS; repeated exact one-second PCM windows 0.
- These results establish technical decode and assembly integrity, not acoustic quality inside a generated turn.

### Human sign-off

No human audition was performed by the assistant. Echo/doubling, Algenib timbre stability, expressive phrasing, naturalness of pauses, and rare names / Latin pronunciation remain unverified. Do not call Take5 a master.

### Reusable diagnostic package

Private Kaggle dataset, status `ready` and file listing read back:
https://www.kaggle.com/datasets/zigomaro/hippel-three-sections-algenib-take5-20261230

It includes the complete MP3, immutable run snapshot, manifest, provider trace, per-turn pace table, final-MP3 independent transcripts, alignment and signal audit. Lossless WAV/FLAC and source turn WAVs remain in the protected DevCoveer run workspace.

## 10. New provider strategy for full-book work

Take5 establishes that `gemini-3.8-live` is not acceptable as the default long-form narrator under the tested prompting strategy. Google now documents Gemini 3.8 Flash TTS (`gemini-3.8-flash-tts`) as intended for exact text recitation, narration and audiobooks; Algenib is one of its prebuilt voices, and `speech_metadata.style` is the documented place for whole-turn delivery and pace direction. References:
- https://docs.cloud.google.com/gemini/platform/models/text-to-speech
- https://docs.cloud.google.com/gemini/platform/models/gemini/3-8-flash-tts
- https://firebase.google.com/docs/ai-logic/models

A 107-word A/B probe was prepared for the fastest Take5 passage (§3 p10, 154.85 WPM in Live) with two pace styles. The normal `audiobooks` resource guard rejected `gemini-3.8-flash-tts` before any provider request with `RESOURCE_UNKNOWN_MODEL`. No TTS WAV was generated. The required next prerequisite is an authorized central resource-control model-policy registration for the exact provider/model/consumer. Do not bypass this denial with a direct API key, REST call, alternate consumer, or unguarded SDK. After authorized registration, rerun the A/B, measure the actual rate, independently transcribe the WAV, review voice continuity and pronunciation, and only then select the TTS method for the full book.


## Listener review and continuation boundary — 2026-12-30

Owner listening feedback on Take5: overall Algenib voice and perceived tempo are comfortable; articulation of «вкривь-вкось» needs a cleaner second component, especially «вкось»; logical pauses should vary with syntax rather than sound uniformly spaced; add a few selective semantic accents; allow restrained dry irony only where the author signals it. Do not globally slow the voice. The owner also specifically praised the overall listening result as largely good.

Correct pronunciation/editorial note for §3: the source phrase is «мельничными, жерновыми и почечными камнями». Here «мельничными», «жерновыми» and «почечными» are coordinated adjectives modifying «камнями». Preserve «жерновыми»; «жернова́ми» is an instrumental plural noun form and would change the syntax of this construction.

Critical scope finding: Take5's last source paragraph ends deliberately with the open continuation «…выясняется из одной…». The next source paragraph, in the same pinned translation revision, begins «…легенды, которую в семействе хранили по преданию — а значит, не в Ноевом ковчеге с его пятью особыми замками. Из любопытства я расскажу её так, как получил». Thus the audible «из одной» at the end of the Take5 file is not an MP3 truncation of the encoded file; it is an incomplete source scope. The previous last-ten-word/ASR boundary check only confirmed the scoped script, not that the requested source unit ended at a complete sentence. Do not call that check a complete-book or paragraph-boundary pass. Every future take must record the intended source extent and compare the delivered final sentence with the complete canonical source extent.

§4 continuation prepared on 2026-12-30: two consecutive source paragraphs (152 whitespace-delimited words) were frozen with lexical wording unchanged and only stress marks added. Source commit `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`; part 001 blob `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`; part 002 blob `74f244d4fe4e1c4477935802cd8dcbaab4ca8104`. Three sequential complete-sentence inputs: 54 / 44 / 54 words. First completes the previous §3 sentence; second completes the first narrative paragraph of §4 and ends «…необыкновеннейшим для своего времени.» The exact frozen stress-marked read-script SHA-256 is `cc30d4d7e2945dfb02d8dd7245dfdbdc8607ea1cfab586960d7f1fb111721372`; raw lexical text SHA-256 is `0e61275fd1f4ff4f8051a950a4756aaf2b08267767f78e6da077163ccb61d823`; prepared-input JSON SHA-256 is `77f15a0e15d78ccc88a34e60509c0a9925089bb1d0c0b6639cdbcda77c88ed10`.

Performance directions for the two paragraphs: distinct but natural logical pauses; vary phrase cadence at clauses, parenthetical asides and semicolons; add sparse semantic accents; use light dry irony for the Noah's Ark aside, the Biblical qualification, and «Жаль — не принца, а его прекрасных волос!»; do not caricature. Keep a gently building catalogue and land the final clause without acceleration. Preserve «Сем» as printed in the translation; read «Адам / Сем / Хам / Иафет» distinctly. Pronunciation notes include Авессало́м, Самсо́н, Ио́сиф, Иафе́т. Carry forward the «вкось» and «жерновыми» notes.

Generation status: no Take6 audio has been generated. First runner attempt failed before provider invocation because the notebook `hippel-voice` cell had not been run (`KeyError: run_guarded`). Second attempt was cancelled after it queued no first text turn. Third attempt queued the first text correctly and passed guarded preflight, but admission returned `RESOURCE_CONSUMER_BUSY` before provider generation. Do not merge any files from those attempts; none contain completed Take6 audio. Wait for the authoritative `audiobooks` consumer to become available, then rerun the frozen 3-turn input through one guarded persistent Live session. Do not use an unguarded provider route or another consumer to work around BUSY.


Prepared script artifact: [`editorial/SECTION04_TWO_PARAGRAPHS_READ_SCRIPT_2026-12-30.md`](../editorial/SECTION04_TWO_PARAGRAPHS_READ_SCRIPT_2026-12-30.md). It contains the complete raw and stress-marked paragraphs, three exact turns (54/44/54 words), editorial decisions, and pinned checksums.


## Superseding generation checkpoint — Take6d, 2026-12-30

**This addendum supersedes the earlier same-day statements that no §4 audio had been generated.** Those statements were accurate before the successful fourth attempt; they are no longer the current status.

- Successful Take6d run: `3cec5d1b-198f-482d-8ad9-09b09d2715e7`; DevCoveer job `job_0e9b60b75c71e0bfbf1ee3b2` completed with exit code 0.
- Scope: two consecutive §4 paragraphs, 152 words, three sequential inputs of 54 / 44 / 54 words in one guarded `audiobooks` lease and one persistent `gemini-3.8-live` / Algenib session; no reconnects. Exact per-turn source/read-text hashes are bound to three saved WAV receipts.
- Combined master §§1–4 MP3 SHA-256: `60392569383d80d8001ffb3227e4c0b06e65f8d95ce0d2b380d9981c1c676e4c`; 15,208,364 bytes; 760.330083 seconds. Full FFmpeg fatal-error decode and ffprobe passed.
- Take6d frozen run snapshot SHA-256: `7323b3b99d260c49f1a68cf81cd50995281d0308cf4c6a29c4e0da45b5b44353`; stress-marked read script SHA-256 remains `cc30d4d7e2945dfb02d8dd7245dfdbdc8607ea1cfab586960d7f1fb111721372`.
- Per-turn pace: turn 1 93.10 WPM (REVIEW); turn 2 144.90 WPM (HOLD); turn 3 107.64 WPM (PREFERRED). Turn 2 is outside the 90–120 WPM hard review band. Do not mask this with aggregate pace or post-generation speed changes.
- Source boundary now completes: the full final sentence is «…всё без исключения делало его человеком необыкновеннейшим для своего времени.» The same-session provider diagnostic transcript contains it. This fixes the earlier incomplete Take5 scope, but it does not replace independent ASR.
- Independent ASR of the delivered final MP3 remains **NOT VERIFIED**. `gemini-3.5-transcribe-live` returned WebSocket HTTP 404; `gemini-3.8-live` transcription attempts did not produce an input transcript. Human audition also remains **NOT PERFORMED**. Therefore this is a diagnostic candidate, not an accepted master.
- Private Kaggle package (CLI readback verified all files): [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230). Full master: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-sections-01-04-opening-algenib-take6.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-sections-01-04-opening-algenib-take6.mp3). §4 continuation only: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-section04-continuation-take6.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-section04-continuation-take6.mp3). Access requires the signed-in Kaggle account to have permission.


## Preferred two-turn diagnostic candidate — Take6e (2026-12-30)

Take6e supersedes Take6d as the preferred listening candidate because it rebalanced the §4 paragraph into two whole-sentence turns (54 / 98 words) instead of three (54 / 44 / 54). The exact lexical script and stress-marked read script were unchanged; only the transport grouping changed. One guarded `audiobooks` lease, one persistent `gemini-3.8-live` session, Algenib voice, two sequential input turns, and no reconnects.

- Run ID: `194719fb-d591-426f-b0ef-f4d798e98359`; snapshot SHA-256 `8afdd1b3ec5077fa245c92c0953b908e57253e2daed159038a14230945043100`; prepared 2-turn input SHA-256 `368a1e9f4f81f6f899b2a1066d82816a0e4e90b2e5b3031150c8963c1c7b4ad6`.
- Turn WPM: **113.25** (54 words / 28.61 s, REVIEW/PREFERRED boundary) and **121.31** (98 words / 48.47 s, HOLD by 1.31 WPM). Turn-to-turn change is 7.12%, materially more even than Take6d (93.10 / 144.90 / 107.64) and Take6f (97.62 / 120.84). Take6e is the most balanced current candidate, but it does not formally pass the 120-WPM outer band on turn 2.
- Combined master MP3 SHA-256 `68900f1b94f29ef27c78e637d7300726798afa2e4fe292b610360666fe7322a0`, 15,079,244 bytes, 753.870042 s. §4 continuation-only MP3 SHA-256 `af1e3a1de66f94c846635d5816124777c80785e9ea5f47d7c16884926adbe048`, 1,550,924 bytes. FFprobe and full fatal-error FFmpeg decode passed.
- The final source sentence is complete in the frozen script and present in the Live diagnostic transcript: «…всё без исключения делало его человеком необыкновеннейшим для своего времени.»
- Independent ASR of the delivered final MP3 is **PARTIAL / NOT COMPLETE**. The first 54-word segment, cut from the fully decoded final MP3 with exact sample offsets, was transcribed by guarded `gemini-3.8-live` input-audio transcription: 51 expected tokens, 52 recognized, sequence similarity 0.9515; first and last 8 tokens match. ASR wrote «Жыл-был» rather than «Жил-был» and varied the rendering of the name chain («Адам, Сем, Хам и Афет»). The second 98-word segment was cut and queued for a separate guarded invocation, but that lease expired before a transcript was received. Therefore the final 98-word passage and final word are not independently ASR-confirmed.
- Human listening has not been performed by the production operator. The owner should audition the candidate for the requested pauses, irony, name articulation and final cadence. Do not label it an accepted master.
- Private Kaggle package (CLI file listing read back): [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230). Full master: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-sections-01-04-opening-algenib-take6e.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-sections-01-04-opening-algenib-take6e.mp3). Continuation only: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-section04-continuation-take6e.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-section04-continuation-take6e.mp3). Signed-in Kaggle permission is required.
- Take6f was also generated but is not preferred: its rates (97.62 / 120.84 WPM) have a larger turn-to-turn disparity than Take6e. Keep Take6d/6f as historical diagnostics; do not overwrite or merge them into Take6e.

## 11. Take6e — independent ASR of the complete delivered MP3 (2026-12-30, superseding prior partial-ASR note)

This section supersedes the earlier Take6e statement that only the first segment had independent transcription. The full final MP3 has now been independently transcribed in 20 MP3-derived segments, using four sequential guarded sessions. This is a complete diagnostic ASR run, **not an accepted-master sign-off**.

### Exact asset and coverage

- Input: `hippel-sections-01-04-opening-algenib-take6e.mp3`
- MP3 SHA-256: `68900f1b94f29ef27c78e637d7300726798afa2e4fe292b610360666fe7322a0`; 15,079,244 bytes.
- ffprobe: mono MP3, 24 kHz; duration 753.936 s. Full fatal-error FFmpeg decode passed.
- Decoded PCM: 18,092,881 samples; exact 20-segment sample coverage passed. Take5's last segment ends at sample 16,218,961; the §4 turns start at 16,233,841 and 16,929,601; the last turn ends exactly at sample 18,092,881.
- Every segment was cut from the decoded final MP3, not from its original synthesis WAV. Both the MP3-derived PCM24 and resampled PCM16 hashes are stored per segment.

### Independent recognizer and result

- Model: `gemini-3.5-transcribe-live`, language `ru-RU`, mode `VERBATIM`.
- All 20/20 segments produced non-empty final transcription text in four guarded `audiobooks` batches. No provider error events were recorded.
- The provider did not emit `turn_complete` in these ASR sessions. Each result was settled after eight seconds of quiet following the final transcript event; this is explicitly recorded and must not be described as a server `turn_complete`.
- Expected: 1,479 normalized tokens; recognized: 1,476. Sequence similarity: **0.968528 (96.8528%)** against the required **0.970000**. Alignment: 1,431 equal tokens; 48 expected tokens fell in 36 replacement groups; zero pure deletions and zero pure insertions. The strict independent-ASR gate is therefore **FAIL**, short by 0.001472 (0.1472 percentage points). Do not round this to PASS.
- The final ten words are contiguous and exact, and the final word «времени» is exact. This confirms the end boundary, but does not neutralize the substitutions elsewhere.
- Review-worthy differences include Latin `Seniori Familiae` rendered phonetically in Cyrillic; «Иафет» rendered as «и Афет»; «шеффенов»→«шефинов»; «галуны»→«галоны»; «ящичных»→«ящечных»; «складывавшийся»/«расправлявшийся»→imperfective alternatives; and several morphological/number/branch-label substitutions. Initialisms, number formatting and phonetic rendering contribute to the metric too. The adjective «жерновыми» was recognized correctly. Do not edit the canonical source from ASR alone.

### Signal, pace and human review

- Signal audit: PASS. Peak −0.213 dBFS; RMS −16.867 dBFS; clipped samples 0; exact repeated one-second windows 0; DC offset −75.948 dBFS.
- Whole-master pace uses all 18 Take5 turns plus the two Take6e turns: 20 in total. **10 HOLD** beyond 90–120 WPM; **3 REVIEW** outside the preferred 100–115 WPM band but within the hard band; only 7 preferred. HOLD turns: 5 (121.50), 6 (122.21), 8 (147.77), 11 (126.92), 13 (132.80), 15 (154.85), 16 (137.22), 17 (125.03), 18 (122.81), and 20 / Take6e turn 2 (121.31 WPM). Do not hide this with an overall mean.
- Human listening was **NOT PERFORMED**. Timbre continuity, echo/doubling, phrase naturalness, pauses and pronunciation remain open.

### Disposition and reproducible evidence

**AUTOMATED_QA_FAIL / pace HOLD / human audition NOT PERFORMED. Take6e remains a diagnostic candidate, not an accepted master.** No tempo or other post-generation processing was performed.

Private evidence dataset (status `ready`, version 1; all files read back):
https://www.kaggle.com/datasets/zigomaro/hippel-take6e-final-mp3-asr-qa-20261230

It contains the README, full segment transcripts, complete transcript, token alignment, signal audit, summary/status JSON, progress receipt, pace CSV and SHA-256 file manifest. The exact final MP3 remains in the separate private audio dataset:
https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230

The specialized transcription transport's local unit suite also passed: `tests/transcribe_test.py`, 11 passed on `live-interaction` commit `cbcba0b494f0eb33efec7e14864b8cc9c4cf9746`. Temporary encrypted authority datasets were deleted and verified absent after the QA kernel completed; the one-shot staging directory was removed. No raw provider key was exposed to the notebook.
