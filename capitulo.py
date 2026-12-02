# -*- coding: utf-8 -*-
r"""Capítulos novos para o Death Note: Kira Game.

Você escreve o capítulo num arquivo de texto (.capitulo) e este programa gera:
  - o roteiro (data/replace/data/data/script/storyNN.bin), no lugar do capítulo escolhido;
  - as falas (data/replace/data/data/scenario/deathnote_tmp.bin, um arquivo de falas que o jogo não usa).
Depois é só gerar a ROM como sempre (Gerar e jogar no painel, ou tool.py repack).

Uso:
    python capitulo.py meu_capitulo.capitulo          gera os arquivos
    python capitulo.py meu_capitulo.capitulo --texto  mostra o roteiro montado (para conferir)
    python capitulo.py --desfazer 8                   apaga o capítulo novo e volta o capítulo 8 original

Precisa da extração da ROM (data/extract), como o resto da ferramenta: o roteiro novo usa as funções de apoio
(esperar toque, abrir balão...) do roteiro original do capítulo 2 da sua ROM.

O formato do .capitulo está explicado no exemplo capitulos/yotsuba.capitulo e em capitulos/LEIA-ME.md.
"""
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kira_script  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
SCRIPT_ORIG = os.path.join(DATA, "extract", "data", "data", "script")
SAIDA_SCRIPT = os.path.join(DATA, "replace", "data", "data", "script")
SAIDA_CENARIO = os.path.join(DATA, "replace", "data", "data", "scenario")
ARQ_FALAS = "deathnote_tmp.bin"
PARTE_ANTES, PARTE_DEPOIS = 9500, 9501

PERSONAGENS = {
    "light": 0, "l": 1, "ryuzaki": 1, "misa": 2, "soichiro": 3, "matsuda": 4, "mogi": 5, "naomi": 6,
    "sayu": 7, "aizawa": 8, "raye": 9, "watari": 10, "higuchi": 11, "namikawa": 12, "ooi": 13,
    "light2": 14, "near": 15, "mello": 16, "mikami": 17, "takada": 18, "ryuk": 19, "rem": 20,
}
SHINIGAMIS = {19, 20}  # falam no balão de shinigami
NO_KIRA_GAME = 18      # ids 0-18 podem jogar o Kira Game
FUNDOS = {
    "caderno": 12, "hotel": 13, "monitores": 14, "quarto": 15, "rua_noite": 16, "rua_dia": 17, "faculdade": 18,
    "reuniao": 19, "parede": 20, "banheiro": 21, "tunel": 22, "carro": 23, "carro_noite": 24, "quadrinho": 25,
    "telas_kira": 26, "revolver": 27, "pulo": 28, "tv_kira": 29, "light_caderno": 30, "misa_tv": 31,
    "l_e_light": 32, "escritorio": 33, "l_sentado": 34, "carro2": 43, "vidro_quebrado": 44, "quarto_rosa": 47,
    "light_sorriso": 48, "beiral": 54, "light_lua": 56, "light_mao": 57, "rem": 58, "rem_sepia": 64,
    "light_sepia": 65, "cidade_noite": 67, "faixa": 68, "nuvens": 69, "floresta": 88,
}
LADOS = {"esquerda": (-48, 1), "direita": (48, 2), "centro": (0, 0)}


class Erro(Exception):
    pass


_GLYPHS = []


def formatar(texto):
    """O texto como vai para o jogo: acentos da fonte PT-BR, quebra de linha pela largura e '<<' centraliza."""
    import game
    from hacktools import common, nitro
    if not _GLYPHS:
        fonte = os.path.join(DATA, "replace", "data", "data", "font", "font.nftr")
        if not os.path.isfile(fonte):
            fonte = fonte.replace("replace", "extract")
        _GLYPHS.append(nitro.readNFTR(fonte).glyphs)
    glyphs = _GLYPHS[0]
    texto = game.mapAccents(texto)
    fim = ""
    if texto.endswith("<1f>"):
        texto, fim = texto[:-4], "<1f>"
    if texto.startswith("<<"):
        t = common.wordwrap(texto[2:], glyphs, game.wordwrapfull, game.detectTextCode)
        texto = common.centerLines("<<" + t.replace("|", "|<<"), glyphs, game.wordwrapfull, game.detectTextCode)
    else:
        texto = common.wordwrap(texto, glyphs, game.wordwrap, game.detectTextCode)
        if texto.count("|") > 2:
            print("  [aviso] fala com mais de 3 linhas (vai ficar cortada):", texto.replace("|", " / "))
    return texto + fim


