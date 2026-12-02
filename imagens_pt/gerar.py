# -*- coding: utf-8 -*-
"""Gera a skin "traducao_pt": as imagens do jogo com o texto em português.

Uso:  python imagens_pt/gerar.py [PASTA_DATA] [--so NOME]

- Imagens 2D (out_IMG): parte da versão em inglês da AGT (data/en_IMG), apaga o texto onde ela difere do japonês
  e escreve o português com as cores do original. Precisa da referência em inglês (opção 'ingles' do painel).
- Texturas 3D (out_NSBMD): parte do japonês, apaga a tinta escura dentro de cada caixa e escreve o português.

Cada arquivo em imagens_pt/spec diz, para cada imagem, as caixas e o texto. O resultado vai para
skins/traducao_pt/IMG e skins/traducao_pt/NSBMD; ligue a skin no painel. Imagens que você editar à mão
continuam vencendo (o painel põe as suas por cima das skins).
"""
import importlib.util
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import redesenha  # noqa: E402

# Folhas que a AGT reorganizou no inglês: precisam da base (NCER/NCGR) do inglês para caber o texto novo.
FOLHAS_LAYOUT_EN = {"kira_game/fukidasi", "menu/single2", "menu/story_restart", "menu/tuto_game"}


def carregar(arq):
    spec = importlib.util.spec_from_file_location(os.path.basename(arq)[:-3], arq)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    so = sys.argv[sys.argv.index("--so") + 1] if "--so" in sys.argv else None
    data = args[0] if args else os.path.join(AQUI, "..", "data")
    jp_img, en_img = os.path.join(data, "out_IMG") + "/", os.path.join(data, "en_IMG") + "/"
    jp_3d = os.path.join(data, "out_NSBMD")
    saida = os.path.join(AQUI, "..", "skins", "traducao_pt")
    n = 0
    mods = [carregar(os.path.join(AQUI, "spec", a)) for a in sorted(os.listdir(os.path.join(AQUI, "spec"))) if a.endswith(".py")]
    for m in mods:
        if hasattr(m, "S"):  # imagens 2D
            if not os.path.isdir(en_img):
                print("  [pulei] falta a referência em inglês (%s)" % en_img)
                continue
            for nome, itens in m.S.items():
                if so and so not in nome:
                    continue
                destino = os.path.join(saida, "IMG", nome + ".png")
                os.makedirs(os.path.dirname(destino), exist_ok=True)
                redesenha.gera(nome, [dict(i) for i in itens], jp_img, en_img, destino)
                n += 1
        for attr, base in (("J", jp_img), ("E", en_img)):  # 2D sobre a imagem japonesa / inglesa, sem comparar as duas
            if not hasattr(m, attr):
                continue
            for nome, itens in getattr(m, attr).items():
                if so and so not in nome:
                    continue
                destino = os.path.join(saida, "IMG", nome + ".png")
                os.makedirs(os.path.dirname(destino), exist_ok=True)
                redesenha.gera_jp(base + nome + ".png", [dict(i) for i in itens], destino)
                n += 1
        if hasattr(m, "TEXTURAS"):  # texturas 3D
            for rel, itens in m.TEXTURAS():
                if so and so not in rel:
                    continue
                destino = os.path.join(saida, "NSBMD", rel)
                os.makedirs(os.path.dirname(destino), exist_ok=True)
                redesenha.gera_jp(os.path.join(jp_3d, rel), itens, destino)
                n += 1
    # depois: folhas no layout do inglês (podem colar pedaços das imagens já geradas acima)
    for m in mods:
        for nome, itens in getattr(m, "EN", {}).items():
            if so and so not in nome:
                continue
            if not os.path.isdir(en_img):
                continue
            destino = os.path.join(saida, "IMG", nome + ".png")
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            its = []
            for i in itens:
                i = dict(i)
                if "copia" in i:
                    arq_, cx, pos = i["copia"]
                    i["copia"] = (arq_.replace("{SKIN}", saida), cx, pos)
                its.append(i)
            redesenha.gera_en(en_img + nome + ".png", its, destino)
            n += 1
    # folhas que só cabem com o layout do inglês: o painel copia a base (NCER/NCGR) do inglês para elas
    import json
    os.makedirs(saida, exist_ok=True)
    with open(os.path.join(saida, "base_en.json"), "w", encoding="utf-8") as f:
        json.dump(sorted(n + ".png" for n in FOLHAS_LAYOUT_EN), f, indent=1)
    print("  %d imagens geradas em %s" % (n, os.path.normpath(saida)))


if __name__ == "__main__":
    main()
