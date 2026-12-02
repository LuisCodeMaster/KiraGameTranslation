NOMES = ['Light', 'Ryuzaki', 'Misa', 'Soichiro', 'Matsuda', 'Mogi', 'Naomi', 'Sayu', 'Aizawa', 'Raye', 'Watari',
         'Higuchi', 'Namikawa', 'Ooi', 'Light', 'Near', 'Mello', 'Mikami', 'Takada']
EFEITOS = [
    'Zera a sua própria|suspeita.',
    'Deixa a suspeita|de todos em 50.',
    'A confiança do alvo|em você vai a 100.',
    'A confiança de todos|em você vai a 60.',
    'Tira até 10 de poder|de fala de cada um|e soma ao seu.',
    'Reduz em 10 o máximo|de fala de todos.',
    'Troca a sua suspeita|com a do alvo.',
    'Deixa o poder de fala|de todos em 40.',
    'A confiança do alvo|em você vai a 100|e a sua suspeita a 0.',
    'Aumenta em 10 o seu|máximo de fala e o|recupera por completo.',
    'Reduz em 20 a suspeita|de todos.',
    'Aumenta em 40 o seu|máximo de fala.',
    'Quem tem a maior|suspeita, fora você,|vai a 100.',
    'Aumenta em 20 a|suspeita de todos.',
    'Reduz em 30 o máximo|de fala do alvo.',
    'Zera o poder de fala|do alvo.',
    'A confiança do alvo|em você vai a 100;|a dos outros, a 0.',
    'Tira uma marca de|suspeita de cada um|que tiver marca.',
    'Reduz em 40 o poder|de fala do alvo.',
]


def itens(n):
    alto = n == 16  # Mello: cinco linhas, começa mais alto
    return [{'caixa': [14, 76 if alto else 80, 162, 100 if alto else 105], 'texto': 'Fala especial', 'tam': 18, 'limiar': 420},
            {'caixa': [4, 100 if alto else 108, 164, 200 if alto else 190], 'area': [8, 112, 160, 184], 'texto': EFEITOS[n],
             'tam': 14, 'limiar': 420},
            {'caixa': [168, 168, 256, 194], 'texto': NOMES[n], 'tam': 17, 'limiar': 420}]


def TEXTURAS():
    for n in range(len(NOMES)):
        yield 'menu/csele%02da_csele%02da.png' % (n, n), itens(n)
