# Capítulos novos

Escreva o capítulo num arquivo `.capitulo` (texto, UTF-8) e gere com:

```
python capitulo.py capitulos/yotsuba.capitulo
```

Depois gere a ROM como sempre (**Gerar e jogar** no painel). O capítulo novo entra no lugar do capítulo que você
escolher em `substitui`; para voltar ao original: `python capitulo.py --desfazer N` e gere a ROM de novo.

O exemplo completo é o `yotsuba.capitulo` (a reunião da Yotsuba: Matsuda infiltrado, Kira Game contra o Higuchi).

## Cabeçalho

```
titulo: A Reunião da Yotsuba
substitui: 1      # capítulo do jogo que este substitui (1 a 10; 11 e 12 = as duas rotas do 11)
condicoes: 8      # de qual capítulo vêm as condições de vitória e bônus mostradas antes do jogo
```

## [antes] e [depois]: as cenas

| Linha | O que faz |
| --- | --- |
| `Nome: fala` | balão de fala. Até 3 linhas; a quebra é automática (avisa se passar) |
| `Nome pensa: fala` | balão de pensamento |
| `Ryuk: fala` / `Rem: fala` | balão de shinigami |
| `narra: texto` | narração na tela (várias seguidas formam uma página) |
| `entra Nome esquerda` | onde o personagem aparece (`esquerda`, `direita`, `centro`) e, opcional, `rosto N` e `variante N` |
| `rosto Nome N` | troca a expressão (0 a 6, depende do personagem) |
| `sai` | tira o retrato da tela |
| `fundo nome` | troca o fundo (o primeiro `fundo` abre a cena) |
| `musica N` / `para_musica` | música da cena (ids usados pelo jogo: 1, 4, 5, 6, 7, 8, 9, 22) |
| `escurece` / `clareia` | escurece e clareia a tela |
| `espera` | espera um toque |

O jogo mostra um retrato por vez: quem fala aparece, do lado que você escolheu em `entra` (ou do lado oposto ao de
quem falou antes).

**Personagens:** light, l (ou ryuzaki), misa, soichiro, matsuda, mogi, naomi, sayu, aizawa, raye, watari, higuchi,
namikawa, ooi, light2 (fase do Near), near, mello, mikami, takada, ryuk, rem.

**Fundos:** caderno, hotel, monitores, quarto, rua_noite, rua_dia, faculdade, reuniao, parede, banheiro, tunel, carro,
carro_noite, quadrinho, telas_kira, revolver, pulo, tv_kira, light_caderno, misa_tv, l_e_light, escritorio,
l_sentado, carro2, vidro_quebrado, quarto_rosa, light_sorriso, beiral, light_lua, light_mao, rem, rem_sepia,
light_sepia, cidade_noite, faixa, nuvens, floresta.

## [kira game]

```
jogadores: Matsuda, Higuchi, Namikawa, Ooi, Misa, Mogi   # 4 a 8, sem Ryuk e Rem
voce: Matsuda       # quem você controla (padrão: o primeiro)
l: voce             # um jogador, "voce" ou "sorteio"
kira: Higuchi       # um jogador, "voce" ou "sorteio"
regra: 0            # 0 normal (o jogo usa 1, 2 e 3 em capítulos especiais)
ritmo: 12           # 10 a 14
```

## Limites de hoje

- O capítulo novo ocupa o lugar de um que já existe (e marca aquele capítulo como jogado no save).
- As condições de vitória e bônus são as do capítulo de `condicoes`.
- As falas novas vão no arquivo de falas `deathnote_tmp.bin`, que o jogo não usa: um capítulo novo por vez.
- O texto usa a fonte da sua tradução (com acentos).