def personagem(nome, linha):
    k = nome.strip().lower()
    if k.isdigit():
        return int(k)
    if k not in PERSONAGENS:
        raise Erro("linha %d: personagem '%s' não existe. Use: %s" % (linha, nome, ", ".join(sorted(PERSONAGENS))))
    return PERSONAGENS[k]


def numero_ou(nome, tabela, linha, oque):
    k = nome.strip().lower()
    if k.lstrip("-").isdigit():
        return int(k)
    if k not in tabela:
        raise Erro("linha %d: %s '%s' não existe. Use: %s" % (linha, oque, nome, ", ".join(sorted(tabela))))
    return tabela[k]


# ------------------------------------------------------------------ leitura do .capitulo

def ler(caminho):
    cap = {"titulo": "", "substitui": 8, "condicoes": None, "musica_jogo": None,
           "jogo": {}, "antes": [], "depois": []}
    secao = None
    with open(caminho, encoding="utf-8") as f:
        for n, bruta in enumerate(f, 1):
            linha = bruta.rstrip("\n")
            s = linha.strip()
            if not s or s.startswith("#"):
                continue
            m = re.match(r"^\[(.+)\]$", s)
            if m:
                nome = m.group(1).strip().lower()
                if nome not in ("antes", "kira game", "depois"):
                    raise Erro("linha %d: seção [%s] não existe (use [antes], [kira game] e [depois])" % (n, nome))
                secao = nome
                continue
            if secao is None:
                k, _, v = s.partition(":")
                k = k.strip().lower()
                if k not in ("titulo", "substitui", "condicoes"):
                    raise Erro("linha %d: no cabeçalho só vale titulo, substitui e condicoes" % n)
                cap[k] = v.strip() if k == "titulo" else int(v)
            elif secao == "kira game":
                k, _, v = s.partition(":")
                cap["jogo"][k.strip().lower()] = (v.strip(), n)
            else:
                cap[secao].append((s, n))
    if not 1 <= cap["substitui"] <= 12:
        raise Erro("substitui: use um capítulo de 1 a 12 (11 = rota A, 12 = rota B do capítulo 11)")
    if cap["condicoes"] is None:
        cap["condicoes"] = cap["substitui"]
    return cap


# ------------------------------------------------------------------ geração

