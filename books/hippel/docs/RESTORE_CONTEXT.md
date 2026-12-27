# Restore context — Hippel audiobook lab

**Last updated:** 2026-12-27  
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
- [x] Preflight output read-back confirms `blocked_missing_kaggle_secret`; no audio was generated.
- [ ] Gemini credential in Kaggle Secrets: still absent at version 2; owner action required.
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

- Never place API keys in notebook source, Git, notebook outputs, logs, task arguments, or Kaggle metadata.
- The notebook reads `GEMINI_API_KEY` from Kaggle Secrets (or a Kaggle environment variable with the same name).
- A local DevCoveer or runcoveer `.env` is not automatically visible inside Kaggle.
- The notebook's safe secret check returned false in kernel v1. This only proves the secret was not available to that Kaggle run; it does not prove that the local `.env` lacks the key.
- Safe host configuration-presence probes did not expose a registered Gemini key binding for the inspected projects. The protected `.env` files were not read or exposed.
- Add a Kaggle Secret named `GEMINI_API_KEY` through Kaggle's secure secret UI before expecting audio generation. Do not paste the key into ChatGPT or notebook source.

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

1. Read this file, `EXPERIMENT_PLAN.md`, `QUALITY_CRITERIA.md`, and the notebook before changing the workflow.
2. Add the Kaggle Secret `GEMINI_API_KEY` via Kaggle's secure settings; do not copy it into chat or Git.
3. Push notebook v3 using the metadata file in `books/hippel/notebooks` and the Kaggle CLI:
   `kaggle kernels push -p books/hippel/notebooks`.
4. Read the Kaggle status and logs. Confirm the secret check prints true and the Live API produces audio.
5. Retrieve the WAV/FLAC, transcript, manifest and checksums from Kaggle output.
6. Listen to the whole file. Fill the scoring rubric with timestamps and concrete examples.
7. Compare a neutral take and a more vivid storyteller take with all other variables held constant.
8. Only then choose a current conventional TTS comparator and test the same approved script.
9. Update this document with exact run IDs, kernel versions, timestamps, output paths, checksums, and unresolved issues. Never write COMPLETE without read-back evidence.

## Source and model references

- Translation README: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/README.md
- Translation source file: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/parts/001.md
- Gemini Live API overview: https://ai.google.dev/gemini-api/docs/live-api
- Gemini Live 1 model and pricing: https://ai.google.dev/gemini-api/docs/models/gemini-live-1
- Live API SDK tutorial: https://ai.google.dev/gemini-api/docs/live-api/get-started-sdk
- Gemini rate limits: https://ai.google.dev/gemini-api/docs/rate-limits
