# Restore context — Hippel audiobook lab

**Last updated:** 2026-12-27 (recovery review after the reported Kaggle launch pause)  
**Repository:** `onedayonemasterpiece/audio-books`  
**Working branch:** `book/hippel`  
**Purpose of this file:** durable working memory for future ChatGPT windows. Read this file before continuing work; update it after every material launch, code change, blocker, or verified result.

> **Scope guard:** this is the Hippel audiobook laboratory. It is not the RKB book-ingestion pipeline, RKB/BGE, or the VK comments monitor. Never transfer their run statuses, task IDs, queues, or incident explanations into this project.

## 1. Product goal

Produce and critically evaluate a short Russian audiobook sample from the existing translation of Theodor Gottlieb von Hippel's *Kreuz- und Querzüge des Ritters A bis Z*. The first target is § 2 «Семья» (422 words, 8 paragraphs).

The success criterion is not that Gemini returns audio. The output must sound like an engaging, skilled literary audiobook narrator; Russian stress, endings, syntax, unusual vocabulary, irony and pacing must sound natural. The spoken text must remain faithful to the reviewed translation. Listen to the complete audio and record timestamped observations before accepting any take.

Gemini Live is being tested because it may allow the desired expressive text-in/audio-out workflow. It is not assumed to be unlimited, free at arbitrary volume, or automatically better than conventional TTS. Compare with a conventional TTS system after establishing a human-reviewed Live baseline.

## 2. Canonical translation and pinned pilot

- Translation repository: `onedayonemasterpiece/idea-hub`.
- Book directory: `work/hippel-kreuz-und-querzue-ru/`.
- Source file: `parts/001.md`.
- Pinned source commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`.
- Source Git blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`.
- Pilot section: § 2, «Семья».
- Pilot size: 422 whitespace-delimited words / 8 paragraphs.

The translation project reports §§1–184 translated and D1 literary review complete. D2 collation against first-edition scans had reached §134 at the pinned snapshot. There are known textual gaps; do not describe the whole translation as finally textologically verified.

Only the approved pilot passage is embedded in the Kaggle notebook. Do not copy the full translation or source scans into this repository. Any future excerpt must be explicitly pinned to a source commit and blob SHA.

## 3. Repository and working files

- Branch: `book/hippel`.
- Last branch head independently read during this recovery review: `2189febbba00308e295d7616cef9c21907aa6965`, commit time `2026-12-27T11:35:50Z` (this is the latest GitHub branch commit observed in that check, not proof that no uncommitted/local work exists).
- [Hippel README](../README.md)
- [Experiment plan](EXPERIMENT_PLAN.md)
- [Quality criteria](QUALITY_CRITERIA.md)
- [Kaggle notebook](../notebooks/hippel_live_voice_lab.ipynb)
- [Kaggle metadata template](../notebooks/kernel-metadata.json)
- [Secure Kaggle runner](../tools/secure_kaggle_runner.py)
- [Run receipts](../runs/)

The metadata template intentionally contains an empty `dataset_sources`. The two run-scoped private dataset references must be injected only into a temporary staged metadata copy, never committed to the repository.

## 4. Current execution status — distinguish evidence from reports

### Last repository-backed Kaggle run

The latest concrete run receipt committed in this branch is the historical v2 preflight:

