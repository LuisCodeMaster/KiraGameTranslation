# Folhas 2D que tinham ficado em japonês: diálogos Sim/Não, pular história, carimbos FORA, faixa de
# ataque cardíaco, logotipo e a abertura com as regras do Death Note.
BRANCO, PRETO = (248, 248, 248, 255), (0, 0, 0, 255)
BOTAO = dict(apaga_tudo=1, fundo=PRETO, cor=BRANCO, fonte='serif_b')
SIM_NAO = [  # por dentro das molduras da versão em inglês
    dict(BOTAO, caixa=[8, 199, 47, 219], texto='Sim', tam=14),
    dict(BOTAO, caixa=[15, 230, 56, 251], texto='Não', tam=14),
    dict(BOTAO, caixa=[7, 263, 57, 283], texto='Cancelar'),
]
FORA = lambda y: {'caixa': [1, y, 31, y + 49], 'texto': 'F|O|R|A', 'fonte': 'serif_b'}

S = {
    'common/underbg2': [{'caixa': [54, 52, 260, 120], 'texto': 'Ataque cardíaco', 'tam': 26}],
    'common/underbg3': [{'caixa': [95, 0, 196, 192], 'texto': 'F|O|R|A', 'tam': 44}],
    'kira_game/face': [FORA(1152)],
    'menu/tuto_face': [FORA(392), FORA(456)],
    'menu/0_title': [{'caixa': [233, 176, 260, 193], 'texto': 'PT-BR'}],  # o logo fica o do inglês
    'menu/understaff': [],
}

E = {
    'kira_game/information': SIM_NAO,
    'menu/information': SIM_NAO,
    'menu/information2': SIM_NAO + [
        dict(BOTAO, caixa=[14, 393, 112, 412], texto='Pular diálogo'),
        dict(BOTAO, caixa=[14, 425, 112, 443], texto='Próxima lição'),
        dict(BOTAO, caixa=[7, 458, 152, 477], texto='Repetir a explicação'),
    ],
}

# A abertura: as regras em inglês ficam; a tradução em japonês embaixo vira português.
REGRA = dict(apaga_tudo=1, fundo=PRETO, cor=BRANCO, fonte='sans_cond')
J = {
    'opening/op010d': [dict(REGRA, caixa=[25, 110, 229, 142], texto='O humano cujo nome for escrito|neste caderno morrerá.')],
    'opening/op011d': [dict(REGRA, caixa=[18, 116, 46, 140]), dict(REGRA, caixa=[46, 116, 220, 186],
                            texto='Sem o rosto da pessoa em mente|ao escrever, não tem efeito.|Por isso, quem tem o mesmo nome|não é afetado.')],
    'opening/op012d': [dict(REGRA, caixa=[40, 112, 216, 146], texto='Se a causa da morte não for escrita,|a pessoa morre de ataque cardíaco.')],
    'opening/op032d': [dict(REGRA, caixa=[60, 70, 236, 118], texto='Eu sou...', fonte='serif_b', tam=30)],
    'opening/op060d': [dict(caixa=[20, 71, 237, 119], texto='A JUSTIÇA!!', cor=PRETO, fonte='serif_b', tam=34)],
}
