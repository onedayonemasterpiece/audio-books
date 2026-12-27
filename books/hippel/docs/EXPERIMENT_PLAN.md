# Hippel audiobook laboratory — experiment plan

**Status:** Secure Kaggle preflight completed end-to-end. Encrypted authority delivery, dataset attachment, notebook execution, metadata verification and temporary-dataset cleanup are confirmed. Audio generation is currently blocked by missing production admission for the `audiobooks` consumer and `gemini-live-1` model-specific numeric quota policies; do not add a raw `GEMINI_API_KEY` Kaggle Secret.  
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


### Secure Live handoff preflight — 2026-12-27

A second run validated the protected delivery path instead of relying on a manually configured Kaggle secret.

- DevCoveer job: `job_52d12cfe7b199af76c2b2422`, succeeded, exit code 0.
- Secure task: `4933ca89-d2e0-41ab-9432-ce430b666583`.
- Kaggle kernel: [`richss777/hippel-gemini-live-audiobook-lab`](https://www.kaggle.com/code/richss777/hippel-gemini-live-audiobook-lab), version 2, `COMPLETE`.
- The secure runner waited until both private, run-scoped datasets were `ready` (version 1), then pushed the notebook. A post-push metadata pull confirmed exact `dataset_sources` equality; no invalid-source warning was emitted.
- The notebook decrypted the encrypted authority bundle in memory, installed private SDK 0.1.14, validated §2 as 422 words / 8 paragraphs, and connected to the expected Live authority with a matching ledger and Vault-wrapped key delivery.
- Admission was correctly rejected: `audiobooks_consumer_enabled=false`, `gemini_live_1_registered=false`, zero enabled model-specific policy rows, zero distinct quota scopes. `provider_call_made=false`.
- Both private datasets (`richss777/hippel-live-cipher-4933ca89d2` and `richss777/hippel-live-key-4933ca89d2`) were deleted after terminal status. Their absence was verified by a subsequent authenticated inventory query (`No datasets found`).
- Preflight output: `hippel_live_preflight.json`, 402 bytes, SHA-256 `f92dca8cbb9e14b363f6d9a1218c58c590b971369390442b7d6415ce6a8d8409`.
- Kaggle log: 5,385 bytes, SHA-256 `3ad9fd5110fbb9c199836cd3acabc4ab88922e776ba53a0505c96bfd7e422c39`.
- Run receipt: [`2026-12-27-kaggle-secure-preflight.json`](../runs/2026-12-27-kaggle-secure-preflight.json).

This is a successful secure-preflight/integration result, **not an audio result**. No Gemini request was made; no manifest, transcript, WAV, or FLAC exists. The remaining blocker is owner-authorized production admission in [ai-resource-control PR #37](https://github.com/onedayonemasterpiece/ai-resource-control/pull/37) and verified current numeric quotas for `gemini-live-1`. Never borrow another model's quotas or bypass the guarded SDK with a raw provider key.
