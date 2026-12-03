"""Paridade entre o catálogo TESS e o catálogo do upstream (lacuna L7: origem de cada skill).

Cada skill do `catalogo.yaml` declara `origem`: `propria` ou `<prefixo>/<id>` do upstream. O catálogo do
upstream é lido no lugar dele (nunca copiado). Falha se:
  - uma skill do upstream não tem par TESS nem está em `upstream.excluidas`;
  - uma `origem` ou exclusão aponta para id que não existe no upstream.

Sem o upstream na máquina (ex.: CI do GitHub), os testes que dependem dele são pulados; a forma do campo
`origem` continua conferida por `scripts/validar.py`. Caminho alternativo: variável `UPSTREAM_CATALOGO`.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest
import yaml

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import validar  # noqa: E402

CAT = yaml.safe_load((RAIZ / "catalogo.yaml").read_text(encoding="utf-8"))
FONTE = Path(os.path.expanduser(os.environ.get("UPSTREAM_CATALOGO") or CAT["upstream"]["fonte"]))
EXCLUIDAS = set(CAT["upstream"].get("excluidas") or {})
PARES = {s["slug"]: s["origem"].removeprefix(validar.ORIGEM_PREFIXO)
         for s in CAT["skills"] if s.get("origem") != "propria"}

precisa_upstream = pytest.mark.skipif(not FONTE.is_file(), reason=f"catálogo do upstream ausente em {FONTE}")


@pytest.fixture(scope="module")
def ids_upstream() -> set[str]:
    return {s["id"] for s in json.loads(FONTE.read_text(encoding="utf-8"))["skills"]}


def test_toda_skill_declara_origem():
    sem = [s["slug"] for s in CAT["skills"] if not s.get("origem")]
    assert sem == [], f"skills sem origem: {sem}"


@precisa_upstream
def test_toda_skill_do_upstream_tem_par_ou_exclusao(ids_upstream):
    orfas = sorted(ids_upstream - set(PARES.values()) - EXCLUIDAS)
    assert orfas == [], f"skills do upstream sem par TESS nem exclusão em upstream.excluidas: {orfas}"


@precisa_upstream
def test_origem_aponta_para_id_existente(ids_upstream):
    invalidas = {slug: o for slug, o in PARES.items() if o not in ids_upstream}
    assert invalidas == {}, f"origem aponta para id inexistente no upstream: {invalidas}"


@precisa_upstream
def test_exclusao_aponta_para_id_existente(ids_upstream):
    assert sorted(EXCLUIDAS - ids_upstream) == []


def test_validador_recusa_origem_invalida(monkeypatch):
    original = validar.yaml.safe_load

    def carregar(texto):
        dado = original(texto)
        if isinstance(dado, dict) and "skills" in dado:
            dado["skills"][0]["origem"] = "outro/id"
            dado["skills"][1]["origem"] = dado["skills"][2]["origem"]
        return dado

    monkeypatch.setattr(validar.yaml, "safe_load", carregar)
    erros = validar.validar()
    assert any("origem inválida 'outro/id'" in e for e in erros)
    assert any("usada por mais de uma skill" in e for e in erros)


def test_rastreio_so_libera_o_ponteiro_e_o_bloco_upstream():
    texto = (RAIZ / "catalogo.yaml").read_text(encoding="utf-8")
    limpo = validar.sem_rastreio(texto)
    assert limpo.count("\n") == texto.count("\n")
    assert not any(rx.search(limpo) for rx, _ in validar.PROIBIDOS)
    # marca de terceiros fora do ponteiro continua barrada
    marca = "Manual de " + "Do" + "nos"  # montada em partes para o próprio arquivo não cair na regra
    vazado = validar.sem_rastreio(f"  - {{slug: tess-x, titulo: {marca}, origem: propria}}\n")
    assert any(rx.search(vazado) for rx, _ in validar.PROIBIDOS)


def test_origem_nao_vaza_para_o_marketplace():
    import gerar_marketplace

    publicado = json.dumps(gerar_marketplace.gerar(), ensure_ascii=False) + gerar_marketplace.bloco_readme()
    assert "origem" not in publicado
    assert not any(rx.search(publicado) for rx, _ in validar.PROIBIDOS)
