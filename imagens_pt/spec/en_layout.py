# Folhas reorganizadas pela AGT (layout do inglês): single2, story_restart, tuto_game.
PRETO, BRANCO = (0, 0, 0, 255), (248, 248, 248, 255)
TINTA = (48, 40, 40, 255)
def lab(c, t, **k): return dict(caixa=c, texto=t, auto=1, fonte='serif_b', cor=TINTA, contorno=None, **k)
def faixa(c, t): return dict(caixa=c, fundo=PRETO, texto=t, cor=BRANCO, fonte='serif_b', tam=11)
AJUDA = [faixa([54, 731, 178, 746], 'Poder de fala inicial'),
         faixa([2, 747, 226, 761], 'Define o poder de fala de cada'),
         faixa([60, 762, 180, 776], 'jogador no começo.'),
         faixa([54, 779, 172, 793], 'Turnos por rodada'),
         faixa([0, 801, 224, 816], 'Define os turnos de cada rodada.'),
         faixa([58, 818, 184, 832], 'Voto mínimo'),
         faixa([4, 833, 222, 847], 'Desligado: o mais votado é preso'),
         faixa([20, 849, 220, 862], 'com qualquer número de votos.'),
         faixa([30, 866, 178, 881], 'Mensagens de dica'),
         faixa([0, 881, 200, 896], 'Desligado: as dicas'),
         faixa([50, 898, 170, 911], 'não aparecem.')]
EN = {
'menu/single2': [
    dict(caixa=[60, 8, 128, 60], papel=1, texto='Escolha|de regras', tam=16, rot=-3, cor=TINTA, fonte='serif_b'),
    lab([10, 138, 48, 154], 'Voltar', tam=12),
    lab([3, 196, 100, 222], 'Poder de fala|inicial', tam=12, alinha='e'),
    lab([3, 228, 100, 253], 'Turnos por|rodada', tam=12, alinha='e'),
    lab([3, 261, 100, 285], 'Voto|mínimo', tam=12, alinha='e'),
    lab([3, 293, 100, 317], 'Mensagens|de dica', tam=12, alinha='e'),
    lab([0, 398, 34, 434], 'Sim|Não', tam=14),
    lab([4, 598, 34, 617], 'Sim', tam=14), lab([4, 630, 34, 649], 'Não', tam=14),
] + AJUDA,
}

TITULOS = ['Início', 'Doces', 'Contato', 'Caçada', 'Colapso', 'Afeto', 'Vigilância', 'Infiltração', 'Encontro', 'Fim',
           'Light - Divino', 'Ryuzaki - Justiça']
# ordem das entradas na folha (capítulo, vermelha?)
ENTRADAS = [(1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (8, 1), (9, 0),
            (9, 1), (10, 0), (11, 0), (11, 1), (12, 0), (12, 1)]
VERMELHO = (224, 64, 64, 255)


def capitulos(titulos=TITULOS):
    r = []
    for k, (cap, verm) in enumerate(ENTRADAS):
        y = 848 + 40 * k
        cor = VERMELHO if verm else TINTA
        num = 'Capítulo %d' % min(cap, 11)
        r.append(dict(caixa=[5, y + 1, 162, y + 34], papel=1, so_texto=1, limiar=520, dilata=1, sat=40))
        r.append(dict(caixa=[8, y + 2, 120, y + 15], texto=num, tam=12, alinha='e', cor=cor, fonte='serif_b'))
        r.append(dict(caixa=[8, y + 16, 160, y + 33], texto=titulos[cap - 1], tam=14, cor=cor, fonte='serif_b'))
    return r


EN['menu/story_restart'] = [
    dict(caixa=[56, 4, 128, 60], papel=1, texto='Modo|História', tam=16, rot=-3, cor=TINTA, fonte='serif_b'),
    dict(caixa=[4, 84, 62, 123], papel=1, limiar=300, texto='Continuar|o jogo', tam=12, rot=8, cor=(84, 80, 76, 255), fonte='serif_b'),
    dict(caixa=[4, 138, 62, 183], papel=1, limiar=300, texto='Escolher|capítulo', tam=12, rot=8, cor=(84, 80, 76, 255), fonte='serif_b'),
    dict(caixa=[8, 201, 62, 249], papel=1, texto='Novo|jogo', tam=14, rot=8, cor=TINTA, fonte='serif_b'),
    lab([10, 266, 49, 281], 'Voltar', tam=12),
    dict(caixa=[44, 322, 128, 365], papel=1, texto='Escolha de|capítulo', tam=14, rot=-3, cor=TINTA, fonte='serif_b'),
    dict(copia=('{SKIN}/IMG/menu/single.png', [0, 76, 80, 132], [8, 777])),
] + capitulos()

P9 = dict(pixel=1, auto=1, tam=9)
BOT, BOTC = (240, 240, 240, 255), (64, 64, 64, 255)
def px(c, t, **k): return dict(P9, caixa=c, texto=t, **k)
def sf(c, t, **k): return dict(caixa=c, texto=t, auto=1, fonte='serif_b', **k)
_bolhas = []
for i, topo in enumerate((9, 73, 137, 201)):
    if i >= 2:
        _bolhas.append(px([12, topo + 12, 40, topo + 26], 'Susp', alinha='e')); continue
    _bolhas.append(px([12, topo + 8, 40, topo + 18], 'Susp', alinha='e'))
    if i < 2:
        _bolhas.append(px([12, topo + 20, 40, topo + 30], 'Conf', alinha='e'))
EN['menu/tuto_game'] = _bolhas + [
    px([16, 279, 50, 290], 'OK', tam=10), px([16, 343, 50, 354], 'OK', tam=10),
    px([0, 458, 46, 476], 'FATAL!', tam=12),
    px([0, 491, 36, 504], 'Apoio', alinha='e'), px([0, 507, 40, 518], 'Contra', alinha='e'),
] + [i for y in (521, 548, 575) for i in (px([0, y, 28, y + 10], 'Susp', alinha='e'), px([0, y + 10, 30, y + 20], 'Todos', alinha='e'))] + [
    px([6, 600, 46, 615], 'Fala', alinha='e'), px([6, 622, 44, 644], 'Fala|máx.', alinha='e'),
    px([0, 650, 34, 663], 'Própria', alinha='e'),
    sf([2, 848, 66, 864], 'Fala', tam=11, cor=(40, 40, 40, 255), contorno=None),
    sf([12, 880, 56, 895], 'Suspeita', tam=12, cor=(40, 40, 40, 255), contorno=None),
    sf([19, 1099, 55, 1115], 'Passar', tam=13, cor=BOT, contorno=BOTC), sf([19, 1131, 55, 1147], 'Voltar', tam=13, cor=BOT, contorno=BOTC),
    sf([14, 1162, 46, 1179], 'Sim', tam=13, cor=BOT, contorno=BOTC), sf([14, 1194, 46, 1211], 'Não', tam=13, cor=BOT, contorno=BOTC),
]
