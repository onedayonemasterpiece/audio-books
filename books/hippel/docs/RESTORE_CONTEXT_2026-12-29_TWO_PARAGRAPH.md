# Restore context — two-paragraph Hippel pilot (2026-12-29)

**Read this file first when resuming the §2 production test.**  
Repository: oneday.../audio-books  
Branch: book/hippel  
Canonical workflow: PRODUCTION_WORKFLOW.md  
Editorial register: ../editorial/CONSISTENCY_LEDGER.md  
Run receipt: ../runs/2026-12-29-two-paragraph-native-live-qa.json

## Current tested output

Run ID: 08bafa89-0c04-49f5-846b-7c572983f8b1. Two adjacent paragraphs (1–2) from §2 «Семья», 121 words. Source commit dfd7a398b7518034274cb3a370b4afd9bf9a2c4f, blob ef7a70a9d4feec705f984fcb3ec89f888de2ed55. Full section stress source SHA-256 83de947f429f9c14cf5a8f26bf47cc7986e2394fc8c77ac97ed4e05f88df2e86; two-paragraph script SHA-256 f58d045c328bb9661522ea059325c15f7b7d5b811ddbc580b23f0cdaa8768db3.

Generated with one guarded session, one persistent Google Gemini Live connection (gemini-3.8-live), voice configured as Algenib, narrator instructions set once, two whole-paragraph turns, no reconnects. A 500-ms acoustic inter-paragraph gap was assembled from 320ms previous native tail silence + 20ms next native leading silence + 160ms inserted silence.

MP3: algenib-section-02-two-paragraphs.mp3; 1,245,164 bytes; SHA-256 bde4273d7b421ce05defc8fe47d766cc07de7f5914e35de027b5767a1b4c3133; 62.18 seconds. WAV and FLAC masters and the two native turn WAVs are preserved in the same runtime output directory (see receipt).

## Verified checks

- Both native audio turns were saved immediately on turn_complete. The provider trace records 94 audio packets/1,573,920 PCM bytes for turn 1 and 81 packets/1,403,040 PCM bytes for turn 2.
- The master PCM reassembled byte-for-byte from the original turn PCM plus the documented pause. No exact duplicate one-second PCM windows were found across the two turns.
- ffprobe found MP3 codec, mono, 24kHz, 62.18 seconds. Full FFmpeg decode with error-fatal mode succeeded; decoded duration was also 62.18 seconds.
- Independent Google Live transcription of the final MP3 used gemini-3.5-transcribe-live, not the generator's own transcript. It recovered 121/121 words with normalized sequence similarity 98.35%. The final ten expected words appeared contiguously and the last word «порядку» was present.
- Two ASR-only ambiguities: «придревнейших» was recognized as «предревнейших»; «Розентали» as «резентали». Neither is a confirmed spoken error. See the consistency ledger.
- Pace: turn 1 120.77 WPM; turn 2 112.90 WPM; first-to-second change -6.52%. First turn is 0.77 WPM over the review ceiling, so pace remains on hold.

## Not verified / do not claim

No reliable full human audition has been recorded. Echo/doubled speech, timbre continuity, naturalness of the paragraph join, and the actual pronunciation of the two ambiguous words remain UNVERIFIED. Do not mark the candidate accepted or call it the final master until a human listener signs off with timestamps.

The final MP3 is **not truncated** by the available machine checks: it fully decodes, its duration is internally consistent, the ASR final ten words are present, and the final word is recognized. This does not constitute a human acoustic review.

## Current scratch runtime

The run artifacts were generated in the DevCoveer project regional-knowledge-base (HEAD 2fe836d741b45c821fbc4ebca245c6e269e0855f), not inside the canonical audio-books checkout. Paths:
- .devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227/two-paragraphs-native-live-20261229/Algenib/
- .devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227/two-paragraph-native-live-export/

The private Kaggle dataset is now published and verified: https://www.kaggle.com/datasets/zigomaro/hippel-two-para-algenib-20261229. It was uploaded through the authenticated DevCoveer kaggle_cli route (project regional-knowledge-base, profile zigomaro). Dataset status returned ready; kaggle datasets files read-back listed 15 entries including the MP3, FLAC, WAV, both individual turn WAVs and all QA evidence. A prior ordinary Python run_tool attempt lacked credentials; it was superseded by the successful profile-routed CLI upload.

The current runner was patched after this successful run to:
- use a standard-library PCM silence detector (no numpy dependency);
- save every turn WAV on its turn_complete event;
- emit strict JSONL trace lines (this run's trace had escaped separators and required a documented parser normalization).

The independent-ASR adapter was also fixed to keep the MP3 path alongside its PCM payload. Its first run failed locally after receiving the transcript; the retry passed. These adapter and dependency lessons are in PRODUCTION_WORKFLOW.md.

## Next action

Have the owner/reviewer listen to the complete two-paragraph MP3 and record timestamps. If pace or pronunciation is not accepted, rerender from source with a generation-time instruction change while retaining one persistent Algenib session. Never time-stretch or apply Rubber Band to the existing take. Once the two-paragraph proof is approved, continue to the next contiguous paragraph pair with the same editorial ledger and post-control gates.
