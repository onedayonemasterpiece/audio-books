#!/usr/bin/env python3
"""Launch the Hippel Kaggle notebook with an encrypted, disposable authority bundle.

The Google provider keys stay in the canonical Vault. This transfers only the
Live resource-control URL, service credential, and expected ledger ID, encrypted
with Fernet and split across two private Kaggle datasets.
"""
from __future__ import annotations

import argparse
import base64
import json
import re
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import uuid


CURRENT_PHASE = "startup"
SAFE_RUNTIME_CODES = {
    "private_ai_resource_control_source_missing",
    "private_sdk_git_head_unavailable",
    "private_sdk_source_head_mismatch",
    "private_sdk_source_file_mismatch",
    "kernel_folder_must_contain_one_notebook_and_metadata",
    "kaggle_cli_missing",
    "kernel_metadata_id_must_include_owner",
    "kernel_metadata_id_invalid",
    "remote_secret_source_failed",
    "remote_encrypted_bundle_receipt_invalid",
    "private_sdk_wheel_build_failed",
    "private_sdk_wheel_build_ambiguous",
    "cipher_dataset_ref_mismatch",
    "key_dataset_ref_mismatch",
    "kernel_push_outcome_unknown",
    "kaggle_command_failed",
    "kaggle_dataset_not_ready",
    "kernel_dataset_sources_not_attached",
}

REMOTE_SECRET_SOURCE = r'''
import os, json, base64, urllib.request, urllib.parse
from cryptography.fernet import Fernet

url = (os.getenv("GOOGLE_AI_LIMITER_SUPABASE_URL") or "").strip().rstrip("/")
service_key = (os.getenv("GOOGLE_AI_LIMITER_SUPABASE_SERVICE_KEY") or "").strip()
if not url or not service_key:
    raise RuntimeError("dedicated_live_authority_binding_missing")

headers = {"apikey": service_key, "Accept": "application/json"}
if service_key.count(".") == 2:
    headers["Authorization"] = "Bearer " + service_key
query = urllib.parse.urlencode({
    "select": "ledger_id,contract",
    "singleton": "eq.true",
})
request = urllib.request.Request(
    url + "/rest/v1/ai_resource_meta?" + query,
    headers=headers,
    method="GET",
)
with urllib.request.urlopen(request, timeout=20) as response:
    rows = json.loads(response.read() or b"null")
if not isinstance(rows, list) or len(rows) != 1:
    raise RuntimeError("live_authority_ledger_readback_invalid")
row = rows[0]
if row.get("contract") != "ai_resource_leases_v1" or not row.get("ledger_id"):
    raise RuntimeError("live_authority_contract_mismatch")

payload = {
    "AI_RESOURCE_CONTROL_URL": url,
    "AI_RESOURCE_CONTROL_SERVICE_KEY": service_key,
    "AI_RESOURCE_LEDGER_ID": str(row["ledger_id"]),
}
fernet_key = Fernet.generate_key()
ciphertext = Fernet(fernet_key).encrypt(
    json.dumps(payload, separators=(",", ":")).encode("utf-8")
)
print(json.dumps({
    "ciphertext_b64": base64.b64encode(ciphertext).decode("ascii"),
    "fernet_key_b64": base64.b64encode(fernet_key).decode("ascii"),
}))
'''


def run(argv: list[str], *, cwd: Path | None = None, timeout: int = 300) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        argv,
        cwd=str(cwd) if cwd else None,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )


def require_ok(result: subprocess.CompletedProcess[str], code: str) -> str:
    if result.returncode != 0:
        raise RuntimeError(code)
    return result.stdout.strip()


def kaggle_command(binary: str, argv: list[str], *, cwd: Path | None = None, timeout: int = 300) -> str:
    return require_ok(run([binary, *argv], cwd=cwd, timeout=timeout), "kaggle_command_failed")


