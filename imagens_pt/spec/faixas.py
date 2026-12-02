F = {
    'bg/bg010a_bg010a': [{'caixa': [104, 88, 240, 142], 'texto': 'investiga', 'tam': 26, 'alinha': 'e', 'limiar': 330}],
    'bg/bg011a_bg011a': [{'caixa': [12, 76, 236, 124], 'texto': 'Resultado da|investigação', 'tam': 20, 'limiar': 330}],
    'bg/bg012a_bg012a': [{'caixa': [26, 56, 150, 98], 'texto': 'confirmado', 'tam': 22, 'limiar': 330}],
    'bg/bg020a_bg020a': [{'caixa': [26, 76, 226, 128], 'texto': 'A vez do KIRA', 'tam': 26, 'limiar': 200}],
    'bg/bg030a_bg030a': [{'caixa': [20, 76, 230, 128], 'texto': 'Votação', 'tam': 30, 'limiar': 330}],
    'bg/bg040a_bg040a': [{'caixa': [4, 52, 128, 130], 'texto': 'Prisão', 'tam': 34, 'limiar': 330}],
    'bg/bg043a_bg043a': [{'caixa': [0, 70, 150, 145], 'texto': 'Julgamento|do Kira', 'tam': 24, 'limiar': 200, 'alinha': 'e'}],
}


def TEXTURAS():
    for rel, itens in F.items():
        yield rel + '.png', itens
