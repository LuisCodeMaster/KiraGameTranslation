# Acha as áreas de texto (onde a versão japonesa e a inglesa diferem) e desenha caixas numeradas para revisão.
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
import os
DATA = os.environ.get('KIRA_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'))
JP, EN = os.path.join(DATA, 'out_IMG') + '/', os.path.join(DATA, 'en_IMG') + '/'

def caixas(nome, junta=4):
    a = np.array(Image.open(JP + nome + '.png').convert('RGBA')).astype(int)
    b = np.array(Image.open(EN + nome + '.png').convert('RGBA')).astype(int)
    m = (np.abs(a - b).sum(2) > 0)
    m[:16, -40:] = False  # paleta desenhada no canto
    d = ndimage.binary_dilation(m, iterations=junta)
    lab, n = ndimage.label(d)
    bx = []
    for sl in ndimage.find_objects(lab):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        # volta a caixa ao tamanho real do texto (sem a dilatação)
        sub = m[y0:y1, x0:x1]
        ys, xs = np.nonzero(sub)
        if len(ys) < 6: continue
        bx.append([int(x0 + xs.min()), int(y0 + ys.min()), int(x0 + xs.max() + 1), int(y0 + ys.max() + 1)])
    bx.sort(key=lambda r: (r[1], r[0]))
    return bx

if __name__ == '__main__':
    nome = sys.argv[1]; esc = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    bx = caixas(nome)
    im = Image.open(EN + nome + '.png').convert('RGB')
    im = im.resize((im.width * esc, im.height * esc), Image.NEAREST)
    dr = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 11)
    for i, (x0, y0, x1, y1) in enumerate(bx):
        dr.rectangle([x0 * esc - 1, y0 * esc - 1, x1 * esc, y1 * esc], outline=(255, 0, 255))
        dr.text((x0 * esc + 1, y0 * esc - 11), str(i), fill=(0, 160, 0), font=f)
    out = 'rev_' + nome.replace('/', '_') + '.png'; im.save(out)
    json.dump(bx, open(out.replace('.png', '.json'), 'w'))
    print(out, len(bx), im.size)
