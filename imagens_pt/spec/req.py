NOMES = {'月': 'Light', '竜崎': 'Ryuzaki', 'レイ': 'Raye', 'ナオミ': 'Naomi', '総一郎': 'Soichiro', '海砂': 'Misa',
         '高田': 'Takada', '松田': 'Matsuda', 'ワタリ': 'Watari'}
KIRA, L = 'Vença como Kira', 'Vença como L'
J1L = 'Julgue o L na primeira|fase do Kira'
P1K = 'Prenda o Kira na|primeira votação'
CARTAS = {  # nº: (vitória, bônus, nome)
    1: (KIRA, 'Vença em até 3 turnos', '月'), 2: (L, 'Vença com a suspeita|do Matsuda em 0', '竜崎'),
    3: (KIRA, J1L, 'レイ'), 4: (L, P1K, 'ナオミ'),
    5: (L, 'Vença com a confiança|do Aizawa e do Matsuda|em 100', '総一郎'), 6: (KIRA, J1L, '月'),
    7: (L, 'Vença com a confiança|da Sayu e do Soichiro|em 100', '海砂'), 8: (KIRA, 'Vença com a suspeita|da Misa e do Light|em 100', '高田'),
    9: ('Seja o Kira|e seja preso', 'Seja preso até|a 3ª votação', '月'), 10: (L, 'Vença com a confiança|do Soichiro em 100', '竜崎'),
    11: (L, 'Vença com a sua|suspeita em 0', '松田'), 12: (KIRA, 'Nunca receba|2 marcas de suspeita', '海砂'),
    13: (L, 'Higuchi, Namikawa e|Ooi com confiança|de 50 ou mais', 'ワタリ'),
    14: ('Kira, com a confiança|do Higuchi em 100', 'Vença com a suspeita|do Higuchi em 0', '海砂'),
    15: (KIRA, 'Todos com confiança|de 50 ou mais em você', '松田'), 16: (L, P1K, '月'),
    17: (L, 'Vença com o seguidor|preso', '竜崎'), 18: (KIRA, J1L, '月'),
    19: (L, 'Vença sem o seguidor|ser preso', '月'), 20: (L, P1K, '竜崎'),
}


def itens(n):
    vit, bon, nome = CARTAS[n]
    dupla = n in (9, 14)
    r = [{'caixa': [16, 0 if dupla else 6, 104, 26 if dupla else 36], 'texto': 'Objetivo', 'tam': 19},
         {'caixa': [10, 26 if dupla else 40, 162, 70], 'texto': vit, 'tam': 14},
         {'caixa': [30, 106, 150, 138], 'texto': 'Bônus', 'tam': 20},
         {'caixa': [10, 138, 162, 200], 'area': [12, 140, 160, 196], 'texto': bon, 'tam': 14},
         {'caixa': [181, 169, 255, 194], 'texto': NOMES[nome], 'tam': 17}]
    return r


def TEXTURAS():
    for n in CARTAS:
        yield 'bg/req%02da_req%02da.png' % (n, n), itens(n)