- Kernel: [`zigomaro/hippel-gemini-live-audiobook-lab`](https://www.kaggle.com/code/zigomaro/hippel-gemini-live-audiobook-lab), version 2.
- Task marker: `650c2f71-7e64-49db-a22e-42d2f3ac99ce`.
- Status read-back: `KernelWorkerStatus.COMPLETE`.
- The notebook verified the pinned §2 text as 422 words / 8 paragraphs.
- Output: `hippel_live_preflight.json`, 86 bytes, SHA-256 `3856652ee6fc71f01871eba76b19cd24fd6361dcae303876b250dd50f78040c7`.
- Preflight status: `blocked_missing_kaggle_secret`.
- `live_api_called=false`, `audio_generated=false`; no WAV/FLAC, transcript or audio manifest exists for that run.
- Receipt: [`2026-12-27-kaggle-v2-preflight.json`](../runs/2026-12-27-kaggle-v2-preflight.json).

This v2 receipt is historical. It describes the old manual Kaggle Secret preflight and is **not** evidence that the later encrypted delivery path ran or generated audio.

### Later secure-runner activity reported in the inherited conversation

The owner-provided conversation transcript reports that the work subsequently progressed through: investigation of the `events-bot` secret-delivery design; inspection of the central Live authority and limiter; implementation of split encrypted Kaggle inputs; runner/notebook updates; private SDK wheel build; staged source copies; a secure Kaggle launch attempt; waiting for a terminal kernel result; recovery-snapshot checks; Kaggle dataset inventory and kernel-status checks.

However, that transcript does not include the exact final secure-runner task/job ID, generated `task_run_id`, Kaggle kernel version, terminal status, output file checksums, or dataset-deletion read-backs. The repository's latest checked-in run receipt is still v2. Therefore the exact latest runtime state after those reported operations is **UNKNOWN** until independently read from the official Kaggle CLI and the runner/job receipts.

Do not state that v3 or a secure run completed, that audio exists, or that temporary datasets were deleted without exact evidence. The owner stopped the previous window after observing roughly an hour without new Kaggle launches; treat the launch pause as a real unresolved incident, not as proof that Kaggle itself is hung.

## 5. Confirmed runner defect to address before another push

Current inspected file: `books/hippel/tools/secure_kaggle_runner.py`, Git blob SHA `816fc3e009909330c46718fbb3d5b2dbfd9dfc48`.

Static inspection found a concrete bug:

- The module calls `re.search(...)` after `kaggle kernels push` to validate the success message.
- The module does **not** import `re`.
- If the push command succeeds, evaluation reaches `re.search` and raises `NameError` before the runner records the terminal kernel state.
- At that point `push_attempted=True` and `terminal_state="NOT_STARTED"`. The `finally` cleanup condition only deletes datasets for a confirmed terminal state or when no push was attempted. Therefore this exception path skips cleanup and may leave the two private input datasets behind.
- The exception handler emits a generic error code/type, but the normal durable JSON receipt is written later in `main()`; an exception at this point can therefore also leave no normal run receipt.

This is a **confirmed source-level defect**. It is a plausible explanation for a failed/aborted launcher window, but no runtime trace has yet tied this exact exception to the reported hour-long launch gap. Do not claim causality until the relevant runner log/job output is read.

Required repair and safety checks before another push:
1. Add the missing standard-library import.
2. Make all post-push exceptions produce a durable redacted receipt containing `task_run_id`, kernel ref, push-attempted state, phase, dataset refs, last known kernel status and cleanup state; never put secrets, ciphertext, Fernet key or subprocess output containing credentials in the receipt.
3. Reconcile kernel status before cleanup. If status is confirmed terminal, delete both datasets and verify they are absent from the authenticated Kaggle inventory. If status is unknown/nonterminal, retain datasets and record the reason; never delete inputs still potentially needed by a running kernel.
4. Ensure an exception after successful push does not strand cleanup forever: persist exact dataset refs and allow a safe recovery/cleanup operation after terminal status is independently confirmed.
5. Add a static test that catches the missing import / undefined names and tests the post-push exception paths.

Do not start a duplicate kernel until the existing kernel's latest status and any possibly in-flight runner are reconciled.

## 6. Secure Gemini authority and Kaggle data lifecycle

The intended secure design follows the active split-dataset pattern investigated in `events-bot`:

1. Canonical Google provider keys remain in Supabase Vault. They must not be copied to Kaggle, notebook source, normal logs, Git, or plaintext runner receipts.
2. A trusted production container reads only the dedicated Live authority URL, service credential, and ledger ID. The runner obtains an encrypted bundle and a separate Fernet key over the trusted SSH path.
3. DevCoveer uses the authenticated local Kaggle CLI profile `zigomaro` to create two **private**, run-specific Kaggle datasets:
   - cipher dataset: `secrets.enc` plus the checksum-pinned private SDK wheel;
   - key dataset: only `fernet.key`.
4. The runner attaches those datasets only in a temporary copy of `kernel-metadata.json`. The checked-in metadata template remains empty.
5. The notebook decrypts the authority bundle in memory. It does not carry a local Google provider key and invokes Gemini only through `ai-resource-control` `run_guarded(consumer="audiobooks")`, with the provider key delivered through the lease-bound Vault-backed path.
6. After a confirmed terminal kernel status, the runner deletes both private datasets and verifies their disappearance using the authenticated Kaggle inventory. On unknown or nonterminal status, retain them until the run can safely be reconciled; record why.

Never print, persist, commit, or expose provider keys, authority service credentials, Fernet keys, plaintext bundles, ciphertext, SSH output, or secret-bearing subprocess output. Do not ask the owner to paste secrets into chat.

The local DevCoveer identity `zigomaro` is the Kaggle actor. The production container supplies encrypted authority material; it is not itself the Kaggle CLI identity. Use the official Kaggle CLI route through DevCoveer for kernel push/status/output and dataset inventory/delete verification. Do not treat denied Kaggle connector calls as evidence about the official CLI state.

## 7. Live admission dependency — do not bypass fail-closed

As of the latest GitHub read-back in this recovery review, [`ai-resource-control` PR #37](https://github.com/onedayonemasterpiece/ai-resource-control/pull/37) is **OPEN and DRAFT**, not merged:

- Title: Register audiobook Live consumer without enabling unverified quota.
- Head SHA: `c8f47784149b2d7fd1e631ce13dbdf72cfd8444d`.
- It adds the `audiobooks` consumer and a dedicated `gemini-live-1` model group.
- It deliberately adds **no enabled numeric quota policy rows**.
- The source-only migration has not been applied to the canonical production authority, according to the PR body.

The existing authority was previously read-only checked and did not yet contain the `audiobooks` consumer, the `gemini-live-1` model, or enabled numeric policies for it. Re-check the live authority before any provider call; the PR being open is not enrollment. Deployment and quota enrollment require the normal authorized owner path. Never copy Gemini 3.8 Live policy numbers to `gemini-live-1` without current model-specific evidence. Until admission is confirmed, the notebook must fail closed before contacting Google.

## 8. Model and audio design

- Model candidate: `gemini-live-1`.
- API: Live/BidiGenerateContent over WebSocket via the pinned `google-genai` SDK, API version `v1beta`.
- Input: approved Russian text turn.
- Output: native audio only; output transcription may be retained as a diagnostic trace.
- Audio: raw 24 kHz, 16-bit PCM saved losslessly as WAV; FLAC may be created with ffmpeg.
- First voice candidate: `Aoede`; verify against the current supported voice catalogue before run.
- Narrator direction: engaging, warm, confident literary storyteller, controlled expressiveness, natural syntax-led phrasing and dry irony. Read the supplied text verbatim. No greetings, summaries, interpretation, added words or paraphrase.

Gemini Live is not an unlimited service. Confirm current usage limits and pricing before increasing volume. The first experiment is only a short pilot.

## 9. Quality gates and editing rules

Use [QUALITY_CRITERIA.md](QUALITY_CRITERIA.md) for the full rubric. Minimum gates include:

- exact source text fidelity, with every deviation checked by listening;
- natural Russian stress, endings, names, compounds and historical vocabulary;
- syntax-aware phrasing for long sentences;
- engaging narrator delivery without caricature;
- no clipping, gaps, duplicated chunks, harsh edits or unexplained silence;
- raw audio preserved; mastering is a separate reversible artifact;
- every manual cut recorded with timestamps and reason;
- timestamped human listening notes and source/model/voice/prompt/output checksums.

For §2, listen especially to «готки», «восковые носы», «евангелическо-лютеранскому» and the deliberately ironic proverb. These are watch-list items, not presumed translation errors. Do not let ASR/transcript mismatch alone prove a speech error; classify likely ASR errors separately and resolve material discrepancies by listening.

Compare at least two controlled narration directions on identical text and voice before changing multiple variables. Compare a current conventional TTS system only after a human-reviewed Live baseline is available.

## 10. Recovery procedure for the next window

1. Read this file first, then `README.md`, `EXPERIMENT_PLAN.md`, `QUALITY_CRITERIA.md`, the notebook, metadata template, secure runner and any files under `runs/`.
2. Read the exact current runner job/process result and its durable receipt, if present. Recover `task_run_id`, kernel version, dataset refs and phase. Do not start a new run merely because a prior window stopped responding.
3. Query the official Kaggle CLI as profile `zigomaro`: list the exact kernel/version/status and its latest outputs; also enumerate both temporary dataset slugs. Reconcile any active or unknown kernel before deciding whether a new push is safe.
4. Compare those live results with committed receipts. Record each observation with timestamp, exact status, task/run/version identifiers, output filenames/checksums and dataset cleanup read-back.
5. Re-stage the current runner source from `book/hippel` into DevCoveer and validate that exact staged file; do not reuse `.devcoveer/runtime-tmp/hippel-launcher/secure_kaggle_runner.py` until it is synchronized. Verify no live run needs the old datasets.
6. Re-check the production Live authority and PR #37 deployment state. Do not bypass missing consumer/model/policy admission.
7. Only then make one controlled secure launch. Poll to a terminal status, download output, and verify both private datasets were deleted and are absent from the authenticated inventory.
8. Do not mark the audio experiment as successful until a WAV/FLAC with checksum exists, the complete sample has been listened to, and the quality rubric is filled in.
9. Update this file and add a run receipt with exact evidence before ending the work window.

## 11. Source and model references

- Translation project: https://github.com/onedayonemasterpiece/idea-hub/tree/main/work/hippel-kreuz-und-querzuege-ru
- Pinned translation source: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/parts/001.md
- Kaggle kernel: https://www.kaggle.com/code/zigomaro/hippel-gemini-live-audiobook-lab
- Live authority registration PR: https://github.com/onedayonemasterpiece/ai-resource-control/pull/37
- Gemini Live API overview: https://ai.google.dev/gemini-api/docs/live-api
- Gemini Live model information: https://ai.google.dev/gemini-api/docs/models/gemini-live-1
- Live API SDK tutorial: https://ai.google.dev/gemini-api/docs/live-api/get-started-sdk
- Gemini rate limits: https://ai.google.dev/gemini-api/docs/rate-limits


## 12. DevCoveer and Kaggle live read-back — 2026-12-27

This is a new read-only reconciliation; it supersedes the earlier assumption that the local Kaggle CLI identity was unavailable.

### Kaggle actor and current kernel

- The official DevCoveer CLI is authenticated as `zigomaro`. The working invocation is `kaggle_cli(project="regional-knowledge-base", argv=[...])`; DevCoveer routes non-`events-bot*` projects to `zigomaro`. Passing `profile` to the current top-level wrapper was rejected as an unexpected field; this did **not** indicate missing Kaggle authentication.
- `kernels status zigomaro/hippel-gemini-live-audiobook-lab` returned exit code 0 and `KernelWorkerStatus.COMPLETE`.
- `kernels list --mine --search hippel` returned the kernel with CLI-reported `lastRunTime=2026-12-27 10:39:39.517000`.
- Downloaded current kernel outputs: only `hippel_live_preflight.json` (86 bytes, SHA-256 `3856652ee6fc71f01871eba76b19cd24fd6361dcae303876b250dd50f78040c7`) and `hippel-gemini-live-audiobook-lab.log` (4,581 bytes, SHA-256 `d41d13507504d731fb77e4cf217790640cc678adbf1fece98be65ba435da4b2b`).
- The preflight JSON says `blocked_missing_kaggle_secret`, `required_secret=GEMINI_API_KEY`. The log confirms task marker `650c2f71-7e64-49db-a22e-42d2f3ac99ce`, §2 «Семья», 422 words, 8 paragraphs, and the pinned source commit/blob above. No provider call occurred; no audio manifest, WAV or FLAC exists.
- Authenticated inventory search for `hippel` returned `No datasets found`; no temporary Hippel datasets are currently listed.

### Failed later secure-runner job

- DevCoveer job `job_cbc26de594aff547176cb372` started at `2026-12-27T11:31:35.196Z`, finished at `2026-12-27T11:31:58.379Z`, duration 21,877 ms, status `failed`, exit code 2.
- Its captured stdout was only `{"status":"failed","error_type":"RuntimeError"}`. The failure phase and root cause are therefore **UNKNOWN**; do not infer them from the later source inspection.
- Kaggle's reported last-run time did not advance to this job and there are no temporary datasets in the authenticated inventory. No successful secure kernel push is evidenced.

### Current source versus stale runtime copy

- GitHub branch `book/hippel` currently has runner blob `b12e5d3b284fa72603cc7309ead7b1a45a7b32a6`. It includes `import re` and captures the pushed kernel version.
- The DevCoveer runtime-temp copy at `.devcoveer/runtime-tmp/hippel-launcher/secure_kaggle_runner.py` has SHA-256 `1e4f8987abe7c7d663d0714cdb23bff4e3082594053aad618596bb2d2f901664` and is stale: it lacks `import re`. **Do not execute that stale copy**; re-stage from the current GitHub branch source.
- The current GitHub runner catches execution exceptions inside `main()`, records only a fixed safe error code/type, performs fail-safe cleanup (retaining datasets when push status is unknown/nonterminal), and then writes the normal redacted JSON receipt. The outer wrapper handles unexpected errors outside that run context. The historical failed job did not expose a phase/receipt, so it remains unknown which exact source bytes it executed.

### Production Live admission is the actual blocker

A read-only query from the trusted production container at `2026-12-27T12:38:32Z` confirmed:

- Authority URL and service credential bindings are present; the six Google key aliases are present in the container (only presence was checked; no values were read or emitted).
- Consumer `audiobooks` is absent.
- Model `gemini-live-1` is absent.
- No numeric quota policies exist for a `gemini-live-1` group. The returned model/policy rows are only the older `gemini-3.5-transcribe-live`, `gemini-3.8-live`, and `gemini-3.8-live-extended-thinking` under the legacy `gemini-live` group.
- `ai-resource-control` PR #37 is still OPEN and DRAFT, head `c8f47784149b2d7fd1e631ce13dbdf72cfd8444d`. Its body says the source-only migration has not been applied and deliberately creates no enabled numeric policy rows.

Do not bypass this with legacy `gemini-3.8-live` quotas or a raw provider key. The current notebook must fail closed until the authorized owner path deploys the `audiobooks` consumer, registers `gemini-live-1`, and enables current model-specific numeric quota policies.

### Reconciliation artifact and next action

- Full machine-readable evidence: [`2026-12-27-devcoveer-live-audit.json`](../runs/2026-12-27-devcoveer-live-audit.json).
- Next action: fix exception-path receipts in the current runner source; do not reuse the stale runtime copy; wait for authorized production admission deployment and model-specific quotas; then launch one secure Kaggle run, verify terminal status and deletion of both temporary datasets, and listen to the complete generated audio before accepting it.
