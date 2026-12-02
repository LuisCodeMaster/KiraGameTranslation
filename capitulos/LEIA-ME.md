# Capítulos novos

No painel, aba **Capítulos**: *Novo capítulo* cria um arquivo a partir do exemplo, *Editar* abre no editor,
*Ligado* coloca o capítulo no jogo e *Gerar e jogar* testa. Cada capítulo ligado entra no lugar do capítulo do jogo
que você escolher em `substitui`; dá para ligar vários ao mesmo tempo, cada um num lugar. Desligado, o original volta
na próxima ROM.

Sem o painel:

```
python capitulo.py ativar capitulos/yotsuba.capitulo
python capitulo.py desativar capitulos/yotsuba.capitulo
python capitulo.py lista
python capitulo.py gerar        (o painel roda sozinho antes de cada ROM)
```

O exemplo completo é o `yotsuba.capitulo` (a reunião da Yotsuba: Matsuda infiltrado, Kira Game contra o Higuchi).

## Cabeçalho

```
titulo: A Reunião da Yotsuba
substitui: 1      # capítulo do jogo que este substitui (1 a 10; 11 e 12 = as duas rotas do 11)
condicoes: 8      # de qual capítulo vêm o cartão de condições e o bônus (a maçã)
```

### Condições (`condicoes`)

O cartão mostrado antes do Kira Game e o bônus que dá a maçã são os do 1º Kira Game do capítulo escolhido. A vitória
é pelo seu papel; escolha um capítulo em que o cartão peça o mesmo papel que você tem (o programa avisa se não).

| condicoes | vencer como | bônus |
| --- | --- | --- |
| 1 | Kira | vencer em até 3 turnos |
| 2 | L | vencer com a dúvida do Matsuda em 0 |
| 3 | Kira | julgar o L na 1ª parte Kira |
| 4 | L | prender o Kira na 1ª votação |
| 5 | L | confiança do Aizawa e do Matsuda em 100 |
| 6 | L | confiança do Mogi e do Soichiro em 100 |
| 7 | Kira | ser preso até a 3ª votação |
| 8 | L | vencer com a sua dúvida em 0 |
| 9 | L | confiança do Higuchi, Namikawa e Ooi acima de 50 |
| 10 | Kira | confiança de todos acima de 50 |
| 11 | L | prender o adorador do Kira |
| 12 | L | vencer sem o adorador do Kira ser preso |

Os que não citam personagens (1, 3, 4, 8, 10) servem para qualquer elenco. O cartão é uma imagem (model/bg/reqNNa,
NN = 01, 02, 03, 04, 05, 07, 09, 11, 13, 15, 17, 19 para os capítulos 1 a 12): dá para traduzir ou redesenhar na aba
Imagens, lembrando que é o mesmo cartão do capítulo original.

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

## [vitoria] e [derrota]: rota por resultado

Com uma destas seções, perder o Kira Game **não** pede para tentar de novo: a história segue e mostra a cena de
acordo com o resultado.

```
[depois]      # opcional: toca primeiro, ganhando ou perdendo
[vitoria]     # só se você vencer (também vale [se vencer])
[derrota]     # só se você perder (também vale [se perder])
```

Sem `[vitoria]` nem `[derrota]`, o capítulo funciona como no jogo original: perdeu, tenta de novo.

Como funciona por dentro (bin_patch.asm): o capítulo liga o contador 14 antes do Kira Game; na derrota, o código
novo grava 1 no contador 15 e segue para a parte B, que escolhe a cena pelo contador 15. O contador 13 guarda o
lugar do capítulo, para o jogo carregar o roteiro certo depois do Kira Game mesmo com o cartão de outro capítulo.

## [kira game]

```
jogadores: Matsuda, Higuchi, Namikawa, Ooi, Misa, Mogi   # 4 a 8, sem Ryuk e Rem
voce: Matsuda       # quem você controla (padrão: o primeiro)
l: voce             # um jogador, "voce" ou "sorteio"
seguidor: Mikami   # opcional: o seguidor do Kira (sem isto, o jogo sorteia)
kira: Higuchi       # um jogador, "voce" ou "sorteio"
regra: 0            # 0 normal (o jogo usa 1, 2 e 3 em capítulos especiais)
ritmo: 12           # 10 a 14
```

## Limites de hoje

- O capítulo novo ocupa o lugar de um que já existe (e marca aquele capítulo como jogado no save). O menu do jogo
  tem 11 capítulos fixos; um 12º precisaria de mudança no código do menu.
- As condições e o bônus são as de um capítulo do jogo (veja a tabela).
- Um Kira Game por capítulo novo.
- A maçã do bônus fica registrada no capítulo de `condicoes` (é de lá que vêm o cartão e a regra do bônus).
- As falas de todos os capítulos ligados vão juntas no `deathnote_tmp.bin`, um arquivo de falas que o jogo não usa.
- O texto usa a fonte da sua tradução (com acentos).
