# Restore context — Hippel audiobook lab

**Last updated:** 2026-12-27  
**Repository:** onedayonemasterpiece/audio-books  
**Working branch:** book/hippel

## Goal

Test whether a Gemini Live text-in/audio-out pipeline can produce compelling, linguistically natural Russian audiobook narration for the existing Hippel translation. Keep this branch book-specific; reusable multi-book infrastructure belongs on the repository's shared branch.

## Canonical translation

- Repository: onedayonemasterpiece/idea-hub
- Book directory: work/hippel-kreuz-und-querzuege-ru/
- Source file: parts/001.md
- Pinned source commit: dfd7a398b7518034274cb3a370b4afd9bf9a2c4f
- Git blob SHA: ef7a70a9d4feec705f984fcb3ec89f888de2ed55
- Selected section: § 2, «Семья»
- Selected section length: 422 words.
- Do not copy the translation or scanned PDFs into this repository. Fetch the pinned raw source from GitHub or work with an explicitly approved local copy.

The translation project reports §§1–184 translated and D1 literary review complete. Print-scan review D2 is still in progress, through §134 at the referenced snapshot. The text is suitable for a pilot, but not a claim of final publication readiness.

## Current implementation state

- [x] Created the general audio-books repository baseline.
- [x] Created branch book/hippel.
- [x] Added the Hippel experiment plan, quality criteria, restore context, and Kaggle notebook.
- [ ] Kaggle provider run: not yet verified.
- [ ] Gemini credential in Kaggle Secrets: unknown; do not assume a DevCoveer .env value is available in Kaggle.
- [ ] Audio generation: not yet verified.
- [ ] Human listening / transcript audit: pending.
- [ ] Conventional TTS comparison: pending.

## Credentials and environment

- Never place API keys in notebook source, Git, notebook outputs, logs, or task arguments.
- The notebook reads GEMINI_API_KEY from Kaggle Secrets (or a Kaggle environment variable with the same name).
- A local DevCoveer or runcoveer .env is not automatically visible inside Kaggle. Copy the key through a managed secret-setting route; do not paste it into a code cell.
- Previous safe host-probe attempts found no registered configuration-presence source for the idea-hub project, and the protected .env path was correctly denied to ordinary file inspection. This does not prove that the key is absent elsewhere; its value has not been read or exposed.

## Current Live API design

- Model: gemini-live-1 (Stable / GA at the time of this note).
- API: BidiGenerateContent over WebSocket through the Python google-genai SDK pinned to API version v1beta.
- Input: text turn containing the passage.
- Output: audio only, with optional output transcription for auditing.
- Audio: raw 24 kHz, 16-bit PCM; wrap as WAV for listening.
- Voice: chosen from the currently available prebuilt voice catalogue; the notebook includes a default candidate and a place to change it.
- Session instructions: read the supplied Russian text verbatim, as an engaging but controlled literary narrator. No greetings, summaries, comments, added words, or paraphrase.

Gemini Live is not unlimited. Free use has quotas/rate limits; paid use is token-billed, including audio output. Output transcription is useful for audit but can add text-output usage. Recheck official pricing and rate limits before long runs.

## Next actions for the next window

1. Read this file, EXPERIMENT_PLAN.md, QUALITY_CRITERIA.md, and the notebook before changing the workflow.
2. Confirm the Kaggle notebook run exists and read its claim-bound status/output receipt.
3. If the run reports missing GEMINI_API_KEY, configure Kaggle Secret securely; never transport the value in Git or chat.
4. Run the pinned §2 passage through Gemini Live 1 and save raw WAV, transcript, and manifest.
5. Listen to the whole file. Fill the scoring rubric with timestamps and concrete examples.
6. Compare a neutral take and a more vivid storyteller take with all other variables held constant.
7. Only then choose a current conventional TTS comparator and test the same approved script.
8. Update this document with exact run IDs, status, timestamps, output paths, checksums, and unresolved issues. Never write COMPLETE without read-back evidence.

## Source and model references

- Translation README: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/README.md
- Translation source file: https://github.com/onedayonemasterpiece/idea-hub/blob/dfd7a398b7518034274cb3a370b4afd9bf9a2c4f/work/hippel-kreuz-und-querzue-ru/parts/001.md
- Gemini Live API overview: https://ai.google.dev/gemini-api/docs/live-api
- Gemini Live 1 model and pricing: https://ai.google.dev/gemini-api/docs/models/gemini-live-1
- Live API SDK tutorial: https://ai.google.dev/gemini-api/docs/live-api/get-started-sdk
- Gemini rate limits: https://ai.google.dev/gemini-api/docs/rate-limits
