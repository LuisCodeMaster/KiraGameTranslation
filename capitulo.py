# -*- coding: utf-8 -*-
r"""Capítulos novos para o Death Note: Kira Game.

Você escreve o capítulo num arquivo de texto (.capitulo) e liga ele. Cada capítulo ligado entra no lugar de um
capítulo do jogo (substitui: N); dá para ligar vários, cada um num lugar. O programa gera:
  - o roteiro de cada um (data/replace/data/data/script/storyNN.bin);
  - as falas de todos juntos (data/replace/data/data/scenario/deathnote_tmp.bin, um arquivo que o jogo não usa).
O painel roda o "gerar" sozinho antes de cada Gerar ROM.

Uso:
    python capitulo.py ativar capitulos/yotsuba.capitulo     liga o capítulo (e gera)
    python capitulo.py desativar capitulos/yotsuba.capitulo  desliga (o capítulo original volta)
    python capitulo.py gerar                                  gera de novo todos os ligados
    python capitulo.py lista                                  mostra os capítulos e quais estão ligados
    python capitulo.py texto capitulos/yotsuba.capitulo      mostra o roteiro montado (para conferir)

Precisa da extração da ROM (data/extract): o roteiro novo usa as funções de apoio (esperar toque, abrir balão...)
do roteiro original do capítulo 2 da sua ROM. O formato está em capitulos/LEIA-ME.md.
"""
import json
import os
import shutil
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
PARTE_BASE = 9500  # partes das falas: 9500 + 4 * ordem: antes, depois, vitória, derrota
SECOES = ("antes", "kira game", "depois", "vitoria", "derrota")
ATIVOS = os.path.join(BASE, "capitulos", "ativos.json")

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
# O cartão de condições (model/bg/reqNNa) e o bônus vêm do capítulo de "condicoes" (o 1º Kira Game dele).
CONDICOES = {
    1: ("Kira", "vencer em até 3 turnos"),
    2: ("L", "vencer com a dúvida do Matsuda em 0"),
    3: ("Kira", "julgar o L na 1ª parte Kira"),
    4: ("L", "prender o Kira na 1ª votação"),
    5: ("L", "vencer com a confiança do Aizawa e do Matsuda em 100"),
    6: ("L", "vencer com a confiança do Mogi e do Soichiro em 100"),
    7: ("Kira", "ser preso até a 3ª votação (o objetivo é se fazer prender)"),
    8: ("L", "vencer com a sua dúvida em 0"),
    9: ("L", "vencer com a confiança do Higuchi, Namikawa e Ooi acima de 50"),
    10: ("Kira", "vencer com a confiança de todos acima de 50"),
    11: ("L", "prender o adorador do Kira"),
    12: ("L", "vencer sem o adorador do Kira ser preso"),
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
           "jogo": {}, "antes": [], "depois": [], "vitoria": [], "derrota": []}
    secao = None
    with open(caminho, encoding="utf-8") as f:
        for n, bruta in enumerate(f, 1):
            linha = bruta.rstrip("\n")
            s = linha.strip()
            if not s or s.startswith("#"):
                continue
            m = re.match(r"^\[(.+)\]$", s)
            if m:
                nome = m.group(1).strip().lower().replace("ó", "o")
                nome = {"se vencer": "vitoria", "se perder": "derrota"}.get(nome, nome)
                if nome not in SECOES:
                    raise Erro("linha %d: seção [%s] não existe (use [antes], [kira game], [depois], [vitoria] "
                               "e [derrota])" % (n, nome))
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


