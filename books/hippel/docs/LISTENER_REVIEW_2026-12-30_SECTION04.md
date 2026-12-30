# Listener review and §4 continuation — 2026-12-30

**Branch:** `book/hippel`  
**Status:** §4 editorial preparation complete; Take6e diagnostic audio exists; full final-MP3 ASR is complete but fails the strict similarity gate; pace is HOLD; human audition remains pending.

## Owner listening feedback on Take5

The owner reports that the overall Algenib voice and perceived tempo are comfortable and that the recording is generally good. Keep the tempo; do not slow the whole book. Improvements:
- Articulate both components of «вкривь-вкось» distinctly, particularly «вкось» and its final soft consonant.
- Vary pauses at genuine logical/syntactic boundaries; avoid uniform pause lengths and a flat catalogue-like delivery.
- Use occasional semantic accents as rhetorical landmarks, not constant emphasis.
- Add light, dry irony only where the source supports it. Do not caricature the narrator.

### «Жерновыми» vs «жернова́ми»

The source phrase is «мельничными, жерновыми и почечными камнями». The three adjectives modify the shared noun «камнями». Keep «жерновыми». «Жернова́ми» is the instrumental plural of the noun «жернова» and would change the syntax of the original phrase. Do not rewrite it as «мельничными жерновами».

## Corrected source boundary

Take5's last scoped sentence was:
«Как ветвь „с циркумфлексом“ превратилась в ветвь просто „с“, выясняется из одной…»

The continuation in the same pinned source revision is:
«…легенды, которую в семействе хранили по преданию — а значит, не в Ноевом ковчеге с его пятью особыми замками. Из любопытства я расскажу её так, как получил.»

The next paragraph, from the following source file, is the first portrait paragraph:
«Жил-был Адам Сем Хам Иафет, барон фон Розенталь, которого за силу — если уж держаться Священного Писания — можно было назвать Самсоном, а за красоту — Иосифом. Я сравнил бы его с царевичем Авессаломом, если бы отец царевича Авессалома происходил из древнего рода и если бы Его Величество в юности не пас скот. К тому же Его Королевское Высочество однажды зацепился за дуб. (Жаль — не принца, а его прекрасных волос!) Чёрно-каштановые волосы нашего Адама Сема Хама Иафета — такими и сам Авессалом едва ли мог похвалиться лучшими; его рыцарский лоб, складывавшийся и расправлявшийся веером — смотря по тому, какого он был нынче стиля; его баронский орлиный нос; грудь, твёрдая как скала; потсдамская стать — всё без исключения делало его человеком необыкновеннейшим для своего времени.»

This is an intentional boundary between parts 001 and 002, not a random codec truncation. However, the Take5 MP3 ending immediately after «из одной» sounded incomplete because the requested sample stopped before its source continuation. The previous final-ten-word ASR boundary check confirmed only the deliberately partial scope, not full source closure. Future QA must compare the delivered final sentence with the full intended canonical source extent, across file boundaries where needed.

## Editorial preparation of two next paragraphs

- Pinned source commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`
- Part 001 blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`
- Part 002 blob: `74f244d4fe4e1c4477935802cd8dcbaab4ca8104`
- 2 paragraphs, 152 whitespace-delimited words, frozen with no lexical changes; acute stress markers are pronunciation metadata only.
- 3 complete logical turns: 54 / 44 / 54 words. Turn 1 completes the open §3 sentence and continues into the first sentence of §4; turns 2 and 3 finish the portrait paragraph. Full final sentence ends «…для своего времени.».
- Preserve «Сем» as printed in the translation. Read «Адам / Сем / Хам / Иафет» distinctly. Added stress cues: Авессало́м, Самсо́н, Ио́сиф, Иафе́т.
- The irony cues are restrained: the Noah's Ark aside, the Biblical qualification, and «Жаль — не принца, а его прекрасных волос!». The final semicolon-separated catalogue should breathe and build gently toward «всё без исключения».

## Attempted audio generation — no audio produced

The Take6 runner was prepared to use Algenib, Gemini Live, one guarded `audiobooks` admission and one persistent Live session with three sequential inputs; each next input is sent only after the previous server `turn_complete`.

Attempts:
1. First run failed before provider invocation because the notebook voice cell had not been executed (`KeyError: run_guarded`).
2. Second run was cancelled after detecting that the first text input had not been queued.
3. Third run queued the first turn correctly and passed guarded preflight (encrypted authority, ledger, consumer, model registration and call permission), but admission returned `RESOURCE_CONSUMER_BUSY` before provider audio.

