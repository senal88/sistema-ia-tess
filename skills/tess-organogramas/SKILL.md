---
name: tess-organogramas
description: >-
  Use quando receber texto, lista, tabela, XLSX ou CSV para criar ou atualizar um organograma familiar, societário, patrimonial, organizacional, integrado ou matricial do Grupo Tess em PPTX, DOCX e HTML. Não use para parecer sucessório, apuração jurídica de controle ou fluxograma de etapas.
---

# Organogramas do Grupo Tess

Entregue os três arquivos completos. O usuário pode apenas descrever a estrutura. Interprete a linguagem natural nesta conversa. Preserve o documento original e gere uma nova versão em pasta privada da entrega.

## Interpretar

1. Leia títulos, abas e linhas úteis. Mantenha o sentido de cada vínculo. Para pessoas e empresas, registre do titular para a investida. Para hierarquia, registre do superior para quem se reporta. Diferencie capital, voto, administração, união, filiação, titularidade e reporte de projeto. Registre cada elo direto uma vez.
2. Escolha `familiar`, `societario`, `patrimonial`, `integrado`, `organizacional` ou `matricial`. Combine família e empresas em integrado. Use o papel descrito na fonte. Preserve a geração, o núcleo e a vigência apenas se declarados.
3. Com texto livre, planilha irregular ou nomes homônimos, monte internamente um JSON temporário UTF-8. Use uma lista `nos` de objetos com `id` único, `nome`, `tipo` (Pessoa, Empresa, Holding, Ativo ou cargo), `descricao`, `geracao` e `grupo`. A lista `vinculos` contém `origem` e `destino` pelos IDs, `vinculo` em linguagem natural, `percentual` em pontos percentuais, `situacao`, `fonte` e `indireta` booleana. Na raiz use `titulo`, `modelo`, `data` e `nota`. Para mapas familiares v2, utilize o adaptador exportar_organograma.py do hub TESS.
4. Não preencha ausências com zero. Não infira parentesco pelo sobrenome nem participação pelo cargo. Trate dados informados como a validar. Só marque confirmado com evidência. Não invente elos indiretos ou complete o capital por diferença. Se duas pessoas não puderem ser distinguidas, uma relação for contraditória ou a soma ultrapassar 100% da mesma base, peça apenas o esclarecimento necessário. Revise o sentido de parentescos como “é filho de” e escreva um rótulo inequívoco.
5. Com a planilha padrão, aceite diretamente as abas Estrutura, Vínculos e Configurações. Confira o resultado do mapeamento contra as linhas originais. Para CSV simples use Nome e Superior ou Origem, Destino e Vínculo. Preserve acentuação e percentuais com vírgula. Para coluna sem cabeçalho reconhecido, normalize a entrada como no passo 3.

## Gerar e conferir

Localize a raiz real da skill, dois níveis acima desta pasta após resolver atalhos. Na instalação da equipe também é possível ler o identificador de ~/.local/share/tess-organogramas/ativo.txt e usar ~/.local/share/tess-organogramas/versoes/<identificador>. No plugin, use CLAUDE_PLUGIN_ROOT. Execute os comandos a partir dessa raiz pelo diretório de trabalho da ferramenta ou caminho absoluto. No Windows use py -3.12 em lugar de python3. Use `scripts/tess_organogramas.py` para acionar a central.

```sh
python3 scripts/tess_organogramas.py --entrada "$ENTRADA" --saida "$SAIDA" --nome "Organograma"
python3 scripts/tess_organogramas.py --modelos --saida "$PASTA_MODELOS"
```

A segunda opção serve apenas para solicitar os modelos e a planilha vazia. Na equipe, execute instalar_organogramas.py do pacote interno uma vez. Para desenvolvimento, use o repositório privado glob_00_templates com o gerador e o ambiente Python de requirements.txt em .venv. TEMPLATES_ROOT aponta para esse checkout quando fora do local padrão. A instalação local também aceita um ponteiro em ~/.local/share/tess-organogramas/templates.

Compare quantidades, nomes e percentuais. Verifique os links do índice, a volta, os conectores e a legibilidade de cada página renderizada. Abra o HTML sem rede. Entregue os arquivos nativos e relate as lacunas reais, sem expor a especificação interna ou enviar a terceiros.
