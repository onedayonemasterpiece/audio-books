from __future__ import annotations
import ast, asyncio, base64, hashlib, json, os, re, shutil, statistics, subprocess, sys, types, uuid, wave, datetime, time, unicodedata
from pathlib import Path
from difflib import SequenceMatcher

ROOT = Path(".devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227").resolve()
PACKAGES = ROOT / "host-site-packages-v37"
LIVE_PACKAGES = ROOT / "host-site-packages-live-rc17"
NOTEBOOK = ROOT / "staged-kernel" / "hippel_live_voice_lab.ipynb"
SOURCE = ROOT / "sections-01-03-stress-marked.txt"
HOST_INPUT = ROOT / "host-input"
OUT = ROOT / "sections-01-03-three-sections-take5-20261230" / "Algenib"
EXPECTED_SOURCE_SHA = "23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f"
EXPECTED_RAW_SOURCE_SHA = "434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02"
CHUNK_MAP = ROOT / "sections-01-03-chunk-map.json"
EDITORIAL_PREP = ROOT / "sections-01-03-editorial-preparation.json"
MODEL = "gemini-3.8-live"
VOICE = "Algenib"
TARGET_GAP_MS = 500
TARGET_SECTION_GAP_MS = 900
TASK_RUN_ID = str(uuid.uuid4())

def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

if not SOURCE.is_file() or sha_bytes(SOURCE.read_bytes()) != EXPECTED_SOURCE_SHA:
    raise RuntimeError("pinned_stress_marked_source_missing_or_changed")
source_text = SOURCE.read_text(encoding="utf-8")
if not CHUNK_MAP.is_file() or not EDITORIAL_PREP.is_file():
    raise RuntimeError("editorial_chunk_map_or_review_missing")
chunk_doc = json.loads(CHUNK_MAP.read_text(encoding="utf-8"))
editorial_prep = json.loads(EDITORIAL_PREP.read_text(encoding="utf-8"))
if chunk_doc["raw_source_slice_sha256"] != EXPECTED_RAW_SOURCE_SHA:
    raise RuntimeError("raw_pinned_sections_source_sha_mismatch")
if chunk_doc["read_script_sha256"] != EXPECTED_SOURCE_SHA or sha_bytes(SOURCE.read_bytes()) != EXPECTED_SOURCE_SHA:
    raise RuntimeError("stress_script_sha_mismatch")
if chunk_doc["total_words"] != 1350 or len(chunk_doc["sections"]) != 3:
    raise RuntimeError("expected_three_sections_1350_words")
all_paragraphs = [p.strip() for p in re.split(r"\n\s*\n", source_text.strip()) if p.strip()]
if len(all_paragraphs) != 24:
    raise RuntimeError(f"expected_24_source_paragraphs:{len(all_paragraphs)}")
paragraphs = list(all_paragraphs)
SAMPLE_SCRIPT_SHA = sha_bytes(source_text.encode("utf-8"))
STRESS_CORRECTIONS = [
    {"term": "евангели́ческо-лютера́нскому", "from": "ева́нгели́ческо-лютера́нскому", "to": "евангели́ческо-лютера́нскому",
     "reason": "Нормативное ударение: евангели́ческий; lexical text unchanged."}
]
chunks = [row["text"] for row in chunk_doc["chunks"]]
chunk_rows = [{k: row[k] for k in ("index", "section", "section_title", "paragraph_numbers", "words", "source_sha256", "text", "estimated_seconds_at_110_wpm")}
              for row in chunk_doc["chunks"]]
if len(chunk_rows) != 18 or sum(row["words"] for row in chunk_rows) != len(source_text.split()):
    raise RuntimeError("logical_chunk_map_incomplete_or_word_mismatch")
if any(row["words"] > 110 or row["estimated_seconds_at_110_wpm"] > 60 for row in chunk_rows):
    raise RuntimeError("chunk_exceeds_safe_wpm_duration")
if any(hashlib.sha256(row["text"].encode("utf-8")).hexdigest() != row["source_sha256"] for row in chunk_rows):
    raise RuntimeError("chunk_source_hash_mismatch")
if editorial_prep.get("lexical_text_unchanged") is not True:
    raise RuntimeError("editorial_lexical_fidelity_not_passed")

# Immutable, run-scoped provenance. Never rely on the mutable shared chunk map
# when auditing this take later.
if OUT.exists():
    raise RuntimeError("take5_output_directory_already_exists")