No Take6 WAV/FLAC/MP3 exists as a valid generated output. The failed-attempt directories must not be merged or treated as audio. Retry only after the real guarded `audiobooks` consumer is demonstrably free. Do not bypass the resource guard, switch consumers, or call the provider by an unguarded route.

After a successful retry, perform independent ASR on the final appended MP3 and check the full source endpoint «…делало его человеком необыкновеннейшим для своего времени.»; then human-listen for timbre continuity, pauses, stress, the ironic aside and the final phrase. No post-generation time/pitch/dynamics processing is authorized.


## Frozen input checksums

- Stress-marked read script SHA-256: `cc30d4d7e2945dfb02d8dd7245dfdbdc8607ea1cfab586960d7f1fb111721372`.
- Raw lexical text SHA-256: `0e61275fd1f4ff4f8051a950a4756aaf2b08267767f78e6da077163ccb61d823`.
- Prepared-input JSON SHA-256: `77f15a0e15d78ccc88a34e60509c0a9925089bb1d0c0b6639cdbcda77c88ed10`.


## Superseding audio-generation result — Take6d, 2026-12-30

The earlier paragraph «no Take6 audio has been generated» described the state before the fourth attempt and is now superseded. Take6d successfully generated all three sequential portions in one guarded persistent Live session. The combined §§1–4 MP3 is available in the private Kaggle dataset linked in the production lessons. Technical decode passed and the final source sentence is complete. Per-turn pace: 93.10 / 144.90 / 107.64 WPM; the 44-word middle turn is HOLD. Independent final-MP3 ASR remains not verified, and human listening has not been performed. The file is for diagnostic listening only, not an accepted master.


## Preferred audio candidate — Take6e, 2026-12-30

The preferred candidate for listening is now Take6e (two turns: 54 / 98 words), not Take6d. The overall tempo is much more even, but turn 2 is still 121.31 WPM, slightly outside the 120-WPM outer gate. The source text is unchanged and the complete final source sentence is present. The private Kaggle package and per-turn pace/ASR evidence are linked in `PRODUCTION_LESSONS_2026-12-30.md`.

Independent MP3 ASR is partial: the first segment from the full decoded final MP3 yielded 0.9515 sequence similarity (51 expected, 52 actual) with lexical differences «Жыл-был» / «Афет». The second segment was extracted but its guarded ASR lease expired before transcription. The final word is therefore not independently ASR-verified. Human audition is still pending; this is a diagnostic candidate, not an accepted master.

## Superseding final-MP3 QA update — Take6e (2026-12-30)

The earlier paragraph above saying ASR covered only the first segment is superseded. The complete delivered Take6e MP3 has now been independently transcribed from its decoded MP3 samples in **20/20 segments across four guarded `audiobooks` sessions**.

- Asset SHA-256: `68900f1b94f29ef27c78e637d7300726798afa2e4fe292b610360666fe7322a0`; 15,079,244 bytes; mono 24 kHz; full fatal-error decode passed.
- Independent model: `gemini-3.5-transcribe-live`, `ru-RU`, `VERBATIM`. No provider error events. The server did not emit `turn_complete`; segment transcripts were settled after eight seconds of quiet and are labelled that way in the receipts.
- Alignment: 1,479 expected / 1,476 recognized tokens; similarity **0.968528**, below the required **0.97**. 48 expected tokens fall within 36 replacement groups; there are no pure insertions/deletions.
- The final ten words are contiguous and exact; final word «времени» is exact. «Жерновыми» is recognized correctly. Review-worthy items include Latin `Seniori Familiae`, the chain «Иафет»→«и Афет», «шеффенов»→«шефинов», «галуны»→«галоны», «ящичных»→«ящечных», and participle-form substitutions.
- Signal diagnostics pass (peak −0.213 dBFS, RMS −16.867 dBFS, zero clipped samples, zero repeated exact 1-second windows).
- Whole-master pace across 20 turns remains **10 HOLD / 3 REVIEW / 7 preferred**; Take6e turn 2 remains 121.31 WPM and HOLD.
- Human audition has **not** been performed. Pause naturalness, Algenib continuity, echo/doubling and expressive delivery remain unverified.

**Disposition: AUTOMATED_QA_FAIL; pace HOLD; not an approved master.** The 0.968528 result must not be rounded to PASS. The final ten-word boundary pass does not cancel lexical substitutions or pace failures.

Private QA package (ready; complete transcripts/alignment/signal/pace evidence and file hashes):
https://www.kaggle.com/datasets/zigomaro/hippel-take6e-final-mp3-asr-qa-20261230

The separate private audio dataset remains:
https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230
