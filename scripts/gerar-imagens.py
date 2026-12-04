#!/usr/bin/env python3
"""Gera as versões leves das imagens do site (rode de novo sempre que trocar quadros ou fotos).

Hero (entrada: assets/hero/f_XXX.webp, 1280 px, extraídos do vídeo):
  assets/hero/f_XXX.avif     computador, AVIF
  assets/hero-m/f_XXX.webp   celular, 800 px
  assets/hero-m/f_XXX.avif   celular, 800 px, AVIF

Sabores (entrada: assets/pizzas/<id>.webp, recorte com fundo transparente):
  assets/pizzas/<id>-480.webp  carrossel no celular
  assets/pizzas/<id>-240.webp  cards do combo

Uso:  python3 scripts/gerar-imagens.py            (só gera o que falta ou está corrompido)
      python3 scripts/gerar-imagens.py --forcar   (refaz tudo; use depois de trocar quadros ou fotos)
Requer Pillow com AVIF:  pip3 install --user --upgrade pillow
"""
import re
import sys
from pathlib import Path
from PIL import Image, features

if not features.check('avif'):
    sys.exit('Este Pillow não tem suporte a AVIF. Atualize com: pip3 install --user --upgrade pillow')

RAIZ = Path(__file__).resolve().parent.parent
HERO = RAIZ / 'assets' / 'hero'
HERO_M = RAIZ / 'assets' / 'hero-m'
PIZZAS = RAIZ / 'assets' / 'pizzas'
forcar = '--forcar' in sys.argv


def arquivo_bom(caminho):
    if not caminho.exists():
        return False
    try:
        with Image.open(caminho) as im:
            im.load()
        return True
    except Exception:
        return False


def salvar(img, destino, **opcoes):
    if not forcar and arquivo_bom(destino):
        return 0
    temporario = destino.with_name(destino.stem + '.tmp' + destino.suffix)
    img.save(temporario, **opcoes)
    temporario.replace(destino)  # nunca deixa um arquivo cortado no lugar
    return 1


feitos = 0
HERO_M.mkdir(exist_ok=True)
quadros = sorted(HERO.glob('f_*.webp'))
for i, q in enumerate(quadros, 1):
    img = Image.open(q).convert('RGB')
    feitos += salvar(img, q.with_suffix('.avif'), format='AVIF', quality=60)
    w, h = img.size
    menor = img.resize((800, round(h * 800 / w)), Image.LANCZOS)
    feitos += salvar(menor, HERO_M / q.name, format='WEBP', quality=74, method=6)
    feitos += salvar(menor, (HERO_M / q.name).with_suffix('.avif'), format='AVIF', quality=55)
    if i % 20 == 0:
        print(f'hero: {i}/{len(quadros)}', flush=True)

for foto in sorted(PIZZAS.glob('*.webp')):
    if re.search(r'-\d+$', foto.stem):
        continue  # já é uma versão reduzida
    img = Image.open(foto).convert('RGBA')  # mantém o fundo transparente
    for px in (480, 240):
        feitos += salvar(img.resize((px, px), Image.LANCZOS), PIZZAS / f'{foto.stem}-{px}.webp', format='WEBP', quality=82, method=6)


def total(pasta, padrao):
    return sum(f.stat().st_size for f in pasta.glob(padrao)) / 1024 / 1024


print(f'{feitos} arquivos gerados.')
print(f'Hero computador: WebP {total(HERO, "f_*.webp"):.2f} MB · AVIF {total(HERO, "f_*.avif"):.2f} MB')
print(f'Hero celular:    WebP {total(HERO_M, "f_*.webp"):.2f} MB · AVIF {total(HERO_M, "f_*.avif"):.2f} MB')
print(f'Sabores: 900 px {total(PIZZAS, "*[a-z].webp"):.2f} MB · 480 px {total(PIZZAS, "*-480.webp"):.2f} MB · 240 px {total(PIZZAS, "*-240.webp"):.2f} MB')