class Cena:
    """Transforma os comandos de uma cena em instruções do roteiro e falas do arquivo de cenário."""

    def __init__(self, parte):
        self.parte = parte
        self.falas = []   # (quem, texto)
        self.code = []
        self.lado = {}     # personagem -> lado em que aparece (o jogo mostra um retrato por vez)
        self.rosto = {}    # personagem -> (variante, rosto)
        self.atual = None  # quem está na tela
        self.ultimo_lado = "direita"
        self.texto_y = None
        self.texto_aberto = False

    def emit(self, *linhas):
        self.code.extend(linhas)

    def call(self, nome, *args):
        for a in args:
            if a < 0:
                self.emit("push %d" % -a, "neg")
            else:
                self.emit("push %d" % a)
        self.emit("call " + nome, "drop")

    def fala_id(self, quem, texto):
        self.falas.append((quem, texto))
        return self.parte * 1000 + len(self.falas)

    def fecha_texto(self):
        if self.texto_aberto:  # a narração é sobre a tela escurecida, como no jogo
            self.call("wait_tone_in")
            self.texto_aberto = False
            self.texto_y = None

    def entra(self, quem, lado=None, rosto=None, variante=None):
        if lado:
            self.lado[quem] = lado
        elif quem not in self.lado:  # quem chega fica do lado oposto ao de quem falou antes
            self.lado[quem] = "esquerda" if self.ultimo_lado == "direita" else "direita"
        v, r = self.rosto.get(quem, (0, 0))
        if rosto is not None:
            r = rosto
        if variante is not None:
            v = variante
        self.rosto[quem] = (v, r)
        x, _ = LADOS[self.lado[quem]]
        self.call("wait_open_bustup", quem, v, r, x)
        self.atual = quem
        self.ultimo_lado = self.lado[quem]

    def comando(self, s, n):
        m = re.match(r"^(\w+)\s*(pensa)?\s*:\s*(.+)$", s)
        if m and m.group(1).lower() not in ("narra",):
            quem = personagem(m.group(1), n)
            pensa = bool(m.group(2))
            self.fecha_texto()
            if self.atual != quem:
                self.entra(quem)
            tid = self.fala_id(quem, formatar(m.group(3).strip() + "<1f>"))
            if quem in SHINIGAMIS:
                self.call("wait_balloon_death_monologue" if pensa else "wait_balloon_death", tid)
            else:
                _, lado_balao = LADOS[self.lado[quem]]
                self.call("wait_balloon", tid, lado_balao, 2 if pensa else 0)
            return
        p = s.split()
        cmd = p[0].lower().rstrip(":")
        if cmd == "narra":
            texto = s.split(":", 1)[1].strip() if ":" in s else s[len(p[0]):].strip()
            pronto = formatar("<<" + texto + "<1f>")
            tid = self.fala_id(-1, pronto)
            linhas = pronto.count("|") + 1
            if self.texto_y is None or self.texto_y + 15 * linhas > 180:
                if self.texto_aberto:
                    self.call("close_text")
                self.texto_y = 7
                if not self.texto_aberto:
                    self.call("wait_tone_out")
                self.call("wait_text", tid, 8, self.texto_y)
                self.texto_aberto = True
            else:
                self.call("wait_add_text", tid, 8, self.texto_y)
            self.texto_y += 15 * linhas + 10
        elif cmd == "fundo":
            self.fecha_texto()
            self.call("wait_change_bg", numero_ou(p[1], FUNDOS, n, "fundo"))
        elif cmd == "musica":
            self.call("start_bgm", int(p[1]))
        elif cmd == "para_musica":
            self.call("fade_bgm", 1, 0)
        elif cmd == "entra":
            quem = personagem(p[1], n)
            lado, rosto, variante = None, None, None
            i = 2
            while i < len(p):
                w = p[i].lower()
                if w in LADOS:
                    lado = w
                elif w == "rosto":
                    rosto = int(p[i + 1]); i += 1
                elif w == "variante":
                    variante = int(p[i + 1]); i += 1
                else:
                    raise Erro("linha %d: não entendi '%s' (entra NOME [esquerda|direita|centro] [rosto N] [variante N])" % (n, p[i]))
                i += 1
            # Só guarda o lado e o rosto: o retrato aparece quando o personagem falar (um por vez, como no jogo).
            if lado:
                self.lado[quem] = lado
            v, r = self.rosto.get(quem, (0, 0))
            self.rosto[quem] = (variante if variante is not None else v, rosto if rosto is not None else r)
            if self.atual == quem:
                self.atual = None
        elif cmd == "rosto":
            quem = personagem(p[1], n)
            v, _ = self.rosto.get(quem, (0, 0))
            self.rosto[quem] = (v, int(p[2]))
            if self.atual == quem:
                self.call("wait_change_bustup_face", quem, int(p[2]))
        elif cmd == "sai":
            self.fecha_texto()
            self.call("wait_close_bustup")
            self.atual = None
        elif cmd == "escurece":
            self.fecha_texto()
            self.call("wait_tone_out")
        elif cmd == "clareia":
            self.call("wait_tone_in")
        elif cmd == "espera":
            self.call("wait_touch")
        else:
            raise Erro("linha %d: comando '%s' não existe" % (n, p[0]))

    def gerar(self, comandos, fundo_inicial):
        self.call("wait_tone_out_start_bg", fundo_inicial)
        self.call("wait_tone_in")
        for s, n in comandos:
            self.comando(s, n)
        self.fecha_texto()
        self.call("wait_done")
        self.emit("push 0", "ret")


def fundo_inicial(comandos, padrao=13):
    """O primeiro 'fundo' da cena abre com ela (tira o comando da lista)."""
    for i, (s, n) in enumerate(comandos):
        if s.lower().startswith("fundo "):
            return numero_ou(s.split()[1], FUNDOS, n, "fundo"), comandos[:i] + comandos[i + 1:]
        if not s.lower().startswith("musica"):
            break
    return padrao, comandos


