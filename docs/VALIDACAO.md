# Validação e entradas de trabalho

Rascunhos de inventário, anexos recebidos e análises de migração ficam no twin
`glob_00_sistema_ia_tess__local/00_entrada/`, conforme o contrato do workspace.
Eles não integram o produto original nem a distribuição de plugins.

O validador continua examinando arquivos versionados e arquivos novos que o Git
versionaria. Não há exceção por nome de arquivo ou exclusão de Markdown para
fazer a validação passar. Um teste de regressão cria um documento não versionado
com nomenclatura incompatível e exige sua detecção.

Executar `make ci` antes de cada entrega. Esse comando verifica catálogo, marca,
marketplace e testes dos motores. Seu resultado não comprova qualidade de
respostas de modelos, instalação em outra conta ou homologação de release.
