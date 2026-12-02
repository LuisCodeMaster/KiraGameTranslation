VOLTAR = lambda b: {'caixa': b, 'area': [b[0] - 3, b[1] - 1, b[2] + 4, b[3] + 1], 'texto': 'Voltar'}
NOTAS = ['Como achar o Kira', 'Como achar o L', 'Mensagens úteis', 'Maçãs', 'Seguidores', 'Contra-ataques',
         'Escondendo o Kira', 'Vencendo como Kira', 'Vencendo como L', 'Confiança silenciosa', 'Dicas do modo VS',
         'Além do guia']
CX = [[10, 469, 122, 497], [19, 533, 122, 561], [4, 597, 122, 624], [13, 661, 110, 688], [19, 725, 106, 752],
      [19, 789, 106, 816], [13, 853, 112, 880], [4, 917, 122, 944], [7, 981, 116, 1008], [4, 1045, 121, 1072],
      [5, 1109, 122, 1136], [4, 1173, 122, 1200]]
S = {
'menu/ex_inspect': [
    {'caixa': [22, 0, 128, 30], 'texto': 'Galeria', 'rot': -3},
    {'caixa': [46, 64, 128, 112], 'texto': 'Persona-|gens', 'rot': -3},
    VOLTAR([9, 202, 48, 218]),
    {'caixa': [0, 850, 95, 864], 'texto': 'Voltar à seleção', 'fonte': 'sans'},
    {'caixa': [0, 865, 95, 881], 'texto': 'Cenas do jogo'}],
'menu/extra': [
    {'caixa': [15, 0, 128, 34], 'texto': 'Extras', 'rot': -3},
    {'caixa': [40, 64, 128, 112], 'texto': 'Teste|de som', 'rot': -3},
    {'caixa': [5, 136, 61, 180], 'texto': 'Teste|de som', 'rot': 6},
    {'caixa': [1, 207, 60, 245], 'texto': 'Ver|cenas', 'rot': 6},
    {'caixa': [0, 275, 63, 313], 'texto': 'Persona-|gens', 'rot': 6},
    {'caixa': [10, 331, 62, 348], 'area': [8, 330, 70, 349], 'texto': 'Músicas', 'alinha': 'e'},
    {'caixa': [11, 357, 55, 373], 'area': [8, 356, 70, 374], 'texto': 'Efeitos', 'alinha': 'e'},
    VOLTAR([3, 674, 50, 700])],
'menu/option': [
    {'caixa': [14, 0, 128, 29], 'texto': 'Opções', 'rot': -3},
    {'caixa': [9, 75, 72, 92], 'area': [8, 74, 90, 93], 'texto': 'Músicas', 'alinha': 'e'},
    {'caixa': [9, 101, 80, 117], 'area': [8, 100, 90, 118], 'texto': 'Efeitos', 'alinha': 'e'},
    VOLTAR([9, 457, 48, 473]),
    {'caixa': [7, 490, 122, 506], 'texto': 'Apagar o jogo salvo'}],
'menu/playmemo': [
    {'caixa': [44, 0, 128, 47], 'texto': 'Notas|do jogo', 'rot': -3},
    VOLTAR([9, 137, 48, 153])] + [
    {'caixa': b, 'area': [4, b[1], 122, b[3]], 'texto': 'Nota %02d|%s' % (i + 1, t)} for i, (b, t) in enumerate(zip(CX, NOTAS))],
'menu/story_intro': [
    {'caixa': [46, 0, 128, 47], 'texto': 'Modo|História', 'rot': -3},
    {'caixa': [6, 73, 58, 91], 'texto': 'Pular'},
    {'caixa': [1, 104, 160, 122], 'texto': 'Toque para continuar.'},
    {'caixa': [1, 136, 209, 154], 'area': [1, 133, 252, 157], 'texto': 'Toque para começar o Kira Game.'},
    {'caixa': [9, 178, 102, 193], 'texto': 'Voltar ao título'}],
'menu/tuto2_intro': [
    {'caixa': [1, 8, 160, 26], 'texto': 'Toque para continuar.'}],
}
