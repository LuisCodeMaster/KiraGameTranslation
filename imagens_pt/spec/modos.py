MODOS = {
    'extra': ('Extras', 'Veja as imagens e|ouça as músicas|do Kira Game'),
    'guide': ('Guia', 'Técnicas para|jogar o Kira Game'),
    'mselect': ('Seleção de Modo', 'Escolha um|dos 6 modos'),
    'option': ('Opções', 'Volume do jogo e|apagar os dados|salvos no cartão'),
    'playmemo': ('Notas do Jogo', 'Técnicas para|jogar o Kira Game'),
    'single': ('Modo Solo', 'Kira Game contra|o computador'),
    'story': ('Modo História', 'Uma história dramática|em torno do Kira Game'),
    'vs': ('Modo VS', 'Kira Game contra|outros DS, sem fio'),
}


def TEXTURAS():
    for k, (titulo, texto) in MODOS.items():
        yield 'menu/exp_%s_exp_%s.png' % (k, k), [
            {'caixa': [50, 44, 214, 150], 'limiar': 330},
            {'caixa': [50, 44, 214, 150], 'area': [70, 48, 206, 76], 'texto': titulo, 'tam': 20, 'alinha': 'd', 'rot': 3,
             'cor': (40, 30, 26, 255), 'limiar': 0},
            {'caixa': [50, 44, 214, 150], 'area': [58, 80, 204, 144], 'texto': texto, 'tam': 14, 'rot': 3,
             'cor': (40, 30, 26, 255), 'limiar': 0},
        ]
    yield 'menu/titletouch_titletouch.png', [
        {'caixa': [0, 0, 256, 32], 'texto': 'Toque no DEATH NOTE', 'claro': 1, 'limiar': 250, 'tam': 20,
         'cor': (248, 248, 248, 255), 'contorno': (64, 112, 152, 255)}]
