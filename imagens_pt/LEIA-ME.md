# Imagens em português

`python imagens_pt/gerar.py` cria a skin **traducao_pt** em `skins/traducao_pt` (127 imagens):

- menus, telas e botões do Kira Game (a partir das imagens em inglês da AGT);
- cartões de condição (20), de fala especial (19), placas de nome (25), faixas da partida
  (investigação, votação, prisão, julgamento), selos (Apoiar, Rebater, Contra, INÍCIO), cartões dos modos,
  títulos dos episódios e o "Toque no DEATH NOTE" (a partir das texturas japonesas).

Antes: rode a opção **ingles** do painel (precisa da ROM com o patch em inglês) para ter `data/en_IMG`.
Depois: ligue a skin **traducao_pt** no painel e gere a ROM. Quatro folhas (balões da partida, regras do modo
solo, lista de capítulos e tutorial) usam o layout do inglês; o arquivo `base_en.json` da skin avisa o painel.

Para mudar um texto, edite o arquivo em `spec/` e rode de novo. As imagens que você editar à mão no painel
vencem a skin.
