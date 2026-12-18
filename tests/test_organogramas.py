import hashlib
import json
import os
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from instalar_organogramas import apontar, conferir
from tess_organogramas import localizar


def test_instalacao_da_equipe(tmp_path):
    base = tmp_path / ".local/share/tess-organogramas"
    raiz = base / "versoes/abc/motor"
    arquivo = raiz / "_core/engines/render_organograma.py"
    arquivo.parent.mkdir(parents=True)
    arquivo.touch()
    (base / "ativo.txt").write_text("abc")
    assert localizar(tmp_path)[-1] == str(arquivo)
    with pytest.raises(SystemExit):
        localizar(tmp_path, str(tmp_path / "inexistente"))


def test_confere_pacote(tmp_path):
    arquivo = tmp_path / "componentes.zip"
    arquivo.write_bytes(b"teste")
    (tmp_path / "origem.json").write_text(
        json.dumps({"sha256": hashlib.sha256(b"teste").hexdigest()})
    )
    assert conferir(tmp_path)[0] == arquivo
    arquivo.write_bytes(b"")
    with pytest.raises(SystemExit):
        conferir(tmp_path)


@pytest.mark.skipif(os.name == "nt", reason="validação de atalhos POSIX")
def test_atualiza_sem_tocar_em_pasta_existente(tmp_path):
    versoes = tmp_path / "versoes"
    link = tmp_path / "skills/tess-organogramas"
    for nome in ("a", "a", "b"):
        pasta = versoes / nome
        pasta.mkdir(parents=True, exist_ok=True)
        apontar(link, pasta, versoes)
        assert link.resolve() == pasta
    with pytest.raises(SystemExit):
        apontar(tmp_path / "skills", pasta, versoes)
