"""Usa o motor instalado da central de templates, sem duplicação."""

import os
from pathlib import Path
import subprocess
import sys


def main():
    home = Path.home()
    roots = (
        [Path(os.environ["TEMPLATES_ROOT"])]
        if os.environ.get("TEMPLATES_ROOT")
        else [
            home / "Projects/templates/glob_00_templates",
            home / ".local/share/tess-organogramas/templates",
        ]
    )
    for root in roots:
        motor = root / "_core/engines/render_organograma.py"
        if motor.is_file():
            candidates = [
                root / ".venv/bin/python",
                home / ".local/share/tess-organogramas/venv/bin/python",
            ]
            exe = next((p for p in candidates if p.is_file()), sys.executable)
            return subprocess.call([str(exe), str(motor), *sys.argv[1:]])
    raise SystemExit(
        "Central de templates sem o gerador de organogramas. Verifique TEMPLATES_ROOT e a instalação descrita na skill."
    )


if __name__ == "__main__":
    sys.exit(main())
