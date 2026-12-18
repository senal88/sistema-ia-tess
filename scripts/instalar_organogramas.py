"""Instala o pacote interno já montado. Não requer Git nem privilégios de administrador."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import venv
import zipfile


def apontar(destino, alvo, versoes):
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.resolve() == alvo.resolve():
        return
    windows = os.name == "nt"
    if destino.exists() or destino.is_symlink():
        link = destino.is_symlink() or (windows and os.path.isjunction(destino))
        if not link or not destino.resolve().is_relative_to(versoes.resolve()):
            raise SystemExit(
                f"Instalação existente preservada em {destino}. Verifique a origem."
            )
        if windows:
            destino.rmdir()
        else:
            destino.unlink()
    if windows:
        subprocess.run(
            ["cmd.exe", "/d", "/c", "mklink", "/J", str(destino), str(alvo)], check=True
        )
    else:
        destino.symlink_to(
            os.path.relpath(alvo, destino.parent), target_is_directory=True
        )


def conferir(pacote):
    meta = json.loads((pacote / "origem.json").read_text(encoding="utf-8"))
    arquivo = pacote / "componentes.zip"
    sha = hashlib.sha256(arquivo.read_bytes()).hexdigest()
    if sha != meta["sha256"]:
        raise SystemExit(
            "Pacote incompleto ou alterado. Extraia a versão original novamente."
        )
    return arquivo, sha[:16]


def instalar(pacote, home):
    arquivo, versao = conferir(pacote)
    base = home / ".local/share/tess-organogramas"
    versoes = base / "versoes"
    raiz = versoes / versao
    raiz.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(arquivo) as z:
        z.extractall(raiz)
    env = raiz / "motor/.venv"
    exe = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not exe.is_file():
        venv.create(env, with_pip=True)
    subprocess.run(
        [
            str(exe),
            "-m",
            "pip",
            "install",
            "--disable-pip-version-check",
            "--only-binary=:all:",
            "-r",
            str(raiz / "dependencias.txt"),
        ],
        check=True,
    )
    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp)
        entrada = pasta / "teste.txt"
        entrada.write_text("Direção\n  Assessoria\n  Gerência", encoding="utf-8")
        ambiente = os.environ.copy()
        for key in ("TEMPLATES_ROOT", "PYTHONPATH", "PYTHONHOME"):
            ambiente.pop(key, None)
        subprocess.run(
            [
                str(exe),
                "-X",
                "utf8",
                str(raiz / "scripts/tess_organogramas.py"),
                "--entrada",
                str(entrada),
                "--saida",
                tmp,
            ],
            env=ambiente,
            check=True,
        )
        for ext in ("pptx", "docx"):
            with zipfile.ZipFile(pasta / f"Organograma.{ext}") as office:
                if office.testzip():
                    raise SystemExit("Falha na conferência do documento.")
        if "Gerência" not in (pasta / "Organograma.html").read_text(encoding="utf-8"):
            raise SystemExit("Falha na conferência do HTML.")
    skill = raiz / "skills/tess-organogramas"
    for usuario in (".agents", ".claude"):
        apontar(home / usuario / "skills/tess-organogramas", skill, versoes)
    (base / "ativo.txt").write_text(versao, encoding="utf-8")
    print("Organogramas instalados para Codex e Claude Code. Abra uma nova conversa.")


if __name__ == "__main__":
    if sys.version_info < (3, 12):
        raise SystemExit("Use Python 3.12 ou superior.")
    instalar(Path(__file__).resolve().parent, Path.home())