def rota(cap):
    """O capítulo tem cenas diferentes para vitória e derrota."""
    return bool(cap["vitoria"] or cap["derrota"])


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

    l_slot, kira_slot, seg_slot = papel("l"), papel("kira"), papel("seguidor")
    papel_card = CONDICOES.get(cap["condicoes"], ("", ""))[0]
    if parte == 0 and ((papel_card == "L" and l_slot != 0) or (papel_card == "Kira" and kira_slot != 0)):
        print("  [aviso] o cartão do capítulo %d manda vencer como %s, mas você não é o %s neste capítulo. "
              "Escolha outro 'condicoes' (veja capitulos/LEIA-ME.md)." % (cap["condicoes"], papel_card, papel_card))
    if l_slot >= 0 and l_slot == kira_slot:
        raise Erro("[kira game]: o L e o Kira não podem ser a mesma pessoa")
    if seg_slot >= 0 and seg_slot in (l_slot, kira_slot):
        raise Erro("[kira game]: o seguidor do Kira não pode ser o L nem o próprio Kira")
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
        call("set_player_role", l_slot, kira_slot, seg_slot)
        call("set_counter", 3, regra)
        call("set_counter", 5, ritmo)
        call("set_counter", 0, cond)
        call("set_counter", 2, 0)
        call("set_counter", 6, 3)
        # Rota por resultado (bin_patch.asm): com o contador 14 ligado, perder não pede para tentar de novo;
        # a história segue e o contador 15 diz como foi (0 vitória, 1 ou 2 derrota).
        call("set_counter", 14, 1 if rota(cap) else 0)
        call("set_counter", 15, 0)
        # O roteiro deste lugar, mesmo com o cartão de outro capítulo no contador 0 (bin_patch.asm).
        call("set_counter", 13, cap["substitui"])
    else:
        # Depois do Kira Game o cartão já passou: o contador 0 volta ao lugar do capítulo, para o fim do
        # capítulo (marcar como jogado, liberar personagens) ser o deste lugar.
        call("set_counter", 0, cap["substitui"] - 1)
        call("set_counter", 2, 1)
        call("set_counter", 6, 4)
        call("set_counter", 14, 0)
        call("set_counter", 13, cap["substitui"])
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


def roteiro(cap, parte=PARTE_BASE):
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
    cenas = {}
    for k, nome in enumerate(("antes", "depois", "vitoria", "derrota")):
        if nome == "antes" or cap[nome] or (nome == "depois" and not rota(cap)):
            c = Cena(parte + k)
            f0, cmds = fundo_inicial(cap[nome])
            c.gerar(cmds, f0)
            cenas[nome] = c
    if rota(cap):  # a parte B: [depois] (se tiver) e, pelo contador 15, [vitoria] ou [derrota]
        b = []
        if "depois" in cenas:
            b += ["call part_depois", "drop"]
        b += ["push 15", "call get_counter", "push 0", "eq", "jz 0 @Lrota_perdeu"]
        b += ["call part_vitoria", "drop"] if "vitoria" in cenas else []
        b += ["jmp 1 @Lrota_fim", "label Lrota_perdeu"]
        b += ["call part_derrota", "drop"] if "derrota" in cenas else []
        b += ["label Lrota_fim", "push 0", "ret"]
    else:
        b = cenas["depois"].code
    corpo = ["# roteiro gerado por capitulo.py: " + cap["titulo"], "", 'string "%s"' % ARQ_FALAS, ""]
    corpo += nativas + [""]
    corpo.append(MAIN.format(falas=ARQ_FALAS))
    zeros = ",".join(["0"] * 26)
    funcs = [("set_part_b_param", params(cap, 1)), ("set_part_a_param", params(cap, 0)), ("part_b", b),
             ("part_a", cenas["antes"].code)]
    if rota(cap):
        funcs += [("part_" + nome, cenas[nome].code) for nome in ("depois", "vitoria", "derrota") if nome in cenas]
    for nome, linhas in funcs:
        corpo.append("func %s %s" % (nome, zeros))
        corpo += ["  " + l for l in linhas]
        corpo.append("end_func\n")
    corpo += apoio
    falas = [(parte + k, cenas[nome].falas if nome in cenas else [])
             for k, nome in enumerate(("antes", "depois", "vitoria", "derrota"))]
    return "\n".join(corpo), falas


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


