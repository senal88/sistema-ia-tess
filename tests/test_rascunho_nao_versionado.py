"""Rascunho dentro do produto continua sujeito à política de marca."""
from pathlib import Path
import tempfile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validar


def test_documento_nao_versionado_continua_validado():
    with tempfile.TemporaryDirectory(prefix="rascunho-teste-", dir=validar.RAIZ) as td:
        p = Path(td) / "inventario.md"
        p.write_text("Manual de " + "Do" + "nos", encoding="utf-8")
        assert p in set(validar.arquivos())
        assert any(str(p.relative_to(validar.RAIZ)) in erro for erro in validar.validar())


def test_contagem_de_skills_exclui_arquivos_soltos(capsys):
    assert validar.main() == 0
    quantidade = sum(p.is_dir() for p in (validar.RAIZ / "skills").iterdir())
    assert f"{quantidade} skills" in capsys.readouterr().out