def dataset_version_when_ready(kaggle: str, dataset_ref: str, timeout_seconds: int = 300) -> int:
    """Wait until Kaggle has finished publishing a dataset version."""
    started = time.monotonic()
    while time.monotonic() - started < timeout_seconds:
        result = run(
            [kaggle, "datasets", "status", dataset_ref, "--format", "json"],
            timeout=60,
        )
        if result.returncode == 0:
            output = result.stdout.strip()
            position = output.find("{")
            if position >= 0:
                try:
                    payload = json.loads(output[position:])
                except Exception:
                    payload = {}
                status = str(payload.get("status") or "").lower()
                version = payload.get("current_version_number")
                if status == "ready" and isinstance(version, int) and version > 0:
                    return version
                if status in {"error", "failed", "deleted"}:
                    raise RuntimeError("kaggle_dataset_not_ready")
        time.sleep(5)
    raise RuntimeError("kaggle_dataset_not_ready")


def create_dataset(
    kaggle: str,
    owner: str,
    slug: str,
    title: str,
    files: dict[str, bytes],
    work_root: Path,
) -> str:
    folder = work_root / slug
    folder.mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    metadata = {
        "title": title,
        "id": f"{owner}/{slug}",
        "licenses": [{"name": "CC0-1.0"}],
    }
    (folder / "dataset-metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    dataset_ref = f"{owner}/{slug}"
    kaggle_command(kaggle, ["datasets", "create", "-p", str(folder), "-q", "-r", "zip"], timeout=900)
    dataset_version_when_ready(kaggle, dataset_ref)
    return dataset_ref


def kernel_state(kaggle: str, kernel_ref: str) -> str:
    result = run([kaggle, "kernels", "status", kernel_ref], timeout=60)
    if result.returncode != 0:
        return "UNKNOWN"
    text = (result.stdout + "\n" + result.stderr).upper()
    for state in ("CANCEL_ACKNOWLEDGED", "CANCELLED", "COMPLETE", "ERROR"):
        if state in text:
            return state
    if "RUNNING" in text or "QUEUED" in text or "PENDING" in text:
        return "RUNNING"
    return "UNKNOWN"


def dataset_absent(kaggle: str, owner: str, slug: str) -> bool:
    result = run(
        [kaggle, "datasets", "list", "--mine", "--search", slug, "--format", "json", "--page-size", "200"],
        timeout=90,
    )
    if result.returncode != 0:
        return False
    output = result.stdout.strip()
    if "No datasets found" in output:
        return True
    # The CLI may prefix JSON with its update warning. Parse only the JSON suffix.
    for marker in ("[", "{"):
        position = output.find(marker)
        if position < 0:
            continue
        try:
            payload = json.loads(output[position:])
        except Exception:
            continue
        def contains_dataset(value):
            if isinstance(value, dict):
                return any(contains_dataset(v) for v in value.values())
            if isinstance(value, list):
                return any(contains_dataset(v) for v in value)
            if isinstance(value, str):
                return value == slug or value == f"{owner}/{slug}"
            return False
        return not contains_dataset(payload)
    # A non-empty table/CSV that still mentions our unique run slug is a live dataset.
    return slug not in output and f"{owner}/{slug}" not in output


def delete_dataset(kaggle: str, dataset_ref: str) -> bool:
    owner, slug = dataset_ref.split("/", 1)
    if dataset_absent(kaggle, owner, slug):
        return True
    result = run([kaggle, "datasets", "delete", "--yes", dataset_ref], timeout=180)
    if result.returncode != 0:
        return False
    # Verify disappearance from the authenticated owner's Kaggle inventory.
    for attempt in range(3):
        if dataset_absent(kaggle, owner, slug):
            return True
        if attempt < 2:
            time.sleep(3)
    return False


def main() -> int:
    global CURRENT_PHASE
    parser = argparse.ArgumentParser()
    parser.add_argument("--kernel-path", type=Path, required=True)
    parser.add_argument("--sdk-source", type=Path, default=Path.home() / "projects" / "ai-resource-control-workloads-20261005")
    parser.add_argument("--ssh-host", default=os.environ.get("HIPPEL_SECRET_SOURCE_HOST", "runcoveer-production"))
    parser.add_argument("--container", default=os.environ.get("HIPPEL_SECRET_SOURCE_CONTAINER", "deployment-events-1"))
    parser.add_argument("--timeout-seconds", type=int, default=3600)
    parser.add_argument("--poll-seconds", type=int, default=10)
    parser.add_argument("--kaggle", default=os.environ.get("KAGGLE_CLI", str(Path.home() / ".local" / "bin" / "kaggle")))
    parser.add_argument("--receipt", type=Path, default=None)
    args = parser.parse_args()

    CURRENT_PHASE = "validate_runner_inputs"
    kernel_path = args.kernel_path.resolve()
    sdk_source = args.sdk_source.resolve()
    kaggle = str(Path(args.kaggle).expanduser())
    meta_path = kernel_path / "kernel-metadata.json"
    notebook_files = list(kernel_path.glob("*.ipynb"))
    if not meta_path.is_file() or len(notebook_files) != 1:
        raise RuntimeError("kernel_folder_must_contain_one_notebook_and_metadata")
    if not Path(kaggle).is_file():
        raise RuntimeError("kaggle_cli_missing")
    if not (sdk_source / "pyproject.toml").is_file() or not (sdk_source / "src" / "ai_resource_control").is_dir():
        raise RuntimeError("private_ai_resource_control_source_missing")
    sdk_head = require_ok(
        run(["git", "-C", str(sdk_source), "rev-parse", "HEAD"]),
        "private_sdk_git_head_unavailable",
    )
    if sdk_head != "f31738077dc4ad3f1e141a9eb252f84bce7d5379":
        raise RuntimeError("private_sdk_source_head_mismatch")
    expected_sdk_files = {
        "pyproject.toml": "e74c9629b694242e3f8203f651af314e96684ca890b9f7a4f8d0824747fa461a",
        "src/ai_resource_control/__init__.py": "aeea0d560952fb3bf1682148496959fb4b835c45e83da57a52fe80c51704f8d7",
        "src/ai_resource_control/client.py": "7bb64af520ffe10593a44dc2deb4c2f16941611398057eecc67c6960f0c608b8",
        "src/ai_resource_control/live.py": "2120e5dac57fb382377023f7fc31909cdae1d0e71b5baf629fbec22c34165e80",
        "src/ai_resource_control/workload.py": "096849ddc29655abe7afdd5328625ce0550f277ff50d24933bca4d0cc14225c9",
    }
    for relative, expected_sha in expected_sdk_files.items():
        import hashlib
        actual_sha = hashlib.sha256((sdk_source / relative).read_bytes()).hexdigest()
        if actual_sha != expected_sha:
            raise RuntimeError("private_sdk_source_file_mismatch")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    kernel_id = str(meta.get("id") or "")
    if "/" not in kernel_id:
        raise RuntimeError("kernel_metadata_id_must_include_owner")
    owner, kernel_slug = kernel_id.split("/", 1)
    if not owner or not kernel_slug:
        raise RuntimeError("kernel_metadata_id_invalid")

    run_id = str(uuid.uuid4())
    suffix = run_id.replace("-", "")[:10]
    cipher_slug = f"hippel-live-cipher-{suffix}"
    key_slug = f"hippel-live-key-{suffix}"
    kernel_ref = f"{owner}/{kernel_slug}"
    dataset_refs: list[str] = []
    push_attempted = False
    terminal_state = "NOT_STARTED"
    cleanup_results: dict[str, bool] = {}
    output_dir: Path | None = None
    status_detail = "not_started"
    preflight_status: str | None = None
    push_accepted = False
    kernel_version: int | None = None
    error_code: str | None = None
    error_type: str | None = None
    failure_phase: str | None = None
    dataset_sources_readback: list[str] = []
    dataset_sources_verified = False
    invalid_dataset_sources_warning = False

    try:
        # Remote side reads secrets but emits only Fernet ciphertext and the
        # independent Fernet key. No provider API key is copied from the registry.
        CURRENT_PHASE = "fetch_encrypted_authority_bundle"
        ssh_argv = [
            "ssh", "-T",
            "-o", "BatchMode=yes",
            "-o", "StrictHostKeyChecking=yes",
            "-o", "ConnectTimeout=8",
            args.ssh_host,
            "sudo", "-n", "docker", "exec", "-i", args.container, "python3", "-",
        ]
        remote = subprocess.run(
            ssh_argv,
            input=REMOTE_SECRET_SOURCE,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=90,
            check=False,
        )
        if remote.returncode != 0:
            raise RuntimeError("remote_secret_source_failed")
        try:
            secret_material = json.loads(remote.stdout.strip().splitlines()[-1])
            ciphertext = base64.b64decode(secret_material["ciphertext_b64"], validate=True)
            fernet_key = base64.b64decode(secret_material["fernet_key_b64"], validate=True)
        except Exception:
            raise RuntimeError("remote_encrypted_bundle_receipt_invalid") from None
        if not ciphertext or len(fernet_key) != 44:
            raise RuntimeError("remote_encrypted_bundle_receipt_invalid")

        with tempfile.TemporaryDirectory(prefix="hippel-kaggle-secure-") as temp_name:
            work_root = Path(temp_name)
            wheel_dir = work_root / "wheel"
            wheel_dir.mkdir()
            build = run(
                [
                    sys.executable, "-m", "pip", "wheel", "--no-deps",
                    "--disable-pip-version-check",
                    "--wheel-dir", str(wheel_dir),
                    str(sdk_source),
                ],
                timeout=300,
            )
            if build.returncode != 0:
                raise RuntimeError("private_sdk_wheel_build_failed")
            wheels = list(wheel_dir.glob("ai_resource_control-*.whl"))
            if len(wheels) != 1:
                raise RuntimeError("private_sdk_wheel_build_ambiguous")
            wheel_bytes = wheels[0].read_bytes()
            wheel_sha256 = hashlib.sha256(wheel_bytes).hexdigest()

            CURRENT_PHASE = "create_cipher_dataset"
            dataset_refs.append(f"{owner}/{cipher_slug}")
            cipher_ref = create_dataset(
                kaggle,
                owner,
                cipher_slug,
                f"Hippel Live Cipher {suffix}",
                {
                    "secrets.enc": ciphertext,
                    wheels[0].name: wheel_bytes,
                },
                work_root,
            )
            if cipher_ref != f"{owner}/{cipher_slug}":
                raise RuntimeError("cipher_dataset_ref_mismatch")

            CURRENT_PHASE = "create_key_dataset"
            dataset_refs.append(f"{owner}/{key_slug}")
            key_ref = create_dataset(
                kaggle,
                owner,
                key_slug,
                f"Hippel Live Key {suffix}",
                {"fernet.key": fernet_key},
                work_root,
            )
            if key_ref != f"{owner}/{key_slug}":
                raise RuntimeError("key_dataset_ref_mismatch")

            # The notebook source is copied to a temporary folder. The committed
            # metadata remains a reusable template with no secret dataset refs.
            staged_kernel = work_root / "kernel"
            shutil.copytree(kernel_path, staged_kernel)
            staged_meta_path = staged_kernel / "kernel-metadata.json"
            staged_meta = json.loads(staged_meta_path.read_text(encoding="utf-8"))
            staged_meta["is_private"] = "true"
            staged_meta["dataset_sources"] = dataset_refs
            staged_meta_path.write_text(
                json.dumps(staged_meta, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            notebook_path = next(staged_kernel.glob("*.ipynb"))
            notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
            for cell in notebook.get("cells", []):
                source = cell.get("source", "")
                if isinstance(source, list):
                    source = "".join(source)
                if isinstance(source, str):
                    cell["source"] = source.replace("TASK_RUN_ID_PLACEHOLDER", run_id)
            notebook_path.write_text(
                json.dumps(notebook, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )

            CURRENT_PHASE = "push_private_kernel"
            push_attempted = True
            # Treat every outcome as unknown until Kaggle acknowledges the push.
            # Keep encrypted inputs until an independent terminal status is read.
            terminal_state = "UNKNOWN"
            push = run(
                [kaggle, "kernels", "push", "-p", str(staged_kernel), "--timeout", str(args.timeout_seconds)],
                timeout=900,
            )
            push_match = re.search(
                r"Kernel version\s+(\d+)\s+successfully pushed",
                push.stdout,
                re.IGNORECASE,
            )
            push_accepted = push.returncode == 0 and push_match is not None
            if push_match is not None:
                kernel_version = int(push_match.group(1))
            invalid_dataset_sources_warning = bool(
                re.search(
                    r"invalid dataset sources|not valid dataset sources",
                    push.stdout,
                    re.IGNORECASE,
                )
            )
            if not push_accepted:
                status_detail = "push_outcome_unknown_datasets_retained"
                terminal_state = "UNKNOWN"
                raise RuntimeError("kernel_push_outcome_unknown")

            # The CLI can report a successful kernel push while silently
            # dropping invalid dataset sources. Read the saved server metadata
            # back before accepting the attachment.
            CURRENT_PHASE = "verify_kernel_dataset_sources"
            readback_dir = work_root / "kernel-readback"
            readback_dir.mkdir()
            readback = run(
                [kaggle, "kernels", "pull", kernel_ref, "-p", str(readback_dir), "-m"],
                timeout=180,
            )
            readback_meta_path = readback_dir / "kernel-metadata.json"
            if readback.returncode == 0 and readback_meta_path.is_file():
                try:
                    readback_meta = json.loads(readback_meta_path.read_text(encoding="utf-8"))
                    dataset_sources_readback = [
                        str(item) for item in (readback_meta.get("dataset_sources") or [])
                    ]
                    dataset_sources_verified = (
                        sorted(dataset_sources_readback) == sorted(dataset_refs)
                    )
                except Exception:
                    dataset_sources_verified = False
            if not dataset_sources_verified:
                status_detail = "kernel_dataset_sources_not_attached"
            CURRENT_PHASE = "wait_for_terminal_kernel"
            started = time.monotonic()
            while True:
                terminal_state = kernel_state(kaggle, kernel_ref)
                if terminal_state in ("COMPLETE", "ERROR", "CANCELLED", "CANCEL_ACKNOWLEDGED"):
                    break
                if time.monotonic() - started >= args.timeout_seconds + 120:
                    terminal_state = "UNKNOWN"
                    status_detail = "kernel_not_terminal_datasets_retained"
                    break
                time.sleep(max(2, args.poll_seconds))

            if terminal_state in ("COMPLETE", "ERROR", "CANCELLED", "CANCEL_ACKNOWLEDGED"):
                output_dir = Path(args.receipt).parent / "output" if args.receipt else work_root / "output"
                output_dir.mkdir(parents=True, exist_ok=True)
                CURRENT_PHASE = "download_kernel_output"
                output = run(
                    [kaggle, "kernels", "output", kernel_ref, "-p", str(output_dir), "-o", "-q"],
                    timeout=300,
                )
                status_detail = "terminal_output_downloaded" if output.returncode == 0 else "terminal_output_download_failed"

                preflight = output_dir / "hippel_live_preflight.json"
                if preflight.is_file():
                    try:
                        preflight_payload = json.loads(preflight.read_text(encoding="utf-8"))
                        preflight_status = str(preflight_payload.get("status") or "")
                        status_detail += ":" + preflight_status
                    except Exception:
                        status_detail += ":preflight_json_invalid"

            # A timeout/unknown status deliberately retains the inputs. A known
            # terminal status is the only point at which the two datasets are deleted.
    except Exception as exc:
        failure_phase = CURRENT_PHASE
        error_type = type(exc).__name__
        message = str(exc)
        error_code = (
            message
            if isinstance(exc, RuntimeError) and message in SAFE_RUNTIME_CODES
            else type(exc).__name__
        )
        status_detail = "exception_at:" + CURRENT_PHASE
    finally:
        if terminal_state in ("COMPLETE", "ERROR", "CANCELLED", "CANCEL_ACKNOWLEDGED") or not push_attempted:
            CURRENT_PHASE = "delete_and_verify_datasets"
            for ref in dataset_refs:
                try:
                    cleanup_results.setdefault(ref, delete_dataset(kaggle, ref))
                except Exception:
                    cleanup_results.setdefault(ref, False)

    receipt = {
        "task_run_id": run_id,
        "kernel_ref": kernel_ref,
        "kernel_status": terminal_state,
        "status_detail": status_detail,
        "phase": CURRENT_PHASE,
        "failure_phase": failure_phase,
        "push_attempted": push_attempted,
        "push_accepted": push_accepted,
        "kernel_version": kernel_version,
        "dataset_sources_expected": dataset_refs,
        "dataset_sources_readback": dataset_sources_readback,
        "dataset_sources_verified": dataset_sources_verified,
        "invalid_dataset_sources_warning": invalid_dataset_sources_warning,
        "error_code": error_code,
        "error_type": error_type,
        "temporary_datasets": dataset_refs,
        "dataset_cleanup_succeeded": cleanup_results,
        "secret_bundle": {
            "format": "fernet_encrypted_split_datasets",
            "contains_raw_google_provider_keys": False,
            "contains_central_authority_service_credential": True,
        },
        "private_sdk": {
            "source_head": sdk_head,
            "version": "0.1.14",
            "wheel_sha256": wheel_sha256 if "wheel_sha256" in locals() else None,
        },
        "live_preflight_status": preflight_status,
        "provider_call_attempted": bool(output_dir and (output_dir / "hippel_live_manifest.json").is_file()),
        "audio_manifest_present": bool(output_dir and (output_dir / "hippel_live_manifest.json").is_file()),
        "audio_generated": bool(output_dir and (output_dir / "hippel_live_manifest.json").is_file()),
        "output_directory": str(output_dir) if output_dir else None,
    }
    receipt_path = args.receipt or (kernel_path.parent / "runs" / f"{run_id}-secure-preflight.json")
    receipt_path.parent.mkdir(parents=True, exist_ok=True)
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # The receipt contains identifiers and statuses only; never credentials or ciphertext.
    print(json.dumps({
        "status": "ok" if error_code is None else "failed",
        "task_run_id": run_id,
        "kernel_ref": kernel_ref,
        "kernel_status": terminal_state,
        "status_detail": status_detail,
        "error_code": error_code,
        "datasets_created": len(dataset_refs),
        "datasets_deleted": sum(cleanup_results.values()),
        "cleanup_count": len(cleanup_results),
        "receipt": str(receipt_path),
    }, ensure_ascii=False))
    cleanup_complete = len(cleanup_results) == len(dataset_refs) and all(cleanup_results.values())
    return 0 if (
        error_code is None
        and terminal_state == "COMPLETE"
        and cleanup_complete
        and dataset_sources_verified
        and not invalid_dataset_sources_warning
    ) else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        # Emit only one of our fixed, non-secret error codes; never print a
        # subprocess response, URL, encrypted bundle, or service credential.
        message = str(exc)
        safe_code = message if isinstance(exc, RuntimeError) and message in SAFE_RUNTIME_CODES else type(exc).__name__
        print(json.dumps({"status": "failed", "phase": CURRENT_PHASE, "error_code": safe_code}))
        raise SystemExit(2)