OUT.mkdir(parents=True, exist_ok=False)
RUN_INPUT_SNAPSHOT = {
    "schema_version": 1,
    "task_run_id": TASK_RUN_ID,
    "source_repository": "onedayonemasterpiece/idea-hub",
    "source_commit": "dfd7a398b7518034274cb3a370b4afd9bf9a2c4f",
    "source_path": "work/hippel-kreuz-und-querzue-ru/parts/001.md",
    "source_blob": "ef7a70a9d4feec705f984fcb3ec89f888de2ed55",
    "raw_source_slice_sha256": EXPECTED_RAW_SOURCE_SHA,
    "read_script_sha256": sha_bytes(source_text.encode("utf-8")),
    "read_script": source_text,
    "chunk_map_sha256": sha_bytes(CHUNK_MAP.read_bytes()),
    "chunk_map": chunk_doc,
    "ordered_turns": [
        {
            "turn": row["index"],
            "section": row["section"],
            "section_title": row["section_title"],
            "paragraph_numbers": row["paragraph_numbers"],
            "words": row["words"],
            "text_sha256": row["source_sha256"],
            "text": row["text"],
        }
        for row in chunk_rows
    ],
}
snapshot_bytes = (json.dumps(RUN_INPUT_SNAPSHOT, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
RUN_INPUT_SNAPSHOT_PATH = OUT / "run-input-snapshot.json"
RUN_INPUT_SNAPSHOT_PATH.write_bytes(snapshot_bytes)
RUN_INPUT_SNAPSHOT_SHA256 = sha_bytes(snapshot_bytes)
(OUT / "run-input-snapshot.sha256").write_text(RUN_INPUT_SNAPSHOT_SHA256 + "\n", encoding="ascii")
(OUT / "source-stress-marked-frozen.txt").write_text(source_text, encoding="utf-8")
(OUT / "chunk-map-frozen.json").write_bytes(CHUNK_MAP.read_bytes())
try:
    RUNNER_PATH = Path(__file__).resolve()
    RUNNER_SHA256 = sha_bytes(RUNNER_PATH.read_bytes())
except Exception:
    RUNNER_PATH = None
    RUNNER_SHA256 = None
for frozen_path in (RUN_INPUT_SNAPSHOT_PATH, OUT / "run-input-snapshot.sha256",
                    OUT / "source-stress-marked-frozen.txt", OUT / "chunk-map-frozen.json"):
    frozen_path.chmod(0o444)

HOST_INPUT_CIPHER = HOST_INPUT / "cipher" / "secrets.enc"
HOST_INPUT_KEY = HOST_INPUT / "key" / "fernet.key"
for p in (HOST_INPUT_CIPHER, HOST_INPUT_KEY):
    if not p.is_file():
        raise RuntimeError("encrypted_authority_bundle_missing")
    p.chmod(0o600)

sys.path.insert(0, str(PACKAGES))
sys.path.insert(0, str(LIVE_PACKAGES))

# Kaggle notebook cells are the reviewed canonical source of setup, admission,
# and the Algenib reader brief; this runner only changes the input transport.
ipython = types.ModuleType("IPython")
display_module = types.ModuleType("IPython.display")
display_module.display = lambda *a, **k: None
display_module.Markdown = lambda value: value
display_module.Audio = lambda *a, **k: None
ipython.display = display_module
sys.modules["IPython"] = ipython
sys.modules["IPython.display"] = display_module

nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
cells = {c.get("id"): c for c in nb.get("cells", [])}
required = ["hippel-config", "hippel-section", "hippel-voice", "hippel-generate"]
if any(x not in cells for x in required):
    raise RuntimeError("notebook_cells_missing")

ns = {
    "__name__": "__main__", "HOST_ROOT": ROOT, "HOST_OUTPUT": OUT,
    "display": display_module.display, "Markdown": display_module.Markdown, "Audio": display_module.Audio,
    "Path": Path, "json": json, "hashlib": hashlib, "asyncio": asyncio, "wave": wave,
    "base64": base64, "os": os, "re": re, "sys": sys, "shutil": shutil,
    "subprocess": subprocess, "datetime": datetime, "time": time,
}
def cell_source(name):
    value = cells[name].get("source", "")
    return "".join(value) if isinstance(value, list) else value

# Reuse the exact pinned notebook configuration and its fail-closed authority preflight.
cfg = cell_source("hippel-config")
if cfg.count('VOICE_NAME = "Aoede"') != 1:
    raise RuntimeError("voice_configuration_anchor_mismatch")
cfg = cfg.replace('VOICE_NAME = "Aoede"', 'VOICE_NAME = "Algenib"', 1)
if cfg.count('Path("/kaggle/input")') != 2 or cfg.count('OUTPUT_DIR = Path("/kaggle/working")') != 1:
    raise RuntimeError("notebook_path_anchor_mismatch")
cfg = cfg.replace('Path("/kaggle/input")', 'Path(str(HOST_ROOT / "host-input"))')
cfg = cfg.replace('OUTPUT_DIR = Path("/kaggle/working")', 'OUTPUT_DIR = HOST_OUTPUT')
exec(compile(cfg, "<hippel-config-persistent-host>", "exec"), ns, ns)
ns["TASK_RUN_ID"] = TASK_RUN_ID

section_code = cell_source("hippel-section")
exec(compile(section_code, "<hippel-section-host>", "exec"), ns, ns)
ns["section_text"] = source_text
ns["source_word_count"] = len(source_text.split())
ns["paragraphs"] = paragraphs

# Define the canonical narrator brief from the notebook without running its one-shot generator.
gen_prefix = cell_source("hippel-generate").split("\ndef pcm_bytes", 1)[0] + "\n"
exec(compile(gen_prefix, "<hippel-narrator-brief>", "exec"), ns, ns)

voice_code = compile(cell_source("hippel-voice"), "<hippel-voice-host>", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
asyncio.run(eval(voice_code, ns, ns))
if not ns.get("LIVE_ADMISSION_READY", False):
    raise RuntimeError("live_admission_not_ready")

from importlib.metadata import version as package_version
from live_interaction import __version__ as shared_live_version
from live_interaction.provider import run as shared_provider_run
import websockets
if shared_live_version != "0.4.0-rc.17" or websockets.__version__ != "16.1.1":
    raise RuntimeError("pinned_shared_live_transport_mismatch")
if package_version("ai-resource-control") != "0.1.14":
    raise RuntimeError("pinned_resource_control_sdk_mismatch")

fixed_instruction = ns["SYSTEM_INSTRUCTION"].strip() + """
СТАБИЛЬНОСТЬ ДЛЯ ДЛИННОЙ КНИГИ:
- Это одна непрерывная сессия озвучивания одной книги. Все последующие сообщения пользователя — только следующие фрагменты той же аудиокниги, а не новый разговор.
- Сохраняй неизменными голос Algenib, тембр, регистр, резонанс, текстуру, возрастное впечатление, акцент, микрофонную перспективу и общую манеру чтения от первого до последнего фрагмента.
- Не переключай голосовую маску между ходами, не имитируй другого персонажа и не меняй манеру из-за нового абзаца.
- Целевой темп — ровный умеренный литературный темп около 105–112 слов в минуту. Сохраняй одинаковый темп от первого до последнего хода, не ускоряйся в конце отдельных фрагментов или всего текста и не пытайся «догнать» оставшийся материал.
- В каждом пользовательском ходе читай дословно только текст между маркерами НАЧАЛО и КОНЕЦ. Не повторяй предыдущий фрагмент, не добавляй переходов и не произноси маркеры.
- Сохраняй естественную интонацию и тонкую иронию, но не жертвуй стабильностью тембра и разборчивостью ради выразительности.\n- А.Б.В. и Э.Ю.Я. произноси названиями русских букв по отдельности (а-бэ-вэ; э-ю-я), не по-английски.\n- Число 5741 в исторической нумерации произнеси как количественное: «пять тысяч семьсот сорок один».\n- Seniori Familiae сохрани на латыни, не переводи и не англизируй; не выдумывай дополнительных слов.\n- Не исправляй и не нормализуй фамилии Розенталь / Розенхааль и производные; придерживайся написания и падежной формы текущего фрагмента.
""".strip()
ns["SYSTEM_INSTRUCTION"] = fixed_instruction

class QueueReader:
    def __init__(self):
        self.queue = asyncio.Queue()
        self.ready = asyncio.Event()
    async def readline(self):
        line = await self.queue.get()
        try:
            payload = json.loads(line.decode("utf-8"))
        except Exception:            return line
        if isinstance(payload, dict) and payload.get("type") == "text":
            # The shared provider drops inputs before its WebSocket is ready,
            # and fences queued_at timestamps after a reconnect. Gate sending
            # until ready/resumed, then stamp at actual dispatch time.
            await self.ready.wait()
            payload["queued_at"] = round(time.time() * 1000) + 2
            line = (json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")
        return line
    def push(self, payload):
        if isinstance(payload, dict):
            line = (json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")
        else:
            line = payload
        self.queue.put_nowait(line)

def normal_words(text):
    text = unicodedata.normalize("NFD", str(text or "").lower().replace("ё", "е"))
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    return re.findall(r"[0-9a-zа-я]+", text)

def pcm_silence_ms(pcm: bytes, *, at_end: bool, sample_rate=24000, frame_ms=10, threshold_dbfs=-48.0):
    # Standard-library PCM16 RMS scan. No numpy/scipy dependency in the host runner.
    import array, math, sys
    if not pcm:
        return 0
    samples = array.array("h")
    samples.frombytes(pcm[:len(pcm) - (len(pcm) % 2)])
    if sys.byteorder != "little":
        samples.byteswap()
    frame_samples = max(1, int(sample_rate * frame_ms / 1000))
    n = len(samples) // frame_samples
    if n == 0:
        return 0
    threshold = 10 ** (threshold_dbfs / 20)
    first_active = None
    last_active = None
    for frame_index in range(n):
        start = frame_index * frame_samples
        block = samples[start:start + frame_samples]
        mean_square = sum(value * value for value in block) / frame_samples
        rms = math.sqrt(mean_square) / 32768.0
        if rms >= threshold:
            if first_active is None:
                first_active = frame_index
            last_active = frame_index
    if first_active is None:
        return len(samples) / sample_rate * 1000
    silent_frames = (n - 1 - last_active) if at_end else first_active
    return max(0, silent_frames * frame_ms)

def write_wav(path, pcm, sample_rate=24000):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        w.writeframes(pcm)

async def generate_persistent_audio():
    OUT.mkdir(parents=True, exist_ok=True)
    trace_path = OUT / f"provider-events-{TASK_RUN_ID}.jsonl"
    trace_started = time.monotonic()
    def record_event(kind, **fields):
        row = {"elapsed_ms": round((time.monotonic() - trace_started) * 1000), "event": kind, **fields}
        with trace_path.open("a", encoding="utf-8") as trace_file:
            trace_file.write(json.dumps(row, ensure_ascii=False) + "\n")
            trace_file.flush()
    record_event("run_started", task_run_id=TASK_RUN_ID, voice=VOICE, model=MODEL,
                 run_input_snapshot_sha256=RUN_INPUT_SNAPSHOT_SHA256,
                 source_text_sha256=EXPECTED_SOURCE_SHA,
                 chunk_map_sha256=sha_bytes(CHUNK_MAP.read_bytes()),
                 runner_sha256=RUNNER_SHA256)
    reader = QueueReader()
    start = {
        "type": "start",
        "model": MODEL,
        "context": {
            "book": "Theodor Gottlieb von Hippel, Kreuz- und Querzüge des Ritters A bis Z",
            "section": "§§ 1–3. Имя / Семья / Родословное древо",
            "language": "Russian",
            "task": "continuous literary audiobook narration"
        },
        "configuration": {
            "voice": VOICE,
            "system_instruction": fixed_instruction,
            "output_audio_transcription": {},
            "context_window_compression": {"sliding_window": {}},
            "session_resumption": {"transparent": True}
        }
    }
    reader.push(start)
    # First user turn is queued before run_guarded consumes START.
    def prompt_for(row):
        if row["section"] == 2 and row["paragraph_numbers"] == [3]:
            tempo_note = (
                "Этот абзац прочитай чуть медленнее обычного — 95–100 слов в минуту. "
                "Не ускоряй длинную фразу и сохраняй полные окончания слов."
            )
        elif row["section"] == 2 and row["paragraph_numbers"] == [4]:
            tempo_note = (
                "Этот абзац прочитай спокойно и разборчиво — 95–100 слов в минуту. "
                "Не ускоряйся после длинных предложений, сохрани синтаксические паузы."
            )
        elif row["section"] == 2 and row["paragraph_numbers"] == [5]:
            tempo_note = (
                "Этот короткий абзац прочитай в том же ровном темпе, не ускоряя концовку — 95–100 слов в минуту."
            )
        elif row["section"] == 2 and row["paragraph_numbers"] == [8]:
            tempo_note = (
                "Этот фрагмент прочитай размеренно — 95–100 слов в минуту. "
                "Не проглатывай длинное вводное предложение: раздели его интонационно по запятым и тире, "
                "сохрани ясные окончания и не ускоряй короткую заключительную фразу."
            )
        elif row["section"] == 3 and row["paragraph_numbers"] == [4, 5]:
            tempo_note = (
                "Этот фрагмент прочитай спокойно и равномерно — 95–100 слов в минуту. "
                "Не сжимай короткие предложения и не ускоряйся после длинной фразы; "
                "сохраняй слышимые синтаксические паузы и полные окончания слов."
            )
        else:
            tempo_note = "Сохрани спокойный ровный темп 105–112 слов в минуту, не ускоряясь к концу."
        return (
            f"Прочитай дословно следующий фрагмент той же аудиокниги: §{row['section']} «{row['section_title']}», абзац(ы) {', '.join(map(str,row['paragraph_numbers']))}. "
            "Сохрани голос Algenib. " + tempo_note + " "
            "На пустой строке между абзацами сделай естественную паузу примерно полсекунды; на границе нового параграфа — чуть более заметную паузу. "
            "Начни с первого слова этого фрагмента; ничего из предыдущего хода не повторяй. Не произноси служебные маркеры.\n"
            "—— НАЧАЛО ТЕКСТА ——\n" + row["text"] + "\n—— КОНЕЦ ТЕКСТА ——"
        )

    submitted_inputs = []
    saved_inputs = []
    def submit_turn(index):
        row = chunk_rows[index]
        prompt = prompt_for(row)
        prompt_sha = sha_bytes(prompt.encode("utf-8"))
        submitted = {
            "turn": index + 1,
            "input_sequence": index + 1,
            "section": row["section"],
            "paragraph_numbers": row["paragraph_numbers"],
            "source_words": row["words"],
            "source_text_sha256": row["source_sha256"],
            "provider_payload_sha256": prompt_sha,
            "run_input_snapshot_sha256": RUN_INPUT_SNAPSHOT_SHA256,
        }
        submitted_inputs.append(submitted)
        record_event("turn_input_submitted", **submitted)
        reader.push({"type": "text", "text": prompt})

    submit_turn(0)

    active = {"index": 0}
    chunk_state = [{
        "index": row["index"], "section": row["section"], "section_title": row["section_title"],
        "paragraph_numbers": row["paragraph_numbers"],
        "words": row["words"], "source_sha256": row["source_sha256"],
        "text": row["text"], "pcm": bytearray(), "transcript": "", "completed": False,
        "audio_event_count": 0, "audio_event_pcm_bytes": 0, "audio_event_sizes": []
    } for row in chunk_rows]
    safe_events = []
    error_events = []
    ready_seen = False
    resumption_checkpoints = 0
    reconnects = []
    turn_completed_at = []

    def observe(event):
        nonlocal ready_seen, resumption_checkpoints
        kind = str(event.get("type") or "unknown")
        record_event(kind, turn=active["index"] + 1)
        if kind == "ready":
            ready_seen = True
            reader.ready.set()
            safe_events.append({"event": "ready", "model": event.get("model"), "voice": event.get("voice")})
        elif kind == "resumption_checkpoint":
            resumption_checkpoints += 1
            safe_events.append({"event": "resumption_checkpoint_observed", "count": resumption_checkpoints})
        elif kind in ("resumed", "reconnecting", "go_away"):
            if kind == "resumed":
                reader.ready.set()
            else:
                reader.ready.clear()
            row = {"event": kind}
            for key in ("attempt", "planned", "time_left", "resumption_mode", "connection_generation"):
                if key in event:
                    row[key] = event[key]
            reconnects.append(row)
            safe_events.append(row)
        elif kind == "audio":
            raw = event.get("data")
            if isinstance(raw, str):
                raw = base64.b64decode(raw, validate=True)
            if not isinstance(raw, (bytes, bytearray)):
                raise RuntimeError("provider_audio_payload_invalid")
            current_turn = chunk_state[active["index"]]
            current_turn["pcm"].extend(raw)
            current_turn["audio_event_count"] += 1
            current_turn["audio_event_pcm_bytes"] += len(raw)
            current_turn["audio_event_sizes"].append(len(raw))
            record_event("audio_payload", turn=active["index"] + 1, pcm_bytes=len(raw),                         turn_pcm_total_bytes=len(current_turn["pcm"]))
        elif kind == "output_transcript":
            chunk_state[active["index"]]["transcript"] += str(event.get("text") or "")
        elif kind == "input_dropped" and event.get("input_type") == "text":
            # Never silently skip or blindly replay a turn whose provider-send
            # outcome is uncertain. Fail this pilot with the exact source turn.
            safe = {"event": "text_input_dropped", "turn": active["index"] + 1,
                    "reason": str(event.get("reason") or "unknown")[:80]}
            error_events.append({"event": "provider_error", "code": "LIVE_TEXT_INPUT_DROPPED",
                                 "turn": active["index"] + 1, "reason": safe["reason"]})
            safe_events.append(safe)
            reader.push({"type": "stop"})
        elif kind == "turn_complete":
            i = active["index"]
            chunk_state[i]["completed"] = True
            turn_completed_at.append(time.time())
            # Persist every native turn immediately at its server completion boundary.
            turn_path = OUT / f"turn-{i+1:02d}.wav"
            write_wav(turn_path, bytes(chunk_state[i]["pcm"]))
            source_row = chunk_rows[i]
            saved_receipt = {
                "turn": i + 1,
                "section": source_row["section"],
                "paragraph_numbers": source_row["paragraph_numbers"],
                "source_words": source_row["words"],
                "source_text_sha256": source_row["source_sha256"],
                "run_input_snapshot_sha256": RUN_INPUT_SNAPSHOT_SHA256,
                "pcm_bytes": len(chunk_state[i]["pcm"]),
                "duration_seconds": round(len(chunk_state[i]["pcm"]) / 2 / 24000, 6),
                "wav_bytes": turn_path.stat().st_size,
                "wav_sha256": sha_bytes(turn_path.read_bytes()),
            }
            saved_inputs.append(saved_receipt)
            record_event("turn_saved", **saved_receipt)
            safe_events.append({"event": "turn_complete", "index": i + 1})
            next_index = i + 1
            active["index"] = next_index
            if next_index < len(chunk_state):
                submit_turn(next_index)
            else:
                reader.push({"type": "stop"})
        elif kind == "error":
            safe = {"event": "provider_error", "code": str(event.get("code") or "unknown")[:120]}
            error_events.append(safe)
            safe_events.append(safe)
            reader.push({"type": "stop"})
        elif kind in ("interrupted", "generation_complete"):
            safe_events.append({"event": kind, "turn_index": active["index"] + (1 if kind == "turn_complete" else 0)})

    original_run_guarded = ns["run_guarded"]
    async def run_session():
        return await original_run_guarded(
            consumer="audiobooks",
            environment=os.environ,
            reader=reader,
            on_event=observe,
            provider_run=shared_provider_run,
            binding="hippel:" + TASK_RUN_ID,
        )
    await asyncio.wait_for(run_session(), timeout=1200)

    if error_events:
        raise RuntimeError("persistent_live_provider_error:" + error_events[-1]["code"])
    if sum(1 for x in chunk_state if x["completed"]) != len(chunk_state):
        raise RuntimeError("persistent_live_turn_count_incomplete")
    if not ready_seen:
        raise RuntimeError("persistent_live_setup_not_ready")
    if len(submitted_inputs) != len(chunk_rows) or len(saved_inputs) != len(chunk_rows):
        raise RuntimeError("run_scoped_input_audio_receipt_count_mismatch")
    for submitted, saved in zip(submitted_inputs, saved_inputs):
        for key in ("turn", "section", "paragraph_numbers", "source_words",
                    "source_text_sha256", "run_input_snapshot_sha256"):
            if submitted[key] != saved[key]:
                raise RuntimeError(f"run_scoped_input_audio_receipt_mismatch:{key}:{submitted['turn']}")

    chunk_reports = []
    pcm_parts = []
    gap_reports = []
    for i, chunk in enumerate(chunk_state):
        pcm = bytes(chunk["pcm"])
        if not pcm:
            raise RuntimeError(f"persistent_live_audio_missing_chunk_{i+1}")
        chunk_path = OUT / f"turn-{i+1:02d}.wav"
        write_wav(chunk_path, pcm)
        duration = len(pcm) / 2 / 24000
        spoken = normal_words(chunk["transcript"])
        expected = normal_words(chunk["text"])
        similarity = SequenceMatcher(a=expected, b=spoken).ratio() if spoken else None
        wpm = chunk["words"] / (duration / 60) if duration else None
        chunk_reports.append({
            "turn": i + 1,
            "section": chunk["section"],
            "section_title": chunk["section_title"],
            "paragraph_numbers": chunk["paragraph_numbers"],
            "source_paragraph_group_words": chunk["words"],
            "duration_seconds": round(duration, 3),
            "words_per_minute": round(wpm, 2) if wpm else None,
            "source_sha256": chunk["source_sha256"],
            "transcript_words": len(spoken),
            "transcript_similarity_diagnostic_only": round(similarity, 4) if similarity is not None else None,
            "transcript": chunk["transcript"],
            "audio_event_count": chunk["audio_event_count"],
            "audio_event_pcm_bytes": chunk["audio_event_pcm_bytes"],
            "audio_event_sizes": chunk["audio_event_sizes"],
            "pcm_bytes": len(pcm),
            "wav": {"file": chunk_path.name, "bytes": chunk_path.stat().st_size, "sha256": sha_bytes(chunk_path.read_bytes())}
        })
        if i:
            prev_pcm = bytes(chunk_state[i-1]["pcm"])
            tail_ms = pcm_silence_ms(prev_pcm, at_end=True)
            head_ms = pcm_silence_ms(pcm, at_end=False)
            section_boundary = chunk_state[i-1]["section"] != chunk["section"]
            target_gap_ms = TARGET_SECTION_GAP_MS if section_boundary else TARGET_GAP_MS
            insert_ms = max(0, target_gap_ms - tail_ms - head_ms)
            if insert_ms:
                pcm_parts.append(b"\x00" * int(24000 * insert_ms / 1000) * 2)
            gap_reports.append({
                "after_turn": i,
                "previous_native_tail_silence_ms": round(tail_ms, 1),
                "next_native_leading_silence_ms": round(head_ms, 1),
                "inserted_silence_ms": round(insert_ms, 1),
                "target_acoustic_gap_ms": target_gap_ms
            })
        pcm_parts.append(pcm)

    stitched = b"".join(pcm_parts)
    wav_path = OUT / "algenib-sections-01-03-three-sections.wav"
    write_wav(wav_path, stitched)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg_missing")
    flac_path = OUT / "algenib-sections-01-03-three-sections.flac"
    mp3_path = OUT / "algenib-sections-01-03-three-sections.mp3"
    for args in (
        [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav_path), "-c:a", "flac", "-compression_level", "8", str(flac_path)],
        [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav_path), "-codec:a", "libmp3lame", "-b:a", "192k", str(mp3_path)],
    ):
        result = subprocess.run(args, capture_output=True, text=True, timeout=300)
        if result.returncode:
            raise RuntimeError("persistent_audio_conversion_failed:" + result.stderr[-500:])

    whole_transcript = "\n\n".join(x["transcript"] for x in chunk_state)
    source_words = normal_words(source_text)
    spoken_words = normal_words(whole_transcript)
    whole_similarity = SequenceMatcher(a=source_words, b=spoken_words).ratio() if spoken_words else None
    rates = [x["words_per_minute"] for x in chunk_reports]
    duration_total = len(stitched) / 2 / 24000
    manifest = {
        "created_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "status": "generated",
        "task_run_id": TASK_RUN_ID,
        "source_repository": "onedayonemasterpiece/idea-hub",
        "source_commit": "dfd7a398b7518034274cb3a370b4afd9bf9a2c4f",
        "source_blob": "ef7a70a9d4feec705f984fcb3ec89f888de2ed55",
        "source_text_sha256": EXPECTED_SOURCE_SHA,
        "raw_source_slice_sha256": EXPECTED_RAW_SOURCE_SHA,
        "sample_script_sha256": SAMPLE_SCRIPT_SHA,
        "run_input_snapshot": {
            "file": RUN_INPUT_SNAPSHOT_PATH.name,
            "bytes": len(snapshot_bytes),
            "sha256": RUN_INPUT_SNAPSHOT_SHA256,
            "runner_sha256": RUNNER_SHA256,
            "source_text_sha256": EXPECTED_SOURCE_SHA,
            "chunk_map_sha256": sha_bytes(CHUNK_MAP.read_bytes()),
            "turn_input_submitted_count": len(submitted_inputs),
            "turn_saved_count": len(saved_inputs),
        },
        "sample_sections": [{"section": x["section"], "title": x["title"], "words": x["words"], "paragraph_count": x["paragraph_count"]} for x in chunk_doc["sections"]],
        "source_total_paragraphs": len(all_paragraphs),
        "stress_corrections": STRESS_CORRECTIONS,
        "editorial_preparation": str(EDITORIAL_PREP.name),
        "chunk_map_sha256": sha_bytes(CHUNK_MAP.read_bytes()),
        "section": "§§ 1–3. Имя / Семья / Родословное древо",
        "source_words_whitespace_split": len(source_text.split()),
        "paragraphs": len(paragraphs),
        "turns": len(chunks),
        "turn_boundaries": "between whole paragraphs only",
        "voice": VOICE,
        "model": MODEL,
        "connection_architecture": "one run_guarded lease; one live_interaction.provider.run task; one persistent WebSocket; sequential clientContent text turns; Stop only after last server turn_complete",
        "system_instruction_set_once": True,
        "voice_config_set_once": True,
        "resource_control": {
            "consumer": "audiobooks",
            "provider_key_source": "Vault-backed lease-wrapped key",
            "shared_live_version": shared_live_version,
            "shared_live_source_sha": "404b013a66546a1020f3a547fd978c89571be53e",
            "websockets_version": websockets.__version__,
            "resource_control_sdk_version": package_version("ai-resource-control"),
            "ready_seen": ready_seen,
            "resumption_checkpoints_observed": resumption_checkpoints,
            "reconnect_events": reconnects
        },
        "pacing": {
            "target_words_per_minute": "105-112; hard review outside 90-120",
            "per_turn_wpm": rates,
            "median_wpm": round(statistics.median(rates), 2),
            "first_turn_wpm": rates[0],
            "last_turn_wpm": rates[-1],
            "last_vs_first_change_percent": round((rates[-1] / rates[0] - 1) * 100, 2) if rates[0] else None        },
        "transcription_diagnostic_only": {
            "per_turn": [{k: row[k] for k in ("turn", "transcript_words", "transcript_similarity_diagnostic_only", "audio_event_count", "audio_event_pcm_bytes")} for row in chunk_reports],
            "whole_text_similarity": round(whole_similarity, 4) if whole_similarity is not None else None,
            "note": "The provider's same-session output transcription is diagnostic. Independent ASR and human listening are still required."
        },
        "stitching": {
            "method": "18 sequential native audio turns in one persistent Live session; every turn ends at a whole-paragraph boundary; ordered PCM concatenation with measured native silence and only the deficit to 500 ms intra-section / 900 ms inter-section",
            "target_inter_paragraph_gap_ms": TARGET_GAP_MS,
            "target_inter_section_gap_ms": TARGET_SECTION_GAP_MS,
            "gaps": gap_reports,
            "time_stretch": False,
            "normalization": False,
            "duration_seconds": round(duration_total, 3)
        },
        "turn_results": chunk_reports,
        "turn_input_receipts": submitted_inputs,
        "turn_saved_receipts": saved_inputs,
        "events": safe_events,
        "outputs": {}
    }
    for p in (wav_path, flac_path, mp3_path):
        data = p.read_bytes()
        manifest["outputs"][p.name] = {"bytes": len(data), "sha256": sha_bytes(data)}
    trace_bytes = trace_path.read_bytes()
    manifest["provider_event_trace"] = {
        "file": trace_path.name,
        "bytes": len(trace_bytes),
        "sha256": sha_bytes(trace_bytes),
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / "transcript-diagnostic-only.txt").write_text(whole_transcript, encoding="utf-8")
    (OUT / "source-stress-marked.txt").write_text(source_text, encoding="utf-8")
    (OUT / "README.md").write_text(
        "# Hippel §2 — Algenib persistent Live session\n\n"
        "Three consecutive numbered sections (§§1–3, 1,350 words) are read in 18 whole-paragraph logical turns through one guarded session and one persistent Live transport. "
        "The voice and narrator system instruction are set once and remain unchanged. Text turns end "
        "only at paragraph boundaries; the next turn is sent only after the previous server turn_complete. "
        "Audio parts are retained in order; a 500 ms paragraph pause is enforced without time-stretching "
        "or loudness normalization.\n\n"
        "This pilot contains §1 «Имя», §2 «Семья» and §3 «Родословное древо» (1,350 words). Read the exact reviewed script; numbered headings are retained as metadata and not spoken. "
        "audit and human listening review remain mandatory before acceptance.\n",
        encoding="utf-8"
    )
    return manifest

manifest = asyncio.run(generate_persistent_audio())
print(json.dumps({
    "status": manifest["status"],
    "task_run_id": TASK_RUN_ID,
    "source_sha256": EXPECTED_SOURCE_SHA,
    "turns": [{"turn": x["turn"], "words": x["source_paragraph_group_words"], "duration_s": x["duration_seconds"], "wpm": x["words_per_minute"], "transcript_similarity": x["transcript_similarity_diagnostic_only"]} for x in manifest["turn_results"]],
    "pacing": manifest["pacing"],
    "transcript_whole_similarity": manifest["transcription_diagnostic_only"]["whole_text_similarity"],
    "connection": manifest["resource_control"],
    "stitching": manifest["stitching"],
    "outputs": manifest["outputs"]
}, ensure_ascii=False))