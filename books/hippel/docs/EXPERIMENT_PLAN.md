# Hippel audiobook laboratory — experiment plan

**Status:** No new Hippel run has been verified under the target Kaggle account `zigomaro` since `2026-12-27T10:39:39.517000Z`. A later secure preflight executed under `richss777` because of a DevCoveer routing mistake; it is recorded as out-of-scope and does not count as a project run. A profile-correct secure launcher is still required. Separately, production Live admission remains blocked for `audiobooks` / `gemini-live-1`; do not add a raw `GEMINI_API_KEY` Kaggle Secret.  
**Branch:** `book/hippel`  
**Date:** 2026-12-27

## 1. Product question

Can Gemini Live produce a Russian literary narration that sounds like a compelling audiobook reader, not like a conversational assistant reading a prompt?

The experiment succeeds only if a listener wants to continue listening and the spoken text remains faithful to the reviewed Russian translation. API success, non-empty audio, and a plausible transcript are necessary technical signals, not acceptance.

## 2. Pinned source passage

- Work: Theodor Gottlieb von Hippel, *Kreuz- und Querzüge des Ritters A bis Z*.
- Russian working title: «Крест-накрест и вкривь-вкось. Похождения рыцаря от А до Я».
- Canonical translation repository: [onedayonemasterpiece/idea-hub](https://github.com/onedayonemasterpiece/idea-hub).
- Path: `work/hippel-kreuz-und-querzuege-ru/parts/001.md`.
- Source commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`.
- Git blob for the source part: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`.
- Selected unit: § 2, «Семья».
- Length: 422 whitespace-delimited words.
- The notebook embeds only this short passage verbatim with commit/blob provenance. It does not contain the full translation or any scans. The full canonical text remains in the private `idea-hub` repository.

The translation project reports all 184 sections translated and the D1 literary pass complete. The print-scan D2 review is still in progress (through §134 at the pinned source snapshot), with explicitly documented unresolved gaps. The sample is suitable for a pilot, but is not a claim of final publication readiness.

### Why the text is embedded

Kaggle's unauthenticated request to `raw.githubusercontent.com` returned HTTP 404 because `idea-hub` is private. The first Kaggle run failed at source retrieval before reaching Gemini. To avoid a private repository token in the notebook, v2 embeds only the approved 422-word §2 excerpt and records its source commit and blob SHA. Do not expand this to other sections or copy the complete translation.


### Kaggle execution evidence — 2026-12-27

- Kernel: [zigomaro/hippel-gemini-live-audiobook-lab](https://www.kaggle.com/code/zigomaro/hippel-gemini-live-audiobook-lab), version 2.
- Status read-back: `KernelWorkerStatus.COMPLETE`.
- Notebook task marker: `650c2f71-7e64-49db-a22e-42d2f3ac99ce`.
- The log confirms §2 has 422 words and 8 paragraphs and the source commit/blob SHA match the pinned translation.
- The log reports `Gemini credential available: False`; output read-back is `hippel_live_preflight.json` with `blocked_missing_kaggle_secret` (86 bytes; SHA-256 `3856652ee6fc71f01871eba76b19cd24fd6361dcae303876b250dd50f78040c7`).
- No WAV/FLAC, transcript, or manifest was generated because the Live API was not called. See [run receipt](../runs/2026-12-27-kaggle-v2-preflight.json).

## 3. Main hypothesis: Live as a text-to-voice renderer

Use the stable `gemini-live-1` model through the Live API:

1. Send the reviewed Russian passage as a text turn.
2. Request audio output and one selected voice.
3. Give the model a narrator brief through the session system instruction.
4. Save the raw 24 kHz, 16-bit PCM response as WAV; create a lossless FLAC when ffmpeg is available.
5. Keep the output transcription as a diagnostic trace, not as the authoritative source text.
6. Listen to the result and record linguistic, dramatic, and acoustic observations.

The model is instructed to read verbatim. It must not paraphrase, add framing phrases, explain historical context, or silently repair the translation. A transcript comparison helps locate possible omissions and additions, but ASR/transcription errors must be separated from genuine spoken-text deviations by listening.

## 4. A/B tests

### A — restrained literary reading

Warm, clear, confident narrator; moderate pace; precise articulation; subtle irony; natural punctuation-driven phrasing. No theatrical overacting.

### B — more vivid audiobook storyteller

The same exact text and voice, but with a stronger sense of scene, slightly wider dynamic range, clearer rhetorical turns, and a more engaging cadence. Keep the irony dry and intelligent; do not turn it into caricature.

The first successful audio take should provide the technical baseline with the B-style narrator brief. After listening, run A on the same passage and compare. Then compare a small number of alternative voices selected from the current voice catalogue. Do not change text, voice, and acting style simultaneously in a comparison that is meant to isolate one variable.

## 5. Text-before-audio workflow

Before accepting a passage for production:

1. Retrieve the exact pinned Russian text and record its commit/blob identity.
2. Read it aloud manually or review it with a Russian-language editor.
3. Create a separate read-aloud script only when a specific change is justified: stress, pronunciation note, expansion of an abbreviation, or a correction of a real translation defect.
4. Record every change as a visible before/after edit. Never rewrite the source translation in the audio notebook.
5. Preserve an untouched source-text copy beside the edited read-aloud script.

The first §2 sample has a short editorial watchlist: the satirical family term «готки», the metaphor «восковые носы», the compound adjective «евангелическо-лютеранскому», and the deliberately ironic proverb. These are not presumed errors. They are places to listen carefully for stress, articulation, and an unnatural reading.

## 6. Editing policy

- Keep the original raw audio for every generated take.
- Build a separate mastered file; never overwrite the raw recording.
- At first, only allow leading/trailing silence trimming and deliberate paragraph-boundary spacing.
- Do not automatically remove internal pauses or breaths. They may carry syntax, irony, or dramatic timing.
- Any manual cut must be recorded with timestamps and a reason.
- Keep a manifest with source revision, model ID, voice, prompt revision, generation timestamp, output checksum, duration, and editorial decisions.

## 7. Comparison with conventional TTS

Live is a hypothesis, not a pre-approved replacement for TTS. After the first Live take is reviewed, select a currently available conventional TTS model and render the same approved read-aloud script. Compare:

- naturalness of Russian stress and endings;
- preservation of the text;
- prosody and long-sentence handling;
- voice character and narrator engagement;
- audible glitches, repetitions, clipping, and missing words;
- human editing time and total generation cost.

Do not assume Live is unlimited or free at arbitrary volume. Gemini Live 1 has free-tier quotas/rate limits; paid use is token-billed, including audio output. Check the live rate-limit page and current project tier before scaling.

## 8. Acceptance gate for the first passage

A sample can be marked accepted only when all are true:

- The complete §2 text is present in the audio.
- No unexplained insertions, omissions, or paraphrases remain.
- Proper names, compounds, endings, and punctuation are intelligible and natural in Russian.
- The narrator sounds engaging without exaggerated acting.
- No audible clipping, dropouts, harsh transitions, or unexplained silence occurs.
- The listening rubric is completed and the raw WAV, optional FLAC, mastered audio, transcript, and manifest are saved.

The first run is an experiment, not publication approval.


### Misrouted secure handoff preflight — 2026-12-27

A protected preflight completed, but it was run under the wrong Kaggle account and is not accepted as a Hippel project run.

- Actual account/kernel: `richss777/hippel-gemini-live-audiobook-lab`, version 2, `COMPLETE`.
- Intended account/kernel: `zigomaro/hippel-gemini-live-audiobook-lab`.
- Task ID: `4933ca89-d2e0-41ab-9432-ce430b666583`.
- DevCoveer job: `job_52d12cfe7b199af76c2b2422`, succeeded.
- The protected handoff technically worked: encrypted bundle loaded; private SDK 0.1.14 installed; pinned §2 text validated at 422 words / 8 paragraphs; exact dataset sources read back; both private datasets deleted and absence verified.
- Authority preflight: connection true, ledger match true, Vault-wrapped key delivery true. Admission remained blocked: `audiobooks_consumer_enabled=false`, `gemini_live_1_registered=false`, enabled model policy rows 0, numeric policy ready false. No provider call and no audio.
- Output SHA-256: preflight `f92dca8cbb9e14b363f6d9a1218c58c590b971369390442b7d6415ce6a8d8409`; log `3ad9fd5110fbb9c199836cd3acabc4ab88922e776ba53a0505c96bfd7e422c39`.
- The receipt now marks this run `misrouted_out_of_scope_execution` and `accepted_as_target_project_run=false`.

**Actual target account state:** `zigomaro/hippel-gemini-live-audiobook-lab` remains `COMPLETE` with `lastRunTime=2026-12-27T10:39:39.517000Z`. No later launch under `zigomaro` has been verified. Its `hippel-live` dataset inventory is empty.

The cause was account routing: `events-bot*` project calls select `richss777`; `regional-knowledge-base` calls to the official `kaggle_cli` select `zigomaro`. The previous wrapper was executed through `events-bot-new` and explicitly required `KAGGLE_USERNAME=richss777`. Ordinary `run_tool` in the RKB project did not expose Kaggle credentials in process environment, so do not simply run the old wrapper there. A safe profile-correct execution path is still required.

 No Gemini request was made; no manifest, transcript, WAV, or FLAC exists. The remaining blocker is owner-authorized production admission in [ai-resource-control PR #37](https://github.com/onedayonemasterpiece/ai-resource-control/pull/37) and verified current numeric quotas for `gemini-live-1`. Never borrow another model's quotas or bypass the guarded SDK with a raw provider key.


## §2 persistent Live and tempo-controlled candidate — 2026-12-29

The prior five independent generations each opened a new Live connection, which introduced speaker reinitialization between chunks. The corrected pipeline uses one guarded Live session, one provider task and one connection for 16 sequential complete-sentence turns. Voice Algenib and narrator instruction are set once. The shared provider's readiness gate and queued_at dispatch timestamp are mandatory; explicit input_dropped events fail the turn instead of being silently skipped.

**Prompt-only pacing failed.** Native per-sentence rates ranged from 87.27 to 144.20 WPM; the final turn was 31.6% faster than the first. Per-turn prompt feedback was not reliable.

**Tempo-controlled candidate created.** FFmpeg Rubber Band was applied independently to each sentence WAV with pitch/formant preservation; target 103 WPM measured on each complete sentence. A soft 0.95 peak guard removed time-stretch overshoot; master has zero clipped samples. The stitched candidate is 4:10.535. It retains source order and native boundary silence, with 280 ms same-paragraph and 500 ms paragraph-boundary targets.

**Independent ASR:** all 16 final sentence WAVs were separately transcribed through short guarded Gemini Live input-audio transcription sessions. Normalized token totals are 419 expected / 419 transcribed and ordered sequence similarity is 98.57%. There are local ASR substitutions/compound segmentation uncertainties; turn 13's possible omission of «за» also appears on the raw pre-stretch ASR, while the generation session output transcript includes «Из-за». Resolve by listening, not by accepting the ASR word diff as fact. No complete sentence repeat or reordering was found.

**Candidate status:** private Kaggle dataset [zigomaro/hippel-rubberband-02-20261229](https://www.kaggle.com/datasets/zigomaro/hippel-rubberband-02-20261229), read-back `ready`. Human listening is not yet performed; timbre, stress and literary delivery are therefore not accepted. Do not begin full-book rollout before listening review.

See [persistent Live protocol](PERSISTENT_LIVE_SESSION_PROTOCOL.md), [restore context](RESTORE_CONTEXT.md#17-latest-verified-section-2-result--2026-12-29), and [machine-readable run receipt](../runs/2026-12-29-persistent-live-rubberband-candidate.json).


## User listening rejection and corrected next experiment — 2026-12-29

The user listened to the 103-WPM Rubber Band candidate and rejected it. It sounded fragmented due to overly frequent joins (the runner emitted one audio turn per sentence, including very short sentences); joins were perceived as rough; the finished audio also had an echo/doubled-audio impression. The user had **not** authorized post-generation time-stretching, so this processing itself violated the requested method. The candidate must remain marked rejected and must not be used as the basis for the full book.

One positive outcome remains: the Algenib voice stayed consistent across the text turns when generated inside one persistent Live session. Preserve that.

### Next test — requirements

- Keep one persistent Gemini Live session and set Algenib and the narrator system instruction once.
- Prepare logical chunks of approximately 45–60 seconds. Each chunk should contain several adjacent complete sentences, grouped by syntax and meaning. Prefer natural paragraph boundaries when the duration works; combine neighbouring paragraphs where appropriate. Do not create a cut after only a few words and do not produce one turn per sentence.
- Pace is controlled during generation by choosing bounded source chunks (not enormous multi-minute prompts) and reading them as sequential turns in the same Live session. Do not use Rubber Band, time-stretch, speed changes, pitch/formant processing, normalization, limiting, denoising or other post-generation alteration without explicit authorization.
- Preserve the original Live PCM per turn. Assemble in order with strict non-overlap and no cross-fades. Validate every turn-to-source mapping, sample count, buffer ownership and total master sample count. Record natural pauses only at intentional semantic/paragraph joins.
- Investigate the echo on the raw source outputs. Compare a single raw turn to its placement in the master; audit event order and PCM buffer append counts, sample offsets and cross-correlation around joins. Do not assume the previous echo was caused by Rubber Band: exact cause is still UNKNOWN.
- ASR checks text fidelity and possible duplicates/omissions. It is not an acoustic listening or echo detector.
- The previous delivery was presented without the assistant actually auditioning it. This is a process failure. Do not claim that listening occurred when it did not. If the current execution environment offers no reliable audio playback/audition path, record that limitation and do not mark the sample accepted pending an actual listening review.

The detailed authoritative next-step protocol is [PERSISTENT_LIVE_SESSION_PROTOCOL.md](PERSISTENT_LIVE_SESSION_PROTOCOL.md). The machine-readable receipt [2026-12-29-persistent-live-rubberband-candidate.json](../runs/2026-12-29-persistent-live-rubberband-candidate.json) records the user's rejection and the unauthorized processing.


### Proposed next §2 chunk map — pinned source, not yet generated

The source has 422 whitespace-delimited words and 16 sentences. The next pilot uses six whole-paragraph blocks, estimated at 105 WPM. This produces five joins rather than fifteen:

| Block | Paragraphs | Words | Estimated duration |
|---|---:|---:|---:|
| 1 | 1 | 66 | 37.7 s |
| 2 | 2 | 55 | 31.4 s |
| 3 | 3 | 63 | 36.0 s |
| 4 | 4–5 | 99 | 56.6 s |
| 5 | 6–7 | 76 | 43.4 s |
| 6 | 8 | 63 | 36.0 s |

These are planning estimates, not a promise of generated WPM. Use the exact source ranges and per-block SHA-256 values in [the chunk-map receipt](../runs/2026-12-29-next-pilot-chunk-map.json). Do not apply any post-generation tempo changes. The next run is not yet started.