def carregar_ativos():
    if os.path.isfile(ATIVOS):
        with open(ATIVOS, encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar_ativos(lista):
    os.makedirs(os.path.dirname(ATIVOS), exist_ok=True)
    with open(ATIVOS, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=2, ensure_ascii=False)


def rel(c):
    return os.path.relpath(os.path.abspath(c), BASE).replace("\\", "/")


def gerar_todos(silencioso=False):
    """Gera os roteiros e o arquivo de falas de todos os capítulos ligados. Devolve False se algum tem erro."""
    ativos = carregar_ativos()
    falas_arq = os.path.join(SAIDA_CENARIO, ARQ_FALAS)
    # Apaga o que foi gerado antes (lugares que não estão mais ligados voltam ao original).
    marca = os.path.join(SAIDA_SCRIPT, "capitulos_gerados.json")
    if os.path.isfile(marca):
        with open(marca, encoding="utf-8") as f:
            for nome in json.load(f):
                c = os.path.join(SAIDA_SCRIPT, nome)
                if os.path.isfile(c):
                    os.remove(c)
        os.remove(marca)
    if os.path.isfile(falas_arq):
        os.remove(falas_arq)
    # A pasta repack/ da ferramenta guarda o que foi copiado em gerações antigas: um capítulo desligado ficava lá
    # e entrava na ROM. Volta os roteiros e falas de lá ao original (os ajustes de texto centralizado do jogo,
    # game.scripttweaks, são aplicados de novo pelo repack logo depois).
    for sub, padrao in (("script", "story"), ("scenario", "deathnote_tmp")):
        rep = os.path.join(DATA, "repack", "data", "data", sub)
        ori = os.path.join(DATA, "extract", "data", "data", sub)
        if not os.path.isdir(rep):
            continue
        for nome in os.listdir(rep):
            if not nome.startswith(padrao):
                continue
            original = os.path.join(ori, nome)
            if os.path.isfile(original):
                shutil.copyfile(original, os.path.join(rep, nome))
            else:
                os.remove(os.path.join(rep, nome))
    if not ativos:
        if not silencioso:
            print("Nenhum capítulo novo ligado: os capítulos do jogo ficam como são.")
        return True
    os.makedirs(SAIDA_SCRIPT, exist_ok=True)
    os.makedirs(SAIDA_CENARIO, exist_ok=True)
    partes, gerados, lugares = [], [], {}
    for k, arq in enumerate(ativos):
        caminho = os.path.join(BASE, arq)
        try:
            cap = ler(caminho)
            if cap["substitui"] in lugares:
                raise Erro("o capítulo %d já é ocupado por %s" % (cap["substitui"], lugares[cap["substitui"]]))
            lugares[cap["substitui"]] = arq
            txt, falas = roteiro(cap, PARTE_BASE + 4 * k)
        except Erro as e:
            print("[ERRO] %s: %s" % (arq, e))
            return False
        except OSError as e:
            print("[ERRO] %s: %s" % (arq, e))
            return False
        tmp = os.path.join(DATA, "capitulo_gerado.txt")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(txt)
        nome = ARQUIVOS_CAP[cap["substitui"] - 1]
        kira_script.asm(tmp, os.path.join(SAIDA_SCRIPT, nome))
        gerados.append(nome)
        partes += [(num, fl) for num, fl in falas if fl]
        extra = ", com rota por resultado" if rota(cap) else ""
        print("  [capítulo] %s -> capítulo %d (%d falas%s)" % (cap["titulo"] or arq, cap["substitui"],
                                                             sum(len(fl) for _, fl in falas), extra))
    gravar_falas(falas_arq, partes)
    with open(marca, "w", encoding="utf-8") as f:
        json.dump(gerados, f)
    return True


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd = a[0]
    if cmd.endswith(".capitulo"):  # atalho: capitulo.py arquivo = ativar
        cmd, a = "ativar", ["ativar"] + a
    if cmd in ("ativar", "desativar", "texto") and len(a) != 2:
        sys.exit(__doc__)
    if cmd == "texto":
        try:
            print(roteiro(ler(a[1]))[0])
        except Erro as e:
            sys.exit("[ERRO] " + str(e))
        return
    if cmd == "ativar":
        try:
            ler(a[1])
        except Erro as e:
            sys.exit("[ERRO] " + str(e))
        ativos = [x for x in carregar_ativos() if x != rel(a[1])] + [rel(a[1])]
        salvar_ativos(ativos)
    elif cmd == "desativar":
        salvar_ativos([x for x in carregar_ativos() if x != rel(a[1])])
    elif cmd == "lista":
        ativos = carregar_ativos()
        pasta = os.path.join(BASE, "capitulos")
        for n in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else []:
            if n.endswith(".capitulo"):
                r = rel(os.path.join(pasta, n))
                try:
                    c = ler(os.path.join(pasta, n))
                    info = "%s (no lugar do capítulo %d)" % (c["titulo"], c["substitui"])
                except Erro as e:
                    info = "[ERRO] " + str(e)
                print("%s %s: %s" % ("[ligado]   " if r in ativos else "[desligado]", n, info))
        return
    elif cmd != "gerar":
        sys.exit(__doc__)
    if not gerar_todos():
        sys.exit(1)
    print("Pronto. Gere a ROM (Gerar e jogar) para ver no jogo.")


if __name__ == "__main__":
    main()
