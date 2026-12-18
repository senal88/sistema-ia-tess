"""Resolve a instalação da equipe ou a central local de templates."""

from pathlib import Path
import os
import subprocess
import sys


def localizar(home, indicado=None):
    base = home / ".local/share/tess-organogramas"
    if indicado:
        roots = [Path(indicado).expanduser()]
    else:
        roots = [Path(__file__).resolve().parents[1] / "motor"]
        ativo = base / "ativo.txt"
        if ativo.is_file():
            versao = ativo.read_text(encoding="utf-8").strip()
            if versao and versao.isalnum():
                roots.append(base / "versoes" / versao / "motor")
        roots.extend(
            [home / "Projects/templates/glob_00_templates", base / "templates"]
        )
    binario = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    for root in roots:
        motor = root / "_core/engines/render_organograma.py"
        if motor.is_file():
            candidatos = (root / ".venv" / binario, base / "venv" / binario)
            exe = next((p for p in candidatos if p.is_file()), sys.executable)
            return [str(exe), "-X", "utf8", str(motor)]
    raise SystemExit(
        "Gerador ausente. Use o instalador interno do Grupo Tess ou verifique TEMPLATES_ROOT."
    )


if __name__ == "__main__":
    cmd = localizar(Path.home(), os.environ.get("TEMPLATES_ROOT"))
    sys.exit(subprocess.call([*cmd, *sys.argv[1:]]))
