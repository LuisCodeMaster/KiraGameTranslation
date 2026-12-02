# Folha da partida (balões, botões, rótulos). Coordenadas do layout em inglês (AGT).
P = dict(pixel=1, auto=1, tam=9)
SF = dict(auto=1, fonte='serif_b')
CLARO = dict(cor=(232, 232, 232, 255), contorno=(72, 72, 72, 255), fonte='serif_b')
def px(caixa, texto, **k): return dict(P, caixa=caixa, texto=texto, **k)
def sf(caixa, texto, **k): return dict(SF, caixa=caixa, texto=texto, **k)
SUSP_TODOS = lambda y: [px([0, y, 28, y + 10], 'Susp', alinha='e'), px([0, y + 10, 30, y + 20], 'Todos', alinha='e')]
FALA_MAX = lambda y: [px([5, y, 45, y + 21], 'Fala|máx.', alinha='e')]
ITENS = [
    px([0, 64, 27, 77], 'Susp', alinha='e'), px([0, 78, 27, 91], 'Conf', alinha='e'),
    px([0, 95, 27, 108], 'Susp', alinha='e'), px([0, 109, 27, 122], 'Conf', alinha='e'),
    px([0, 126, 27, 139], 'Susp', alinha='e'), px([0, 144, 27, 157], 'Susp', alinha='e'),
    px([0, 165, 40, 176], 'Contra', alinha='e'), px([0, 181, 40, 194], 'Apoio', alinha='e'),
    px([0, 196, 48, 214], 'FATAL!', tam=12),
    sf([7, 497, 53, 508], 'Funções', tam=11),
    sf([1, 517, 70, 531], 'Fala', tam=12),
    sf([10, 548, 60, 563], 'Suspeita', tam=12),
    sf([17, 589, 63, 607], 'Apoiar?', tam=13, **CLARO), sf([66, 589, 128, 607], 'Rebater?', tam=13, **CLARO),
    sf([130, 589, 168, 607], 'Faltam', tam=13, **CLARO),
    sf([2, 629, 63, 647], 'Contra?', tam=13, **CLARO), sf([66, 629, 104, 647], 'Faltam', tam=13, **CLARO),
    sf([30, 1628, 256, 1658], 'Pensando...', tam=24, cor=(248, 248, 248, 255), contorno=None),
] + SUSP_TODOS(1660) + SUSP_TODOS(1687) + [
    px([0, 1716, 34, 1729], 'Própria', alinha='e'),
    sf([16, 1739, 55, 1757], 'Voltar', tam=13),
    sf([0, 1768, 130, 1789], 'Fala especial', tam=15, cor=(208, 208, 208, 255), contorno=(56, 56, 56, 255)),
    sf([10, 1833, 45, 1852], 'Sim', tam=14), sf([10, 1866, 45, 1885], 'Não', tam=14),
    dict(caixa=[88, 1889, 129, 1920], fundo=(0, 0, 0, 255), texto=' ', tam=16),  # só apaga: o jogo usa este pedaço preto como enchimento de outras faixas
    dict(caixa=[129, 1889, 224, 1920], fundo=(0, 0, 0, 255), texto='Tem certeza?', tam=16, cor=(248, 248, 248, 255), fonte='serif_b'),
    sf([18, 1964, 54, 1982], 'Passar', tam=14),
    px([15, 2220, 48, 2237], 'OK', tam=10),
    px([5, 2272, 46, 2287], 'Fala', alinha='e'),
] + FALA_MAX(2294) + [
    px([0, 2384, 28, 2394], 'Susp', alinha='e'), px([0, 2394, 30, 2404], 'Todos', alinha='e'),
] + FALA_MAX(2416) + FALA_MAX(2446) + [
    sf([0, 2548, 256, 2573], 'Toque para continuar.', tam=14, cor=(248, 248, 248, 255), contorno=None),
    sf([0, 2578, 256, 2614], 'Escolha um alvo.|Toque num personagem para ver os dados.', tam=12, cor=(248, 248, 248, 255), contorno=None),
    sf([0, 2618, 256, 2642], 'Aguardando o outro jogador.', tam=14, cor=(248, 248, 248, 255), contorno=None),
    px([10, 2654, 39, 2666], 'Susp', alinha='e'), px([10, 2667, 39, 2679], 'Conf', alinha='e'),
    px([10, 2718, 39, 2730], 'Susp', alinha='e'), px([10, 2731, 39, 2742], 'Conf', alinha='e'),
    px([10, 2789, 39, 2800], 'Susp', alinha='e'), px([10, 2852, 39, 2864], 'Susp', alinha='e'),
    px([8, 2909, 56, 2929], 'FATAL!', tam=12), px([8, 2946, 56, 2964], 'FATAL!', tam=12),
] + [i for y in (2980, 3014, 3044, 3078) for i in
     (px([8, y, 37, y + 10], 'Susp', alinha='e'), px([8, y + 10, 39, y + 20], 'Todos', alinha='e'))] + [
    px([7, 3112, 46, 3128], 'Fala', alinha='e'), px([7, 3144, 46, 3159], 'Fala', alinha='e'),
    px([7, 3171, 46, 3198], 'Fala|máx.', alinha='e'), px([7, 3205, 46, 3227], 'Fala|máx.', alinha='e'),
    px([12, 3273, 50, 3289], 'Própria'), px([12, 3307, 50, 3320], 'Própria'),
    px([12, 3337, 50, 3353], 'Apoio'), px([12, 3371, 50, 3384], 'Apoio'),
    px([12, 3400, 50, 3417], 'Contra'), px([12, 3435, 50, 3446], 'Contra'),
    sf([17, 3514, 63, 3533], 'Apoiar?', tam=13, **CLARO), sf([74, 3514, 112, 3533], 'Faltam', tam=13, **CLARO),
    sf([2, 3554, 63, 3573], 'Contra?', tam=13, **CLARO), sf([64, 3554, 104, 3573], 'Faltam', tam=13, **CLARO),
]
EN = {'kira_game/fukidasi': ITENS}