def params(cap, parte):
    jogo = cap["jogo"]
    if "jogadores" not in jogo:
        raise Erro("[kira game]: falta 'jogadores: Nome, Nome, ...'")
    nomes, n = jogo["jogadores"]
    ids = [personagem(x, n) for x in nomes.split(",") if x.strip()]
    if not 4 <= len(ids) <= 8:
        raise Erro("linha %d: o Kira Game tem de 4 a 8 jogadores (você pôs %d)" % (n, len(ids)))
    if any(i > NO_KIRA_GAME for i in ids):
        raise Erro("linha %d: Ryuk e Rem não jogam o Kira Game" % n)
    if len(set(ids)) != len(ids):
        raise Erro("linha %d: personagem repetido" % n)
    voce = personagem(jogo["voce"][0], jogo["voce"][1]) if "voce" in jogo else ids[0]
    if voce not in ids:
        raise Erro("[kira game]: 'voce' tem que estar entre os jogadores")
    ids.remove(voce)
    ids.insert(0, voce)

    def papel(chave):
        if chave not in jogo or jogo[chave][0].lower() in ("sorteio", "sorteado", "-1"):
            return -1
        v, ln = jogo[chave]
        if v.lower() == "voce":
            return 0
        c = personagem(v, ln)
        if c not in ids:
            raise Erro("linha %d: %s tem que estar entre os jogadores" % (ln, v))
        return ids.index(c)

    l_slot, kira_slot = papel("l"), papel("kira")
    if l_slot >= 0 and l_slot == kira_slot:
        raise Erro("[kira game]: o L e o Kira não podem ser a mesma pessoa")
    if l_slot < 0 and kira_slot < 0:
        raise Erro("[kira game]: diga quem é o L ou quem é o Kira (o outro pode ser 'sorteio')")
    regra = int(jogo.get("regra", ("0", 0))[0])
    ritmo = int(jogo.get("ritmo", ("12", 0))[0])
    out = []

    def call(nome, *args):
        for a in args:
            out.extend(["push %d" % -a, "neg"] if a < 0 else ["push %d" % a])
        out.extend(["call " + nome, "drop"])

    cond = cap["condicoes"] - 1
    if parte == 0:
        call("set_player_num", len(ids))
        sobra = [c for c in (15, 16, 17, 10, 9, 7, 18, 14, 6, 2) if c not in ids]
        for i in range(8):  # os lugares além dos jogadores levam alguém de fora, como no jogo
            call("set_player_char", i, ids[i] if i < len(ids) else sobra[i - len(ids)])
        call("set_player_role", l_slot, kira_slot, -1)
        call("set_counter", 3, regra)
        call("set_counter", 5, ritmo)
        call("set_counter", 0, cond)
        call("set_counter", 2, 0)
        call("set_counter", 6, 3)
    else:
        call("set_counter", 0, cond)
        call("set_counter", 2, 1)
        call("set_counter", 6, 4)
    out.extend(["push 0", "ret"])
    return out


MAIN = """func main 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
  pushs "{falas}"
  call load_scenario
  drop
  push 2
  call get_counter
  push 0
  eq
  jz 0 @Lb
  call set_part_a_param
  drop
  push 4
  call get_counter
  push 0
  eq
  jz 1 @La
  call part_a
  drop
  push 4
  push 1
  call set_counter
  drop
label La
  push 3
  call system
  drop
  jmp 2 @Lfim
label Lb
  call set_part_b_param
  drop
  push 4
  call get_counter
  push 0
  eq
  jz 3 @Lc
  call part_b
  drop
  push 4
  push 1
  call set_counter
  drop
label Lc
  push 4
  call system
  drop
label Lfim
  push 0
  ret
end_func
"""

ARQUIVOS_CAP = ["story01.bin", "story02.bin", "story03.bin", "story04.bin", "story05.bin", "story06.bin",
                "story07.bin", "story08.bin", "story09.bin", "story10.bin", "story11a.bin", "story11b.bin"]


