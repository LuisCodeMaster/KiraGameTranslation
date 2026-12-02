BOLHA = {'caixa': [18, 13, 46, 26], 'texto': 'OK', 'fonte': 'sans', 'cor': (248, 248, 248, 255), 'contorno': (0, 0, 0, 255)}
DADOS = 'Toque num personagem para ver os dados.'
S = {
'kira_game/l_kira': [
    BOLHA,
    {'caixa': [8, 354, 248, 382], 'texto': 'Arraste até quem você quer investigar.|' + DADOS},
    {'caixa': [8, 395, 248, 408], 'texto': 'Investigar esta pessoa?'},
    {'caixa': [8, 427, 248, 438], 'texto': 'Usar o Death Note?'},
    {'caixa': [8, 450, 248, 478], 'texto': 'Arraste até quem vai ser julgado.|' + DADOS},
    {'caixa': [8, 492, 248, 503], 'texto': 'Escrever este nome?'},
    {'caixa': [8, 526, 248, 562], 'texto': 'Os jogadores estão escolhendo...|Aguarde, por favor.'},
    {'caixa': [8, 585, 88, 599], 'texto': 'Votação'},
    {'caixa': [12, 885, 43, 897], 'texto': 'Sim'},
    {'caixa': [9, 916, 46, 929], 'texto': 'Não'},
    {'caixa': [8, 948, 248, 961], 'texto': 'Toque para continuar.'}],
'kira_game/touhyou': [
    BOLHA,
    {'caixa': [8, 323, 248, 351], 'texto': 'Arraste até quem você quer prender.|' + DADOS},
    {'caixa': [8, 364, 248, 375], 'texto': 'Votar nesta pessoa?'},
    {'caixa': [8, 391, 248, 414], 'texto': 'Resultado da votação'},
    {'caixa': [8, 432, 248, 467], 'texto': 'Os jogadores estão votando...|Aguarde, por favor.'},
    {'caixa': [8, 497, 248, 529], 'texto': 'Empate na votação.|Votem de novo, por favor.'},
    {'caixa': [12, 821, 43, 833], 'texto': 'Sim'},
    {'caixa': [9, 852, 46, 865], 'texto': 'Não'},
    {'caixa': [8, 1025, 248, 1041], 'texto': 'Toque para continuar.'},
    {'caixa': [8, 1327, 248, 1363], 'texto': 'Os jogadores estão escolhendo...|Aguarde, por favor.'}],
'kira_game/playguide': [
    {'caixa': [34, 1, 128, 31], 'texto': 'Guia', 'rot': -3},
    {'caixa': [20, 65, 128, 100], 'texto': 'Tutorial', 'rot': -3},
    {'caixa': [2, 157, 61, 189], 'texto': 'Tutorial', 'rot': 6},
    {'caixa': [1, 221, 62, 256], 'texto': 'Notas do|jogo', 'rot': 6},
    {'caixa': [17, 273, 56, 289], 'area': [14, 272, 60, 290], 'texto': 'Voltar'}],
}
S['menu/playguide'] = S['kira_game/playguide']
