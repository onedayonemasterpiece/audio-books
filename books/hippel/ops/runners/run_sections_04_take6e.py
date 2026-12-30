from __future__ import annotations
import ast, asyncio, base64, hashlib, json, os, re, shutil, statistics, subprocess, sys, types, uuid, wave, datetime, time, unicodedata
from pathlib import Path
from difflib import SequenceMatcher

ROOT = Path(".devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227").resolve()
PREPARED = ROOT / "take6-prepared-input-v2.json"
PACKAGES = ROOT / "host-site-packages-v37"
LIVE_PACKAGES = ROOT / "host-site-packages-live-rc17"
NOTEBOOK = ROOT / "staged-kernel" / "hippel_live_voice_lab.ipynb"
HOST_INPUT = ROOT / "host-input"
PREVIOUS_DIR = ROOT / "sections-01-03-three-sections-take5-20261230" / "Algenib"
PREVIOUS_WAV = PREVIOUS_DIR / "algenib-sections-01-03-three-sections.wav"
PREVIOUS_SNAPSHOT = PREVIOUS_DIR / "run-input-snapshot.json"
EXPECTED_PREVIOUS_WAV_SHA256 = "575bbda42e7cda86dd7dfcef47fb419dca07c6917a86f79fbae6e7c545cb800b"
OUT = ROOT / "sections-04-two-paragraphs-take6e-20261230" / "Algenib"
MODEL = "gemini-3.8-live"
VOICE = "Algenib"
TASK_RUN_ID = str(uuid.uuid4())
SAMPLE_RATE = 24000
TARGET_INTERTURN_GAPS_MS = {1: 700}
TARGET_SECTION_GAP_MS = 900

def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def strip_stress(text: str) -> str:
    value = unicodedata.normalize("NFD", text).replace("\u0301", "")
    return unicodedata.normalize("NFC", value)

def collapse_ws(text: str) -> str:
    return " ".join(text.split())

def normal_words(text):
    text = unicodedata.normalize("NFD", str(text or "").lower().replace("ё", "е"))
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    return re.findall(r"[0-9a-zа-я]+", text)

def pcm_silence_ms(pcm: bytes, *, at_end: bool, sample_rate=SAMPLE_RATE, frame_ms=10, threshold_dbfs=-48.0):
    import array, math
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

def write_wav(path: Path, pcm: bytes, sample_rate=SAMPLE_RATE):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        w.writeframes(pcm)

if not PREPARED.is_file():
    raise RuntimeError("take6_prepared_input_missing")
prepared_bytes = PREPARED.read_bytes()
prepared = json.loads(prepared_bytes)
if prepared.get("schema_version") != 2 or prepared.get("section") != 4:
    raise RuntimeError("take6_prepared_input_schema_mismatch")
raw_paragraphs = prepared["raw_paragraphs"]
read_paragraphs = prepared["read_paragraphs"]
chunks = prepared["chunks"]
if len(raw_paragraphs) != 2 or len(read_paragraphs) != 2 or len(chunks) != 2:
    raise RuntimeError("take6_requires_exactly_two_paragraphs_and_three_logical_turns")
raw_source_text = "\n\n".join(raw_paragraphs)
source_text = "\n\n".join(read_paragraphs)
if strip_stress(source_text) != raw_source_text:
    raise RuntimeError("take6_lexical_text_differs_from_pinned_source")
if len(source_text.split()) != 152:
    raise RuntimeError("take6_expected_152_words")
if [row["words"] for row in chunks] != [54, 98]:
    raise RuntimeError("take6_chunk_boundaries_changed")
if sum(row["words"] for row in chunks) != len(source_text.split()):
    raise RuntimeError("take6_chunk_word_total_mismatch")
joined_chunks = collapse_ws(" ".join(row["read_text"] for row in chunks))
if joined_chunks != collapse_ws(source_text):
    raise RuntimeError("take6_chunk_coverage_or_order_mismatch")
chunk_rows = []
for row in chunks:
    if len(row["read_text"].split()) != row["words"] or len(row["raw_text"].split()) != row["words"]:
        raise RuntimeError("take6_chunk_word_count_mismatch")
    if strip_stress(row["read_text"]) != row["raw_text"]:
        raise RuntimeError("take6_chunk_lexical_fidelity_mismatch")
    chunk_rows.append({
        "index": row["turn"],
        "section": 4,
        "section_title": "Легенда",
        "paragraph_numbers": row["paragraph_numbers"],
        "label": row["label"],
        "words": row["words"],
        "source_sha256": sha_bytes(row["raw_text"].encode("utf-8")),
        "read_text_sha256": sha_bytes(row["read_text"].encode("utf-8")),
        "text": row["read_text"],
        "gap_after_ms": row["gap_after_ms"],
    })

