# Troca o texto das imagens pelo português: parte da versão inglesa, apaga o texto (preenchendo com o fundo
# vizinho) e desenha o texto novo com as cores do original.
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
FONTES = {'serif': '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',
          'serif_b': '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',
          'serif_cond': '/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Bold.ttf',
          'sans': '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
          'mincho': '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'}

def cor_dist(a, b):
    if (a[3] == 0) != (b[3] == 0): return 999  # transparente contra opaco
    if a[3] == 0: return 0
    return int(np.abs(np.array(a[:3]) - np.array(b[:3])).sum())

def cores(en, jp, box):
    x0, y0, x1, y1 = box
    E = en[y0:y1, x0:x1]; J = jp[y0:y1, x0:x1]
    mud = np.abs(E - J).sum(2) > 0
    fixo = ~mud
    # fundo: a cor mais comum na borda da caixa
    borda = np.concatenate([E[0], E[-1], E[:, 0], E[:, -1]])
    vals, cnt = np.unique(borda.reshape(-1, 4), axis=0, return_counts=True)
    fundo = tuple(vals[cnt.argmax()])
    tx = E[mud]
    tx = tx[[cor_dist(c, fundo) > 60 and c[3] > 0 for c in tx]] if len(tx) else tx
    if len(tx) == 0: return fundo, (0, 0, 0, 255), None
    v, c = np.unique(tx, axis=0, return_counts=True)
    ordem = c.argsort()[::-1]
    texto = tuple(v[ordem[0]])
    # a cor do texto: a mais forte (mais longe do fundo) entre as mais comuns, não o meio-tom da suavização
    cand = [tuple(v[k]) for k in ordem[:6] if c[k] > 0.15 * c[ordem[0]]]
    texto = max(cand, key=lambda q: cor_dist(q, fundo))
    return fundo, texto, None

def fundo_de(E):
    borda = np.concatenate([E[0], E[-1], E[:, 0], E[:, -1]])
    v, c = np.unique(borda.reshape(-1, 4), axis=0, return_counts=True)
    return tuple(v[c.argmax()])

def apaga(img, en, jp, box, cor_txt, cor_cont, fundo=None, so_cor=False, forca_plano=False):
    x0, y0, x1, y1 = box
    E = en[y0:y1, x0:x1]; J = jp[y0:y1, x0:x1]
    texto = np.abs(E - J).sum(2) > 0
    fundo = fundo if fundo is not None else fundo_de(E)
    if so_cor:  # apaga só o que tem a cor do texto (o desenho em volta fica)
        texto = np.abs(E - np.array(cor_txt)).sum(2) < 150
        reg = img[y0:y1, x0:x1]; reg[ndimage.binary_dilation(texto, iterations=1)] = fundo
        return
    for c in (cor_txt, cor_cont):
        if c is not None and cor_dist(c, fundo) > 60:
            texto |= (np.abs(E - np.array(c)).sum(2) < 40)
    if fundo[3] == 0:  # fundo transparente: tudo o que é opaco na caixa é texto
        texto |= E[..., 3] > 0
    texto = ndimage.binary_dilation(texto, iterations=1)
    texto[[0, -1], :] &= False; texto[:, [0, -1]] &= False
    if texto.all(): return
    fixo = E[~texto].reshape(-1, 4)
    v, c = np.unique(fixo, axis=0, return_counts=True)
    if forca_plano == 'claro':  # preenche com o pixel claro mais próximo (papel), mantendo as manchas de tinta
        fonte = ~texto & (E[..., :3].sum(2) > 600) & (E[..., 3] > 0)
        if fonte.any():
            _, (iy, ix) = ndimage.distance_transform_edt(~fonte, return_indices=True)
            reg = img[y0:y1, x0:x1]; reg[texto] = E[iy, ix][texto]
            return
    if forca_plano:
        reg = img[y0:y1, x0:x1]; reg[texto] = fundo
        return
    if len(c) and c.max() > 0.7 * len(fixo):
        reg = img[y0:y1, x0:x1]; reg[texto] = v[c.argmax()]
        return
    _, (iy, ix) = ndimage.distance_transform_edt(texto, return_indices=True)
    img[y0:y1, x0:x1] = E[iy, ix]

