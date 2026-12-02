TITULOS = {1: 'Início', 2: 'Doces', 3: 'Contato', 4: 'Caçada', 5: 'Colapso', 6: 'Afeto', 7: 'Vigilância',
           8: 'Infiltração', 9: 'Encontro', 10: 'Fim', 11: 'Divino', '1x': 'Justiça'}
BR = (248, 248, 248, 255)


def TEXTURAS():
    for k, t in TITULOS.items():
        nome = 'epbg%sa' % (k if k == '1x' else '%02d' % k)
        itens = [{'caixa': [110, 80, 252, 128], 'area': [110, 84, 244, 126], 'texto': t, 'claro': 1, 'limiar': 430,
                  'tam': 26, 'alinha': 'd', 'cor': BR}]
        if k in (11, '1x'):
            itens.append({'caixa': [20, 134, 200, 160], 'texto': 'episode 11 - ' + ('Light' if k == 11 else 'Ryuzaki'),
                          'claro': 1, 'limiar': 430, 'tam': 16, 'alinha': 'e', 'fonte': 'serif', 'cor': BR})
        yield 'story/%s_%s.png' % (nome, nome), itens
    for k in (1, 2):
        nome = 'chapt%02da' % k
        yield 'story/%s_%s.png' % (nome, nome), [
            {'caixa': [100, 50, 256, 124], 'area': [104, 56, 250, 122], 'texto': TITULOS[k], 'claro': 1, 'limiar': 430,
             'tam': 40, 'alinha': 'd', 'cor': BR},
            {'caixa': [100, 128, 256, 192], 'claro': 1, 'limiar': 160, 'dilata': 3}]
