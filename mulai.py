"""Peluncur otomatis proyek untuk menyiapkan .venv, dependensi, dan .env.

Skrip ini hanya memakai pustaka standar Python agar dapat langsung dijalankan
setelah ``git clone`` melalui perintah ``python mulai.py`` di Windows, macOS,
maupun Linux tanpa perlu instalasi manual satu per satu.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT_DIR = Path(__file__).resolve().parent
VENV_DIR = ROOT_DIR / ".venv"
REQ_FILE = ROOT_DIR / "requirements.txt"
ENV_FILE = ROOT_DIR / ".env"
ENV_EXAMPLE_FILE = ROOT_DIR / ".env.example"
CORE_FILE = ROOT_DIR / "core.py"

PLACEHOLDER_KEYS = frozenset(
    {
        "",
        "your_api_key_here",
        "your-api-key-here",
        "isi_api_key_anda",
        "isi_api_key_groq_anda_di_sini",
        "changeme",
        "replace_me",
        "api_key_here",
    }
)


def get_venv_python(venv_dir: Path) -> Path:
    """Mengembalikan path interpreter Python di dalam virtual environment."""
    if os.name == "nt":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def ensure_virtualenv(venv_dir: Path) -> Path:
    """Membuat virtual environment .venv jika belum tersedia."""
    venv_python = get_venv_python(venv_dir)
    if venv_python.exists():
        return venv_python

    print("[1/3] Membuat virtual environment (.venv)...")
    subprocess.run(
        [sys.executable, "-m", "venv", str(venv_dir)],
        cwd=str(ROOT_DIR),
        check=True,
    )
    return venv_python


def dependencies_installed(venv_python: Path) -> bool:
    """Memeriksa apakah dependensi inti sudah terpasang di dalam .venv."""
    probe = subprocess.run(
        [str(venv_python), "-c", "import requests, dotenv"],
        cwd=str(ROOT_DIR),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return probe.returncode == 0


def ensure_dependencies(venv_python: Path, req_file: Path) -> None:
    """Menginstal dependensi dari requirements.txt jika belum tersedia di .venv."""
    if dependencies_installed(venv_python):
        return

    if not req_file.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {req_file}")

    print("[2/3] Menginstal dependensi dari requirements.txt...")
    subprocess.run(
        [str(venv_python), "-m", "pip", "install", "-r", str(req_file)],
        cwd=str(ROOT_DIR),
        check=True,
    )


def _read_env_api_key(env_file: Path) -> str:
    """Membaca nilai LLM_API_KEY dari .env lokal tanpa mencetak isinya."""
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        if key.strip() != "LLM_API_KEY":
            continue
        cleaned = value.split("#", 1)[0].strip().strip('"').strip("'")
        return cleaned
    return ""


def ensure_env_ready(env_file: Path, example_file: Path) -> bool:
    """Menyiapkan file .env dari .env.example dan mengecek kesiapan LLM_API_KEY."""
    if not env_file.exists():
        if not example_file.exists():
            print("[Kesalahan] File .env.example tidak ditemukan.", file=sys.stderr)
            return False
        shutil.copyfile(example_file, env_file)
        print("[Info] File .env dibuat otomatis dari .env.example.")
        print("Silakan buka file .env dan isi LLM_API_KEY Anda, lalu jalankan ulang: python mulai.py")
        return False

    api_key = _read_env_api_key(env_file)
    if api_key.lower() in PLACEHOLDER_KEYS:
        print("[Info] LLM_API_KEY di file .env belum diisi atau masih berupa placeholder.")
        print("Silakan isi LLM_API_KEY di file .env lokal Anda, lalu jalankan ulang: python mulai.py")
        return False

    return True


def main() -> int:
    """Menyiapkan lingkungan kerja lalu menjalankan core.py secara langsung."""
    try:
        venv_python = ensure_virtualenv(VENV_DIR)
        ensure_dependencies(venv_python, REQ_FILE)
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"[Gagal Menyiapkan Lingkungan] {exc}", file=sys.stderr)
        return 1

    if not ensure_env_ready(ENV_FILE, ENV_EXAMPLE_FILE):
        return 1

    print("[3/3] Menjalankan core.py melalui .venv...\n")
    result = subprocess.run([str(venv_python), str(CORE_FILE)], cwd=str(ROOT_DIR))
    return result.returncode


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nDibatalkan oleh pengguna.")
        raise SystemExit(130)
