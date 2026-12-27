# Restore context — Hippel audiobook lab

**Last updated:** 2026-12-27 (secure Kaggle delivery revision)  
**Repository:** `onedayonemasterpiece/audio-books`  
**Working branch:** `book/hippel`

## Goal

Test whether a Gemini Live text-in/audio-out pipeline can produce compelling, linguistically natural Russian audiobook narration for the existing Hippel translation. Keep this branch book-specific; reusable multi-book infrastructure belongs on the repository's shared branch.

## Canonical translation

- Repository: `onedayonemasterpiece/idea-hub`
- Book directory: `work/hippel-kreuz-und-querzuege-ru/`
- Source file: `parts/001.md`
- Pinned source commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`
- Git blob SHA: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`
- Selected section: § 2, «Семья»
- Selected excerpt length: 422 whitespace-delimited words.
- Only this short pilot excerpt is embedded verbatim in the notebook because Kaggle cannot anonymously fetch the private source repository. Do not copy the rest of the translation or the scanned PDFs into this repository.

The translation project reports §§1–184 translated and D1 literary review complete. Print-scan review D2 is still in progress, through §134 at the referenced snapshot. The text is suitable for a pilot, but not a claim of final publication readiness.

## Current implementation state

- [x] Created the general audio-books repository baseline.
- [x] Created branch `book/hippel`.
- [x] Added the Hippel experiment plan, quality criteria, restore context, Kaggle notebook, and Kaggle kernel metadata.
- [x] Kaggle kernel `zigomaro/hippel-gemini-live-audiobook-lab` version 1 was pushed through the official Kaggle CLI.
- [x] Kernel v1 was verified as `KernelWorkerStatus.ERROR`; logs were read back.
- [x] Identified the two concrete causes: raw GitHub fetch returned HTTP 404 for the private `idea-hub` repository; Kaggle Secret lookup reported `Gemini credential available: False`.
- [x] Notebook v2 removes the private network fetch and embeds only the pinned 422-word pilot excerpt with provenance.
- [x] Kaggle kernel version 2 was pushed and completed successfully as a preflight run.
- [x] v2 preflight receipt read back: `blocked_missing_kaggle_secret`; no audio was generated.
- [x] Replaced the manual Kaggle Secret path with the `events-bot` split Fernet dataset handoff.
- [x] Notebook now decrypts only the central authority bundle in memory and removes local provider-key variables before importing the private SDK.
- [x] Notebook uses the private `ai-resource-control` SDK via `run_guarded(consumer="audiobooks")`; its preflight requires authority ledger match, Vault-wrapped key delivery, registered consumer/model, and numeric model-specific policy rows.
- [x] The secure runner creates two private datasets, attaches them to a temporary kernel metadata copy, and deletes/verifies them only after a confirmed terminal status. An unknown/nonterminal result deliberately retains the inputs.
- [x] Notebook and runner static validation: six Python code cells compiled; no Python syntax errors; all 11 security wiring checks passed.
- [x] Private SDK wheel build/import check passed: `ai-resource-control 0.1.14`, wheel SHA-256 `da0658c71e3107f679ab984406571afecdb4d15f6e2f3cf6bdef086f6d5b1ea5`.
- [x] Draft [ai-resource-control PR #37](https://github.com/onedayonemasterpiece/ai-resource-control/pull/37) adds a separate `audiobooks` consumer and `gemini-live-1` model group, deliberately without enabling any model-specific quota policy. The migration is not merged or applied.
- [ ] First secure Kaggle v3 handoff/preflight run: not yet executed.
- [ ] Authorized production enrollment of the consumer/model and numeric model-specific Live quota policies: pending.
- [ ] Audio generation: not yet verified.
- [ ] Human listening / transcript audit: pending.
- [ ] Conventional TTS comparison: pending.

## Kaggle launch evidence

- Kaggle profile: `zigomaro`.
- Kernel slug: `hippel-gemini-live-audiobook-lab`.
- Kernel URL: https://www.kaggle.com/code/zigomaro/hippel-gemini-live-audiobook-lab
- v1 launch: `kaggle kernels push --path artifacts/tmp-audio-books-hippel-kaggle-20261227 --timeout 3600`
- v1 response: `Kernel version 1 successfully pushed`.
- v1 status read-back: `KernelWorkerStatus.ERROR`.
- v1 log evidence: `Gemini credential available: False`; then `HTTPError: 404 Client Error` at the raw GitHub URL for the private source file. The failure occurred before the Live API call.
- Kernel v2 response: `Kernel version 2 successfully pushed`; status read-back: `KernelWorkerStatus.COMPLETE`.
- v2 task marker: `650c2f71-7e64-49db-a22e-42d2f3ac99ce`.
- v2 log confirms the embedded passage as 422 words / 8 paragraphs and still reports `Gemini credential available: False`.
- v2 output receipt: `hippel_live_preflight.json`, size 86 bytes, SHA-256 `3856652ee6fc71f01871eba76b19cd24fd6361dcae303876b250dd50f78040c7`; content status is `blocked_missing_kaggle_secret`. No audio or manifest exists for this run.
- See [the durable run receipt](../runs/2026-12-27-kaggle-v2-preflight.json).

The Kaggle connector's notebook-info/session calls were denied (`kernels.get` permission / unauthenticated). The installed official Kaggle CLI under the DevCoveer profile `zigomaro` did work for list, push, status, and logs.

## Credentials and environment

- The Google provider keys remain canonical in Supabase Vault; no `GOOGLE_API_KEY*` provider key is copied to Kaggle.
- The trusted production container `runcoveer-production/deployment-events-1` has the dedicated `GOOGLE_AI_LIMITER_SUPABASE_URL` and `GOOGLE_AI_LIMITER_SUPABASE_SERVICE_KEY` bindings. The same container also has all six `GOOGLE_API_KEY*` aliases, but the secure Hippel launcher does not read or transfer those provider key values.
- The launcher reads the central authority URL, service credential, and current ledger ID remotely. It encrypts this small payload with Fernet in memory and returns only ciphertext plus an independent Fernet key over the SSH channel.
- Kaggle receives two private, run-specific datasets: cipher dataset with `secrets.enc` and the checksum-pinned private SDK wheel; key dataset with only `fernet.key`. The two datasets are attached only in a temporary copy of `kernel-metadata.json`, never committed to Git.
- The notebook decrypts the payload in memory. It does not read a Kaggle Secret, does not have a local Google provider key, and calls the provider only with the lease-bound key returned by `ai-resource-control` wrapped-key delivery.
- The local Kaggle CLI identity is `zigomaro`; the Runcoveer container itself has no Kaggle API credential. Therefore DevCoveer performs Kaggle dataset create/push/status/output/delete using the local `zigomaro` profile, while production supplies only encrypted secret material.
- The launcher deletes both datasets and verifies their disappearance from the authenticated Kaggle inventory after a confirmed terminal kernel status. When push/status is unknown or the kernel is still running, it deliberately retains the datasets.
- Never put raw provider keys, authority service credentials, plaintext bundles, Fernet keys, or ciphertext into source code, ordinary logs, Git, notebook outputs, or the long-lived metadata template.

## Current Live API design

- Model: `gemini-live-1` (Stable / GA at the time of this note).
- API: BidiGenerateContent over WebSocket through the Python `google-genai` SDK, API version `v1beta`.
- Input: text turn containing the passage.
- Output: audio only, with optional output transcription for auditing.
- Audio: raw 24 kHz, 16-bit PCM, wrapped as WAV; create FLAC via ffmpeg when available.
- Voice: `Aoede` is the current first candidate; verify or change it against the current prebuilt voice catalogue.
- Session instructions: read the supplied Russian text verbatim, as an engaging but controlled literary narrator. No greetings, summaries, comments, added words, or paraphrase.

Gemini Live is not unlimited. Free use has quotas/rate limits; paid use is token-billed, including audio output. Output transcription is useful for audit but can add text-output usage. Recheck official pricing and rate limits before long runs.

## Next actions for the next window

1. Read this file, `EXPERIMENT_PLAN.md`, `QUALITY_CRITERIA.md`, the notebook, and `tools/secure_kaggle_runner.py`.
2. Run the secure launcher from trusted DevCoveer using the local `zigomaro` Kaggle CLI. Do not manually attach datasets or use Kaggle Secrets.
3. Verify both private dataset refs, the task marker, the Kaggle kernel version/status, the downloaded `hippel_live_preflight.json`, and both dataset deletion read-backs.
4. The current production authority was read-only checked: `audiobooks` is not yet a registered consumer; `gemini-live-1` is not yet a registered model; there are no enabled `gemini-live-1` numeric policies. The notebook must block before Google until these are deployed.
5. Review and merge PR #37 only through the usual repository review. It adds the consumer/model but deliberately does not enable policy. Apply the migration through the authorized database-owner deployment path; do not execute SQL from the notebook or by side effect of the launcher.
6. Obtain current owner-approved Live quota evidence for `gemini-live-1` and enable model-specific numeric policy rows per eligible project. Do not copy the existing Gemini 3.8 Live policy values.
7. Rerun the same secure launcher. Only after the preflight confirms all required authority rows and policies can the guarded provider call execute.
8. Retrieve the WAV/FLAC, transcript, manifest and checksums from Kaggle output. Listen to the whole file and complete the scoring rubric with timestamps and concrete examples.
9. Compare a neutral take and a more vivid storyteller take with all other variables held constant; only then choose a current conventional TTS comparator.
10. Update this document with exact task IDs, kernel versions, output checksums and verified dataset cleanup receipts. Never mark audio COMPLETE without a WAV/FLAC receipt and human listening review.

## Source and model references

- Translation README: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/README.md
- Translation source file: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/parts/001.md
- Gemini Live API overview: https://ai.google.dev/gemini-api/docs/live-api
- Gemini Live 1 model and pricing: https://ai.google.dev/gemini-api/docs/models/gemini-live-1
- Live API SDK tutorial: https://ai.google.dev/gemini-api/docs/live-api/get-started-sdk
- Gemini rate limits: https://ai.google.dev/gemini-api/docs/rate-limits
