BRANCO, PRETO = (248, 248, 248, 255), (0, 0, 0, 255)
F = {
    'bg/kaishi0a_kaishi0a': [{'caixa': [0, 0, 64, 60], 'texto': 'INÍ', 'claro': 1, 'tam': 30, 'cor': BRANCO}],
    'bg/kaishi1a_kaishi1a': [{'caixa': [0, 0, 64, 60], 'texto': 'CIO', 'claro': 1, 'tam': 30, 'cor': BRANCO}],
    'bg/douchou_douchou': [{'caixa': [13, 6, 54, 26], 'texto': 'Apoiar', 'cinza': 1, 'fonte': 'sans_cond', 'tam': 10,
                            'cor': PRETO, 'contorno': BRANCO}],
    'bg/hanron_hanron': [{'caixa': [12, 8, 54, 30], 'texto': 'Rebater', 'cinza': 1, 'fonte': 'sans_cond', 'tam': 10,
                          'cor': PRETO, 'contorno': BRANCO}],
    'bg/bg006a_taikou': [{'caixa': [12, 8, 54, 30], 'texto': 'Contra', 'cinza': 1, 'fonte': 'sans_cond', 'tam': 10,
                          'cor': PRETO, 'contorno': BRANCO}],
    'bg/giwaku2a_giwaku2a': [{'caixa': [3, 0, 40, 16], 'texto': 'Susp.', 'apaga_tudo': 1, 'fonte': 'sans_cond',
                              'tam': 11, 'cor': BRANCO, 'contorno': PRETO}],
    'bg/getapple_getapple': [{'caixa': [3, 4, 98, 26], 'texto': 'Bônus alcançado!', 'claro': 1, 'fonte': 'sans_cond',
                              'tam': 11, 'cor': BRANCO}],
    'bg/taikou1a_taikou1a': [{'caixa': [32, 12, 226, 52], 'texto': 'Venceu o contra-ataque!', 'colorido': 1,
                              'tam': 17, 'cor': (224, 32, 40, 255)}],
    'bg/taikou2a_taikou2a': [{'caixa': [32, 12, 226, 52], 'texto': 'Perdeu o contra-ataque', 'colorido': 1, 'sat': 35,
                              'tam': 17, 'cor': (16, 72, 136, 255)}],
    'bg/jyouken_jyouken': [{'caixa': [24, 7, 104, 22], 'texto': 'Objetivo', 'claro': 1, 'fonte': 'sans', 'tam': 10, 'cor': BRANCO},
                           {'caixa': [20, 100, 108, 117], 'texto': 'Bônus', 'claro': 1, 'fonte': 'sans', 'tam': 10, 'cor': BRANCO}],
}


def TEXTURAS():
    for rel, itens in F.items():
        yield rel + '.png', itens
