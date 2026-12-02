V = lambda b: {'caixa': b, 'area': [b[0] - 3, b[1] - 1, b[2] + 4, b[3] + 1], 'texto': 'Voltar'}
ROT = -3
NOMES_R = ['Poder de fala|inicial', 'Turnos por|rodada', 'Voto|mínimo', 'Mensagens|de dica']
ROTULOS = lambda faixas: [{'caixa': [4, a, 100, b], 'folga': 0, 'area': [5, a, 100, b], 'texto': t, 'alinha': 'e',
                           'tam': 12, 'fundo_claro': 1, 'cor': (48, 40, 40, 255)} for (a, b), t in zip(faixas, NOMES_R)]
S = {
'menu/single': [
    {'caixa': [54, 0, 127, 45], 'texto': 'Modo|Solo', 'rot': ROT},
    {'caixa': [2, 79, 76, 128], 'texto': 'Indisponível', 'rot': -28, 'margem': 0, 'so_cor': 1, 'cor': (248, 248, 248, 255), 'fundo': (232, 24, 32, 255)},
    {'caixa': [0, 148, 61, 189], 'texto': 'Continuar|o jogo', 'rot': 6},
    {'caixa': [11, 213, 58, 248], 'area': [3, 210, 62, 250], 'texto': 'Novo|jogo', 'rot': 6},
    {'caixa': [22, 262, 128, 307], 'area': [22, 262, 122, 307], 'texto': 'Escolha de|personagem', 'rot': ROT},
    {'caixa': [52, 328, 128, 371], 'area': [40, 326, 122, 372], 'texto': 'Escolha|de papel', 'rot': ROT},
    {'caixa': [23, 520, 128, 565], 'texto': 'Escolha dos|investigadores', 'rot': ROT},
    {'caixa': [53, 585, 128, 626], 'area': [40, 583, 128, 627], 'texto': 'Escolha|de regras', 'rot': ROT},
    V([9, 874, 48, 890]),
    {'caixa': [12, 907, 70, 923], 'texto': 'Aleatório'}] + ROTULOS([(964, 990), (996, 1022), (1029, 1054), (1061, 1086)]) + [
    {'caixa': [2, 1169, 32, 1201], 'texto': 'Sim|Não'},
    {'caixa': [6, 1369, 33, 1385], 'texto': 'Sim'},
    {'caixa': [5, 1401, 35, 1417], 'texto': 'Não'}],
'menu/vsmode': [
    {'caixa': [17, 0, 128, 35], 'texto': 'Modo VS', 'rot': ROT},
    {'caixa': [9, 77, 60, 116], 'area': [3, 74, 63, 118], 'texto': 'Criar|partida', 'rot': 6},
    {'caixa': [2, 141, 61, 181], 'texto': 'Entrar na|partida', 'rot': 6},
    {'caixa': [12, 192, 128, 247], 'area': [20, 192, 126, 247], 'texto': 'Criando|a partida', 'fundo_claro': 1, 'cor': (48, 40, 40, 255), 'rot': ROT},
    {'caixa': [12, 255, 128, 314], 'texto': 'Confirmar|jogadores', 'fundo_claro': 1, 'cor': (48, 40, 40, 255), 'rot': ROT},
    {'caixa': [9, 356, 32, 367], 'area': [8, 355, 50, 368], 'texto': 'Anfitrião', 'alinha': 'e'},
    {'caixa': [3, 380, 38, 391], 'area': [2, 379, 46, 392], 'texto': 'Jogador', 'alinha': 'e'},
    {'caixa': [10, 402, 72, 418], 'texto': 'Começar'},
    {'caixa': [10, 434, 71, 451], 'texto': 'Desconectar'},
    V([9, 465, 48, 481]),
    {'caixa': [12, 559, 128, 618], 'texto': 'Entrando|na partida', 'fundo_claro': 1, 'cor': (48, 40, 40, 255), 'rot': ROT}],
'menu/vsmode2': [
    V([9, 10, 48, 26]),
    {'caixa': [24, 106, 128, 150], 'texto': 'Escolha|de papel', 'rot': ROT},
    {'caixa': [24, 168, 128, 213], 'texto': 'Escolha de|personagem', 'rot': ROT},
    {'caixa': [12, 371, 70, 387], 'texto': 'Aleatório'}],
'menu/vsmode3': [
    V([9, 10, 48, 26]),
    {'caixa': [56, 106, 128, 150], 'area': [40, 104, 128, 151], 'texto': 'Escolha|de regras', 'rot': ROT},
    {'caixa': [20, 241, 128, 286], 'texto': 'Escolha dos|investigadores', 'rot': ROT}] + ROTULOS([(306, 333), (337, 369), (372, 397), (404, 429)]) + [
    {'caixa': [6, 841, 33, 857], 'texto': 'Sim'},
    {'caixa': [5, 873, 35, 889], 'texto': 'Não'},
    {'caixa': [0, 972, 240, 985], 'texto': 'Poder de fala inicial'},
    {'caixa': [0, 988, 240, 1015], 'texto': 'Define o poder de fala de cada|jogador no começo da partida.'},
    {'caixa': [0, 1020, 240, 1031], 'texto': 'Turnos por rodada'},
    {'caixa': [0, 1043, 240, 1056], 'texto': 'Define quantos turnos tem cada rodada.'},
    {'caixa': [0, 1059, 240, 1070], 'texto': 'Voto mínimo'},
    {'caixa': [0, 1075, 240, 1100], 'texto': 'Desligado: o mais votado|é preso, com qualquer número de votos.'},
    {'caixa': [0, 1107, 240, 1120], 'texto': 'Mensagens de dica'},
    {'caixa': [0, 1122, 240, 1148], 'texto': 'Desligado: as mensagens|de dica não aparecem.'}],
}