def escreve(img, box, texto, cor, cont, fonte='serif', alinha='c', tam=None, margem=1, rot=0):
    x0, y0, x1, y1 = box
    linhas = texto.split('|')
    w, h = x1 - x0 - 2 * margem, y1 - y0 - 2 * margem
    s = tam or max(7, int(h / len(linhas) * 1.4))
    while True:
        f = ImageFont.truetype(FONTES[fonte], s)
        lw = [f.getbbox(l) for l in linhas]
        larg = max(b[2] - b[0] for b in lw); alt = f.getbbox('Hg')[3] - f.getbbox('Hg')[1]
        tot = alt * len(linhas) + (len(linhas) - 1)
        if (larg <= w and tot <= h) or s <= 7: break
        s -= 1
    camada = Image.new('L', (x1 - x0 + 8, y1 - y0 + 8), 0)
    d = ImageDraw.Draw(camada)
    sw = 1 if cont is not None else 0
    topo = 4 + margem + (h - tot) // 2
    mask_c = Image.new('L', camada.size, 0); dc = ImageDraw.Draw(mask_c); dc.fontmode = '1'
    for i, l in enumerate(linhas):
        b = f.getbbox(l); lx = b[2] - b[0]
        x = 4 + margem + {'c': (w - lx) // 2, 'e': 0, 'd': w - lx}[alinha] - b[0]
        y = topo + i * (alt + 1) - f.getbbox('Hg')[1]
        d.text((x, y), l, font=f, fill=255)
        if sw: dc.text((x, y), l, font=f, fill=255, stroke_width=1, stroke_fill=255)
    if rot:
        camada = camada.rotate(rot, resample=Image.NEAREST); mask_c = mask_c.rotate(rot, resample=Image.NEAREST)
    A = np.array(camada)[4:-4, 4:-4] / 255.0; C = np.array(mask_c)[4:-4, 4:-4] > 127
    reg = img[y0:y1, x0:x1]
    if sw: reg[C & (A < 0.5)] = cont
    a = A[..., None]
    mist = (reg[..., :3] * (1 - a) + np.array(cor[:3]) * a).astype(int)
    on = A > 0.2
    reg[on, :3] = mist[on]; reg[on, 3] = 255

def gera(nome, itens, jp_dir, en_dir, saida):
    jp = np.array(Image.open(jp_dir + nome + '.png').convert('RGBA')).astype(int)
    en = np.array(Image.open(en_dir + nome + '.png').convert('RGBA')).astype(int)
    img = en.copy()
    H, W = en.shape[:2]
    for it in itens:
        x0, y0, x1, y1 = it['caixa']
        folga = it.get('folga', 2)
        box = [max(0, x0 - folga), max(0, y0 - folga), min(W, x1 + folga), min(H, y1 + folga)]
        if 'area' not in it:
            it = dict(it, area=[x0, max(0, y0 - 3), x1, min(H, y1 + 3)])
        fundo, ct, cc = cores(en, jp, it['caixa'])
        if it.get('fundo_claro'):
            x0_, y0_, x1_, y1_ = it['caixa']; E_ = en[y0_:y1_, x0_:x1_].reshape(-1, 4)
            E_ = E_[(E_[:, :3].sum(1) > 600) & (E_[:, 3] > 0)]
            v_, c_ = np.unique(E_, axis=0, return_counts=True); fundo = tuple(v_[c_.argmax()])
        fundo = tuple(it.get('fundo', fundo))
        if it.get('contorno_auto'):  # texto claro com contorno: contorno = cor mais comum, miolo = a mais clara
            x0, y0, x1, y1 = box
            E = en[y0:y1, x0:x1].reshape(-1, 4); E = E[[cor_dist(c, fundo) > 60 for c in E]]
            v, c = np.unique(E, axis=0, return_counts=True); o = c.argsort()[::-1]
            ct = tuple(v[o[0]]); cc = max((tuple(v[k]) for k in o[:6]), key=lambda q: sum(q[:3]))
        ct = tuple(it.get('cor', ct)); cc = it.get('contorno', cc)
        apaga(img, en, jp, box, ct, cc, fundo, it.get('so_cor', False), ('claro' if it.get('fundo_claro') else bool(it.get('plano'))))
        if it.get('texto'):
            escreve(img, it.get('area', box), it['texto'], ct, cc, it.get('fonte', 'serif_b'), it.get('alinha', 'c'),
                    it.get('tam'), margem=it.get('margem', 3 if it.get('rot') else 1), rot=it.get('rot', 0))
    Image.fromarray(img.astype(np.uint8), 'RGBA').save(saida)


def tinta(E, limiar=300, max_area=0.35):
    """Pixels de tinta (texto escuro sobre papel claro), sem as molduras: componentes que tocam a borda
    da caixa ou grandes demais ficam de fora."""
    m = (E[..., :3].sum(2) < limiar) & (E[..., 3] > 0)
    lab, n = ndimage.label(ndimage.binary_dilation(m, iterations=1))
    if n == 0: return m
    keep = np.zeros(n + 1, bool)
    h, w = m.shape
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        ys, xs = sl
        hh, ww = ys.stop - ys.start, xs.stop - xs.start
        borda = ys.start == 0 or xs.start == 0 or ys.stop == h or xs.stop == w
        # moldura: grande, ou encostada na borda e comprida (traço de moldura), nunca uma letra
        dens = (m[ys, xs]).mean()
        # moldura: mancha preta densa encostada na borda da caixa; texto (mesmo uma linha inteira) passa
        keep[i] = not (borda and dens > 0.45 and hh * ww > 120)
    return m & keep[lab]


def gera_jp(origem, itens, saida):
    img = np.array(Image.open(origem).convert('RGBA')).astype(int)
    H, W = img.shape[:2]
    for it in itens:
        x0, y0, x1, y1 = it['caixa']
        E = img[y0:y1, x0:x1].copy()
        m = tinta(E, it.get('limiar', 300))
        if it.get('apaga_tudo'): m = E[..., 3] >= 0
        if m.any():
            px = E[m]; lum = px[:, :3].sum(1); escuro = px[lum <= np.percentile(lum, 30)]
            cor_auto = tuple(np.median(escuro, axis=0).astype(int))
        else:
            cor_auto = (40, 32, 32, 255)
        cor = tuple(it.get('cor', cor_auto))
        if m.any() and not m.all():
            mm = ndimage.binary_dilation(m, iterations=it.get('dilata', 2))
            fonte = ~mm & (E[..., :3].sum(2) >= it.get('limiar', 300))
            if fonte.any():
                _, (iy, ix) = ndimage.distance_transform_edt(~fonte, return_indices=True)
                reg = img[y0:y1, x0:x1]; reg[mm] = E[iy, ix][mm]
        if it.get('texto'):
            escreve(img, it.get('area', [x0, y0, x1, y1]), it['texto'], cor, it.get('contorno'),
                    it.get('fonte', 'serif_b'), it.get('alinha', 'c'), it.get('tam'), margem=it.get('margem', 1),
                    rot=it.get('rot', 0))
    Image.fromarray(img.astype(np.uint8), 'RGBA').save(saida)