def roteiro(cap):
    """O texto do roteiro (formato do kira_script.py) e as duas listas de falas."""
    base = os.path.join(SCRIPT_ORIG, "story02.bin")
    if not os.path.isfile(base):
        raise Erro("não achei %s: rode a extração da ROM (tool.py extract) antes" % base)
    tmp = os.path.join(DATA, "capitulo_base.txt")
    kira_script.dis(base, tmp)
    with open(tmp, encoding="utf-8") as f:
        orig = f.read()
    os.remove(tmp)
    # As funções de apoio (wait_*) e as nativas do roteiro original; o resto é nosso.
    apoio = re.findall(r"^func wait_\w+ .*?^end_func\n", orig, re.S | re.M)
    nativas = re.findall(r"^native .*$", orig, re.M)
    antes, depois = Cena(PARTE_ANTES), Cena(PARTE_DEPOIS)
    fa, cmds_a = fundo_inicial(cap["antes"])
    fd, cmds_d = fundo_inicial(cap["depois"])
    antes.gerar(cmds_a, fa)
    depois.gerar(cmds_d, fd)
    corpo = ["# roteiro gerado por capitulo.py: " + cap["titulo"], "", 'string "%s"' % ARQ_FALAS, ""]
    corpo += nativas + [""]
    corpo.append(MAIN.format(falas=ARQ_FALAS))
    zeros = ",".join(["0"] * 26)
    for nome, linhas in (("set_part_b_param", params(cap, 1)), ("set_part_a_param", params(cap, 0)),
                         ("part_b", depois.code), ("part_a", antes.code)):
        corpo.append("func %s %s" % (nome, zeros))
        corpo += ["  " + l for l in linhas]
        corpo.append("end_func\n")
    corpo += apoio
    return "\n".join(corpo), antes.falas, depois.falas


def gravar_falas(caminho, partes):
    """Arquivo de cenário: as partes, as entradas (quem fala, número, -1, ponteiro) e os textos."""
    import game
    from hacktools import common
    with common.Stream(caminho, "wb") as f:
        f.writeUInt(len(partes))
        pos = 4 + 12 * len(partes)
        for num, falas in partes:
            f.writeUInt(len(falas))
            f.writeUInt(num)
            f.writeUInt(pos)
            pos += 16 * len(falas)
        ptrs = []
        for num, falas in partes:
            for i, (quem, _) in enumerate(falas, 1):
                f.writeInt(quem)
                f.writeUInt(i)
                f.writeUInt(0xFFFFFFFF)
                ptrs.append(f.tell())
                f.writeUInt(0)
        k = 0
        for num, falas in partes:
            offs = []
            for quem, texto in falas:  # já formatado (formatar)
                offs.append(f.tell())
                game.writeShiftJIS(f, texto)
            f.writeUInt(0)
            f.writeZero(16 - (f.tell() % 16))
            for o in offs:
                p = f.tell()
                f.writeUInt(o)
                f.seek(ptrs[k])
                f.writeUInt(p)
                f.seek(p + 4)
                k += 1
        f.writeZero(16 - (f.tell() % 16))


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--desfazer" in sys.argv:
        n = int(a[0]) if a else 0
        for c in ([os.path.join(SAIDA_SCRIPT, ARQUIVOS_CAP[n - 1])] if 1 <= n <= 12 else []) + [os.path.join(SAIDA_CENARIO, ARQ_FALAS)]:
            if os.path.isfile(c):
                os.remove(c)
                print("apagado", os.path.relpath(c, BASE))
        print("Pronto: gere a ROM de novo e o capítulo original volta.")
        return
    if len(a) != 1:
        sys.exit(__doc__)
    try:
        cap = ler(a[0])
        txt, falas_a, falas_d = roteiro(cap)
    except Erro as e:
        sys.exit("[ERRO] " + str(e))
    if "--texto" in sys.argv:
        print(txt)
        return
    os.makedirs(SAIDA_SCRIPT, exist_ok=True)
    os.makedirs(SAIDA_CENARIO, exist_ok=True)
    tmp = os.path.join(DATA, "capitulo_gerado.txt")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(txt)
    destino = os.path.join(SAIDA_SCRIPT, ARQUIVOS_CAP[cap["substitui"] - 1])
    kira_script.asm(tmp, destino)
    gravar_falas(os.path.join(SAIDA_CENARIO, ARQ_FALAS), [(PARTE_ANTES, falas_a), (PARTE_DEPOIS, falas_d)])
    print("Capítulo '%s': %d falas antes, %d depois." % (cap["titulo"], len(falas_a), len(falas_d)))
    print("  roteiro ->", os.path.relpath(destino, BASE), "(no lugar do capítulo %d)" % cap["substitui"])
    print("  falas   ->", os.path.relpath(os.path.join(SAIDA_CENARIO, ARQ_FALAS), BASE))
    print("Agora gere a ROM (Gerar e jogar). Para desfazer: python capitulo.py --desfazer %d" % cap["substitui"])


if __name__ == "__main__":
    main()