if OUT.exists():
    raise RuntimeError("take6_output_directory_already_exists")
if not PREVIOUS_WAV.is_file() or sha_bytes(PREVIOUS_WAV.read_bytes()) != EXPECTED_PREVIOUS_WAV_SHA256:
    raise RuntimeError("take5_previous_wav_missing_or_hash_mismatch")
if not PREVIOUS_SNAPSHOT.is_file():
    raise RuntimeError("take5_previous_snapshot_missing")
previous_snapshot = json.loads(PREVIOUS_SNAPSHOT.read_text(encoding="utf-8"))
previous_read_script = previous_snapshot["read_script"]
if not strip_stress(previous_read_script).rstrip().endswith("выясняется из одной…"):
    raise RuntimeError("take5_previous_script_does_not_end_on_expected_open_sentence")
if not strip_stress(raw_paragraphs[0]).startswith("…легенды, которую"):
    raise RuntimeError("take6_first_paragraph_is_not_the_verified_continuation")
full_expected_script = previous_read_script.rstrip() + "\n\n" + source_text
if not strip_stress(full_expected_script).rstrip().endswith("для своего времени."):
    raise RuntimeError("take6_completed_scope_does_not_end_with_a_full_sentence")

# Freeze immutable input provenance before any provider request.
RUN_INPUT_SNAPSHOT = {
    "schema_version": 1,
    "task_run_id": TASK_RUN_ID,
    "created_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "model": MODEL,
    "voice": VOICE,
    "source_files": prepared["sources"],
    "prepared_input_sha256": sha_bytes(prepared_bytes),
    "raw_source_text_sha256": sha_bytes(raw_source_text.encode("utf-8")),
    "read_script_sha256": sha_bytes(source_text.encode("utf-8")),
    "raw_paragraphs": raw_paragraphs,
    "read_paragraphs": read_paragraphs,
    "chunk_rows": chunk_rows,
    "previous_audio": {
        "path": str(PREVIOUS_WAV.relative_to(ROOT)),
        "sha256": EXPECTED_PREVIOUS_WAV_SHA256,
        "bytes": PREVIOUS_WAV.stat().st_size,
        "previous_script_sha256": previous_snapshot.get("read_script_sha256"),
        "previous_run_input_snapshot_sha256": previous_snapshot.get("task_run_id"),
        "previous_final_text_ends_with": "выясняется из одной…",
    },
    "full_expected_script_sha256": sha_bytes(full_expected_script.encode("utf-8")),
    "full_expected_script_tail": "Как ветвь «с циркумфлексом» превратилась в ветвь просто «с», выясняется из одной…легенды, которую в семействе хранили по преданию — а значит, не в Ноевом ковчеге с его пятью особыми замками. Из любопытства я расскажу её так, как получил.\n\n" + raw_paragraphs[1],
    "editorial_review": prepared["editorial_review"],
    "generation_policy": {
        "consumer": "audiobooks",
        "persistent_live_session": True,
        "sequential_turns_after_server_turn_complete": True,
        "voice_and_instructions_set_once": True,
        "post_generation_tempo_or_pitch_processing": False,
        "normalization_or_dynamics_processing": False,
    },
}
snapshot_bytes = (json.dumps(RUN_INPUT_SNAPSHOT, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
RUN_INPUT_SNAPSHOT_SHA256 = sha_bytes(snapshot_bytes)
OUT.mkdir(parents=True, exist_ok=False)
(OUT / "run-input-snapshot.json").write_bytes(snapshot_bytes)
(OUT / "run-input-snapshot.sha256").write_text(RUN_INPUT_SNAPSHOT_SHA256 + "\n", encoding="ascii")
(OUT / "prepared-input-frozen.json").write_bytes(prepared_bytes)
(OUT / "source-read-script-frozen.txt").write_text(source_text, encoding="utf-8")
(OUT / "source-raw-script-frozen.txt").write_text(raw_source_text, encoding="utf-8")
(OUT / "previous-audio-reference.json").write_text(json.dumps({
    "path": str(PREVIOUS_WAV.relative_to(ROOT)),
    "sha256": EXPECTED_PREVIOUS_WAV_SHA256,
    "bytes": PREVIOUS_WAV.stat().st_size,
    "task_run_id": previous_snapshot.get("task_run_id"),
    "source_text_sha256": previous_snapshot.get("source_text_sha256"),
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
try:
    RUNNER_SHA256 = sha_bytes(Path(__file__).read_bytes())
except Exception:
    RUNNER_SHA256 = None

HOST_INPUT_CIPHER = HOST_INPUT / "cipher" / "secrets.enc"
HOST_INPUT_KEY = HOST_INPUT / "key" / "fernet.key"
for p in (HOST_INPUT_CIPHER, HOST_INPUT_KEY):
    if not p.is_file():
        raise RuntimeError("encrypted_authority_bundle_missing")
    p.chmod(0o600)

sys.path.insert(0, str(PACKAGES))
sys.path.insert(0, str(LIVE_PACKAGES))

# Use the canonical notebook cells and the same guarded resource-control path as Take5.
ipython = types.ModuleType("IPython")
display_module = types.ModuleType("IPython.display")display_module.display = lambda *a, **k: None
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

cfg = cell_source("hippel-config")
if cfg.count('VOICE_NAME = "Aoede"') != 1:
    raise RuntimeError("voice_configuration_anchor_mismatch")
cfg = cfg.replace('VOICE_NAME = "Aoede"', 'VOICE_NAME = "Algenib"', 1)
if cfg.count('Path("/kaggle/input")') != 2 or cfg.count('OUTPUT_DIR = Path("/kaggle/working")') != 1:
    raise RuntimeError("notebook_path_anchor_mismatch")
cfg = cfg.replace('Path("/kaggle/input")', 'Path(str(HOST_ROOT / "host-input"))')
cfg = cfg.replace('OUTPUT_DIR = Path("/kaggle/working")', 'OUTPUT_DIR = HOST_OUTPUT')
exec(compile(cfg, "<hippel-config-take6>", "exec"), ns, ns)
ns["TASK_RUN_ID"] = TASK_RUN_ID
exec(compile(cell_source("hippel-section"), "<hippel-section-take6>", "exec"), ns, ns)
ns["section_text"] = source_text
ns["source_word_count"] = len(source_text.split())
ns["paragraphs"] = read_paragraphs
gen_prefix = cell_source("hippel-generate").split("\ndef pcm_bytes", 1)[0] + "\n"
exec(compile(gen_prefix, "<hippel-narrator-brief-take6>", "exec"), ns, ns)

voice_code = compile(cell_source("hippel-voice"), "<hippel-voice-take6>", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
asyncio.run(eval(voice_code, ns, ns))
if not ns.get("LIVE_ADMISSION_READY", False):
    raise RuntimeError("live_admission_not_ready")

fixed_instruction = ns["SYSTEM_INSTRUCTION"].strip() + """
ПРОДОЛЖЕНИЕ ТОЙ ЖЕ КНИГИ ПОСЛЕ ПРЕДЫДУЩЕГО ФАЙЛА:
- Предыдущий файл заканчивается открытой фразой «…выясняется из одной…». Следующий текст — её точное продолжение. Начни с «легенды»; не повторяй предыдущие слова, не произноси заголовок раздела и не добавляй ничего от себя.
- Голос Algenib, его тембр, регистр, резонанс, текстура и микрофонная перспектива должны оставаться стабильными. Это отдельная техническая Live-сессия для хвоста раздела; не меняй намеренно голос и не имитируй персонажей.
- Сохраняй умеренный литературный темп около 105–112 слов в минуту. Пользователь оценил темп предыдущего файла как комфортный; не замедляй всё чтение чрезмерно и не ускоряйся в длинном конце.
- Делай слышимые, но естественные паузы на смысловых границах: подчинённые части, тире, скобки и перечисление должны иметь разный ритм. Не делай одинаковую паузу после каждой запятой и не превращай каждое предложение в отдельный останов.
- Выделяй голосом только несколько смысловых опор в каждом фрагменте; меняй интонационный рисунок и лёгкие динамические акценты, чтобы длинный текст не звучал монотонно. Не повышай громкость механически и не превращай акценты в декламацию.
- Лёгкая ирония — сухая, сдержанная, с лёгкой улыбкой — только там, где она заложена автором: в отсылке к Ноеву ковчегу, в оговорке «если уж держаться Священного Писания» и в ремарке «Жаль — не принца, а его прекрасных волос!». Не переигрывай шутки.
- В финальном перечислении плавно меняй ритм между образами, делай короткие логические разделения на точках с запятой и собери фразу к «всё без исключения»; последнюю часть прочитай полно и спокойно, не обрывай её.
- Цепочку имён «Адам Сем Хам Иафет» произнеси отчётливо как четыре отдельных имени с небольшими смысловыми разграничениями; написание «Сем» сохраняй точно, не заменяй на «Сим».
- «Авессалом» произноси с ударением Авессало́м; «Самсон» — Самсо́н; «Иосиф» — Ио́сиф; «Иафет» — Иафе́т. Не изменяй имена и фамилию Розенталь.
- В предыдущем разделе выражение «вкривь-вкось» нужно произносить раздельно и отчётливо, особенно «вкось» с ясно слышимым мягким конечным [с']; не смазывай и не проглатывай второй компонент. В сочетании «мельничными, жерновыми и почечными камнями» сохраняй именно прилагательное «жерновыми», не заменяй его существительным «жернова́ми».
- В каждом пользовательском ходе читай дословно только текст между маркерами НАЧАЛО и КОНЕЦ. Не повторяй предыдущий фрагмент, не добавляй связок и не произноси маркеры.
""".strip()
ns["SYSTEM_INSTRUCTION"] = fixed_instruction

from importlib.metadata import version as package_version
from live_interaction import __version__ as shared_live_version
from live_interaction.provider import run as shared_provider_run
import websockets
if shared_live_version != "0.4.0-rc.17" or websockets.__version__ != "16.1.1":
    raise RuntimeError("pinned_shared_live_transport_mismatch")
if package_version("ai-resource-control") != "0.1.14":
    raise RuntimeError("pinned_resource_control_sdk_mismatch")

class QueueReader:
    def __init__(self):
        self.queue = asyncio.Queue()
        self.ready = asyncio.Event()
    async def readline(self):
        line = await self.queue.get()
        try:
            payload = json.loads(line.decode("utf-8"))
        except Exception:
            return line
        if isinstance(payload, dict) and payload.get("type") == "text":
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

async def generate_persistent_audio():
    trace_path = OUT / f"provider-events-{TASK_RUN_ID}.jsonl"
    trace_started = time.monotonic()
    def record_event(kind, **fields):
        row = {"elapsed_ms": round((time.monotonic() - trace_started) * 1000), "event": kind, **fields}
        with trace_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.flush()

    record_event("run_started", task_run_id=TASK_RUN_ID, model=MODEL, voice=VOICE,
                 run_input_snapshot_sha256=RUN_INPUT_SNAPSHOT_SHA256,
                 source_text_sha256=sha_bytes(source_text.encode("utf-8")),
                 prepared_input_sha256=sha_bytes(prepared_bytes),
                 runner_sha256=RUNNER_SHA256)
    reader = QueueReader()
    reader.push({
        "type":"start",
        "model":MODEL,
        "context":{
            "book":prepared["book"],
            "section":"§4. Легенда — два следующих абзаца",
            "language":"Russian",
            "task":"continuous literary audiobook narration, exact source text"
        },
        "configuration":{
            "voice":VOICE,
            "system_instruction":fixed_instruction,
            "output_audio_transcription":{},
            "context_window_compression":{"sliding_window":{}},
            "session_resumption":{"transparent":True}
        }
    })
    chunk_state = [{
        **row, "pcm":bytearray(), "transcript":"", "completed":False,
        "audio_event_count":0, "audio_event_pcm_bytes":0, "audio_event_sizes":[]
    } for row in chunk_rows]
    submitted_inputs=[]
    saved_inputs=[]
    active={"index":0}
    safe_events=[]
    error_events=[]
    reconnects=[]
    resumption_checkpoints=0
    ready_seen=False

    def prompt_for(row):
        if row["index"] == 1:
            style = (
                "Продолжай непосредственно оборванную фразу из предыдущего файла: начни словом «легенды», "
                "не повторяй «из одной» и не произноси заголовок. В отступлении «а значит, не в Ноевом ковчеге» "
                "допусти сухую, едва заметную иронию. После точки и границы абзаца сделай отчётливую естественную паузу. "
                "В первом предложении следующего абзаца представь имя героя спокойно и с достоинством, разделив имена."
            )
        else:
            style = (
                "Эта порция объединяет четыре предложения и длинный финальный каталог; не спеши и держи "
                "умеренный литературный темп. В условной конструкции про Авессалома обозначь смысловой поворот "
                "после «если бы»; ремарку «Жаль — не принца, а его прекрасных волос!» произнеси с лёгкой сухой "
                "иронией, но без театральности. Затем финальный каталог не читай монотонной колонной: "
                "разделяй группы образов по точкам с запятой короткими естественными паузами; слегка выдели "
                "«рыцарский лоб», «орлиный нос», «грудь, твёрдая как скала» и «потсдамская стать». "
                "Не делай каждое определение отдельным громким акцентом. Собери фразу к «всё без исключения» "
                "и закончи последними словами полно, спокойно, с отчётливой точкой. Не ускоряйся."
            )
        return (
            f"Прочитай дословно следующий фрагмент §4 «Легенда», ход {row['index']} из {len(chunk_rows)}. "
            "Сохрани голос Algenib и общий темп предыдущей части. " + style + " "
            "Текст внутри маркеров читай точно; не добавляй пояснений, не переставляй слова и не опускай окончания.\n"
            "—— НАЧАЛО ТЕКСТА ——\n" + row["text"] + "\n—— КОНЕЦ ТЕКСТА ——"
        )

    def submit_turn(index):
        row=chunk_state[index]
        prompt=prompt_for(row)
        receipt={
            "turn":index+1,
            "input_sequence":index+1,
            "section":4,
            "paragraph_numbers":row["paragraph_numbers"],
            "label":row["label"],
            "source_words":row["words"],
            "source_text_sha256":row["source_sha256"],
            "read_text_sha256":row["read_text_sha256"],
            "provider_payload_sha256":sha_bytes(prompt.encode("utf-8")),
            "run_input_snapshot_sha256":RUN_INPUT_SNAPSHOT_SHA256,
        }
        submitted_inputs.append(receipt)
        record_event("turn_input_submitted",**receipt)
        reader.push({"type":"text","text":prompt})

    def observe(event):
        nonlocal ready_seen,resumption_checkpoints
        kind=str(event.get("type") or "unknown")
        record_event(kind,turn=active["index"]+1)
        if kind=="ready":
            ready_seen=True
            reader.ready.set()
            safe_events.append({"event":"ready","model":event.get("model"),"voice":event.get("voice")})
        elif kind=="resumption_checkpoint":
            resumption_checkpoints+=1
            safe_events.append({"event":"resumption_checkpoint_observed","count":resumption_checkpoints})
        elif kind in ("resumed","reconnecting","go_away"):
            if kind=="resumed":
                reader.ready.set()
            else:
                reader.ready.clear()
            row={"event":kind}            for key in ("attempt","planned","time_left","resumption_mode","connection_generation"):
                if key in event: row[key]=event[key]
            reconnects.append(row)
            safe_events.append(row)
        elif kind=="audio":
            raw=event.get("data")
            if isinstance(raw,str): raw=base64.b64decode(raw,validate=True)
            if not isinstance(raw,(bytes,bytearray)):
                raise RuntimeError("provider_audio_payload_invalid")
            current=chunk_state[active["index"]]
            current["pcm"].extend(raw)
            current["audio_event_count"]+=1
            current["audio_event_pcm_bytes"]+=len(raw)
            current["audio_event_sizes"].append(len(raw))
            record_event("audio_payload",turn=active["index"]+1,pcm_bytes=len(raw),
                         turn_pcm_total_bytes=len(current["pcm"]))
        elif kind=="output_transcript":
            chunk_state[active["index"]]["transcript"]+=str(event.get("text") or "")
        elif kind=="input_dropped" and event.get("input_type")=="text":
            reason=str(event.get("reason") or "unknown")[:120]
            error_events.append({"code":"LIVE_TEXT_INPUT_DROPPED","turn":active["index"]+1,"reason":reason})
            safe_events.append({"event":"text_input_dropped","turn":active["index"]+1,"reason":reason})
            reader.push({"type":"stop"})
        elif kind=="turn_complete":
            i=active["index"]
            chunk_state[i]["completed"]=True
            turn_path=OUT/f"turn-{i+1:02d}.wav"
            write_wav(turn_path,bytes(chunk_state[i]["pcm"]))
            row=chunk_state[i]
            saved={
                "turn":i+1,
                "section":4,
                "paragraph_numbers":row["paragraph_numbers"],
                "source_words":row["words"],
                "source_text_sha256":row["source_sha256"],
                "read_text_sha256":row["read_text_sha256"],
                "run_input_snapshot_sha256":RUN_INPUT_SNAPSHOT_SHA256,
                "pcm_bytes":len(row["pcm"]),
                "duration_seconds":round(len(row["pcm"])/2/SAMPLE_RATE,6),
                "wav_bytes":turn_path.stat().st_size,
                "wav_sha256":sha_bytes(turn_path.read_bytes())
            }
            saved_inputs.append(saved)
            record_event("turn_saved",**saved)
            safe_events.append({"event":"turn_complete","index":i+1})
            active["index"]=i+1
            if active["index"]<len(chunk_state):
                submit_turn(active["index"])
            else:
                reader.push({"type":"stop"})
        elif kind=="error":
            safe={"code":str(event.get("code") or "unknown")[:120]}
            error_events.append(safe)
            safe_events.append({"event":"provider_error",**safe})
            reader.push({"type":"stop"})
        elif kind in ("interrupted","generation_complete"):
            safe_events.append({"event":kind,"turn_index":active["index"]+1})

    # Queue the first user text before run_guarded consumes the START event.
    submit_turn(0)
    original_run_guarded=ns["run_guarded"]
    async def run_session():
        return await original_run_guarded(
            consumer="audiobooks",
            environment=os.environ,
            reader=reader,
            on_event=observe,
            provider_run=shared_provider_run,
            binding="hippel:"+TASK_RUN_ID
        )
    await asyncio.wait_for(run_session(),timeout=900)

    if error_events:
        raise RuntimeError("take6_guarded_live_provider_error:"+json.dumps(error_events,ensure_ascii=False))
    if not ready_seen:
        raise RuntimeError("take6_live_session_never_ready")
    if len(saved_inputs)!=len(chunk_rows) or len(submitted_inputs)!=len(chunk_rows):
        raise RuntimeError("take6_turn_input_or_audio_receipt_count_mismatch")
    if sum(1 for x in chunk_state if x["completed"])!=len(chunk_rows):
        raise RuntimeError("take6_server_turn_completion_count_mismatch")
    for a,b in zip(submitted_inputs,saved_inputs):
        for key in ("turn","section","paragraph_numbers","source_words","source_text_sha256","read_text_sha256","run_input_snapshot_sha256"):
            if a[key]!=b[key]:
                raise RuntimeError(f"take6_input_audio_receipt_mismatch:{key}:{a['turn']}")

    # Rebuild the three ordered native PCM turns and add only measured silence deficits.
    turn_reports=[]
    continuation_parts=[]
    gap_reports=[]
    for i,row in enumerate(chunk_state):
        pcm=bytes(row["pcm"])
        if not pcm:
            raise RuntimeError(f"take6_missing_pcm_turn_{i+1}")
        wav_path=OUT/f"turn-{i+1:02d}.wav"
        write_wav(wav_path,pcm)
        duration=len(pcm)/2/SAMPLE_RATE
        wpm=row["words"]/(duration/60) if duration else None
        transcript_words=normal_words(row["transcript"])
        source_words=normal_words(row["text"])
        similarity=SequenceMatcher(a=source_words,b=transcript_words).ratio() if transcript_words else None
        turn_reports.append({
            "turn":i+1,"section":4,"paragraph_numbers":row["paragraph_numbers"],"label":row["label"],
            "words":row["words"],"duration_seconds":round(duration,3),
            "words_per_minute":round(wpm,2) if wpm else None,
            "source_text_sha256":row["source_sha256"],"read_text_sha256":row["read_text_sha256"],
            "transcript_words":len(transcript_words),
            "transcript_similarity_diagnostic_only":round(similarity,4) if similarity is not None else None,
            "transcript":row["transcript"],
            "audio_event_count":row["audio_event_count"],
            "audio_event_pcm_bytes":row["audio_event_pcm_bytes"],
            "pcm_bytes":len(pcm),
            "wav":{"file":wav_path.name,"bytes":wav_path.stat().st_size,"sha256":sha_bytes(wav_path.read_bytes())}
        })
        if i:
            prev_pcm=bytes(chunk_state[i-1]["pcm"])
            tail_ms=pcm_silence_ms(prev_pcm,at_end=True)
            head_ms=pcm_silence_ms(pcm,at_end=False)
            target_ms=TARGET_INTERTURN_GAPS_MS[i]
            insert_ms=max(0,target_ms-tail_ms-head_ms)
            if insert_ms:
                continuation_parts.append(b"\x00"*int(SAMPLE_RATE*insert_ms/1000)*2)
            gap_reports.append({
                "after_turn":i,
                "target_acoustic_gap_ms":target_ms,
                "previous_native_tail_silence_ms":round(tail_ms,1),
                "next_native_leading_silence_ms":round(head_ms,1),
                "inserted_silence_ms":round(insert_ms,1)
            })
        continuation_parts.append(pcm)
    continuation_pcm=b"".join(continuation_parts)
    continuation_wav=OUT/"algenib-section04-two-paragraph-continuation.wav"
    write_wav(continuation_wav,continuation_pcm)

    # Append to the verified Take5 WAV (not to the compressed MP3), preserving all earlier PCM.
    with wave.open(str(PREVIOUS_WAV),"rb") as pw:
        params=pw.getparams()
        if params.nchannels!=1 or params.sampwidth!=2 or params.framerate!=SAMPLE_RATE:
            raise RuntimeError("take5_previous_wav_format_mismatch")
        previous_pcm=pw.readframes(pw.getnframes())
    if sha_bytes(PREVIOUS_WAV.read_bytes())!=EXPECTED_PREVIOUS_WAV_SHA256:
        raise RuntimeError("take5_previous_wav_changed_during_run")
    previous_tail_ms=pcm_silence_ms(previous_pcm,at_end=True)
    continuation_head_ms=pcm_silence_ms(bytes(chunk_state[0]["pcm"]),at_end=False)
    master_insert_ms=max(0,TARGET_SECTION_GAP_MS-previous_tail_ms-continuation_head_ms)
    master_insert_pcm=b"\x00"*int(SAMPLE_RATE*master_insert_ms/1000)*2
    master_pcm=previous_pcm+master_insert_pcm+continuation_pcm
    master_wav=OUT/"algenib-sections-01-04-two-paragraphs-take6.wav"
    write_wav(master_wav,master_pcm)

    ffmpeg=shutil.which("ffmpeg")
    ffprobe=shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        raise RuntimeError("ffmpeg_or_ffprobe_missing")
    continuation_flac=OUT/"algenib-section04-two-paragraph-continuation.flac"
    continuation_mp3=OUT/"algenib-section04-two-paragraph-continuation.mp3"
    master_flac=OUT/"algenib-sections-01-04-two-paragraphs-take6.flac"
    master_mp3=OUT/"algenib-sections-01-04-two-paragraphs-take6.mp3"
    encode_jobs=[
        (continuation_wav,continuation_flac,"flac"),
        (continuation_wav,continuation_mp3,"mp3"),
        (master_wav,master_flac,"flac"),
        (master_wav,master_mp3,"mp3")
    ]
    for src,dst,codec in encode_jobs:
        if codec=="flac":
            args=[ffmpeg,"-hide_banner","-loglevel","error","-y","-i",str(src),"-c:a","flac","-compression_level","8",str(dst)]
        else:
            args=[ffmpeg,"-hide_banner","-loglevel","error","-y","-i",str(src),"-codec:a","libmp3lame","-b:a","192k",str(dst)]
        r=subprocess.run(args,capture_output=True,text=True,timeout=300)
        if r.returncode:
            raise RuntimeError("take6_audio_encode_failed:"+r.stderr[-1000:])

    # Mandatory full-file decode and container probe; ASR is a separate subsequent gate.
    decode=subprocess.run([ffmpeg,"-hide_banner","-v","error","-xerror","-err_detect","explode",
                           "-i",str(master_mp3),"-f","null","-"],capture_output=True,text=True,timeout=300)
    if decode.returncode:
        raise RuntimeError("take6_master_mp3_fatal_decode_failed:"+decode.stderr[-1000:])
    probe=subprocess.run([ffprobe,"-v","error","-show_entries","format=duration,size:stream=codec_name,sample_rate,channels",
                          "-of","json",str(master_mp3)],capture_output=True,text=True,timeout=60)
    if probe.returncode:
        raise RuntimeError("take6_master_mp3_ffprobe_failed:"+probe.stderr[-1000:])
    probe_json=json.loads(probe.stdout)
    duration_total=len(master_pcm)/2/SAMPLE_RATE
    rates=[x["words_per_minute"] for x in turn_reports]
    provider_transcript="\n\n".join(x["transcript"] for x in chunk_state)
    manifest={
        "status":"generated_pending_independent_asr_and_human_listening",
        "task_run_id":TASK_RUN_ID,
        "created_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source_repository":"onedayonemasterpiece/idea-hub",
        "source_commit":"dfd7a398b7518034274cb3a370b4afd9bf9a2c4f",
        "source_paragraph_count":2,
        "source_words":len(source_text.split()),
        "read_script_sha256":sha_bytes(source_text.encode("utf-8")),
        "raw_source_text_sha256":sha_bytes(raw_source_text.encode("utf-8")),
        "prepared_input_sha256":sha_bytes(prepared_bytes),
        "run_input_snapshot":{"file":"run-input-snapshot.json","bytes":len(snapshot_bytes),"sha256":RUN_INPUT_SNAPSHOT_SHA256,"runner_sha256":RUNNER_SHA256},        "previous_take5":{
            "task_run_id":previous_snapshot.get("task_run_id"),
            "source_text_sha256":previous_snapshot.get("source_text_sha256"),
            "wav":{"path":str(PREVIOUS_WAV.relative_to(ROOT)),"bytes":PREVIOUS_WAV.stat().st_size,"sha256":EXPECTED_PREVIOUS_WAV_SHA256},            "mp3_sha256": "645830adfaf5efb4284409f81fb61a5c7471951d4fd2ea32a173dbe544cb9d4f",
            "previous_script_final_phrase":"выясняется из одной…"
        },
        "completed_source_boundary":{
            "expected_next_text_starts":"…легенды, которую",
            "final_expected_words":"всё без исключения делало его человеком необыкновеннейшим для своего времени.",
            "full_source_script_sha256":sha_bytes(full_expected_script.encode("utf-8")),
            "final_source_sentence_is_complete":True
        },
        "voice":VOICE,"model":MODEL,
        "resource_control":{
            "consumer":"audiobooks","provider_key_source":"Vault-backed lease-wrapped key",
            "shared_live_version":shared_live_version,
            "shared_live_source_sha":"404b013a66546a1020f3a547fd978c89571be53e",
            "websockets_version":websockets.__version__,
            "resource_control_sdk_version":package_version("ai-resource-control"),
            "ready_seen":ready_seen,"resumption_checkpoints_observed":resumption_checkpoints,
            "reconnect_events":reconnects
        },
        "connection_architecture":"one guarded run_guarded lease; one live_interaction.provider.run; one persistent WebSocket; 3 sequential input portions; next text submitted only after previous server turn_complete",
        "fixed_instruction_set_once":True,"voice_config_set_once":True,
        "performance_instructions":{
            "target_wpm":"105–112; user reports Take5 tempo comfortable",
            "logical_pauses":"vary by structure; 700ms and 750ms measured acoustic interturn targets",
            "semantic_emphasis":"selective, not constant",
            "irony":"understated and limited to source-supported phrases"
        },
        "turn_results":turn_reports,
        "turn_input_receipts":submitted_inputs,
        "turn_saved_receipts":saved_inputs,
        "provider_events":{"file":trace_path.name,"bytes":trace_path.stat().st_size,"sha256":sha_bytes(trace_path.read_bytes())},
        "stitching":{
            "continuation_gaps":gap_reports,
            "master_section_boundary":{
                "target_acoustic_gap_ms":TARGET_SECTION_GAP_MS,
                "previous_native_tail_silence_ms":round(previous_tail_ms,1),
                "continuation_native_leading_silence_ms":round(continuation_head_ms,1),
                "inserted_silence_ms":round(master_insert_ms,1)
            },
            "method":"ordered native PCM concatenation; previous Take5 WAV reused and verified by SHA256; new chunks appended; no time-stretch, speed, pitch, formant, normalization, limiting, compression, denoise or crossfade",
            "duration_seconds":round(duration_total,3)
        },
        "technical_qc":{
            "ffprobe_status":"PASS",
            "ffprobe":probe_json,
            "full_mp3_decode_status":"PASS",
            "full_mp3_decode_command":"ffmpeg -v error -xerror -err_detect explode -i master.mp3 -f null -",
            "independent_asr_status":"PENDING",
            "human_listening_status":"PENDING"
        },
        "provider_transcript_diagnostic_only":provider_transcript,
        "outputs":{}
    }
    output_paths=[continuation_wav,continuation_flac,continuation_mp3,master_wav,master_flac,master_mp3]
    for p in output_paths:
        data=p.read_bytes()
        manifest["outputs"][p.name]={"path":str(p.relative_to(ROOT)),"bytes":len(data),"sha256":sha_bytes(data)}
    (OUT/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (OUT/"provider-transcript-diagnostic-only.txt").write_text(provider_transcript,encoding="utf-8")
    (OUT/"README.md").write_text(
        "# Hippel §4 — two-paragraph continuation, Take6\n\n"
        "The file appends the two source paragraphs that complete the Take5 boundary and start the portrait of Adam Sem Ham Japheth. "
        "Three sequential logical portions were submitted through one guarded persistent Live session; every next portion was queued only after the prior server turn_complete. "
        "The combined master reuses the previously verified Take5 PCM WAV and appends the new PCM. "
        "No time stretching, speed or pitch changes, normalization, dynamics processing, denoising or crossfade were applied.\n\n"
        "Generated is not final acceptance: independent ASR of the delivered master and human listening for continuity, pronunciation, pauses and irony remain pending.\n",
        encoding="utf-8"
    )
    return manifest

manifest=asyncio.run(generate_persistent_audio())
print(json.dumps({
    "status":manifest["status"],
    "task_run_id":TASK_RUN_ID,
    "source_words":manifest["source_words"],
    "turns":[{"turn":x["turn"],"words":x["words"],"seconds":x["duration_seconds"],"wpm":x["words_per_minute"]} for x in manifest["turn_results"]],
    "resource_control":manifest["resource_control"],
    "master_output":manifest["outputs"]["algenib-sections-01-04-two-paragraphs-take6.mp3"],
    "continuation_output":manifest["outputs"]["algenib-section04-two-paragraph-continuation.mp3"],
    "decode":"PASS",
    "ffprobe":manifest["technical_qc"]["ffprobe"]
},ensure_ascii=False,indent=2))