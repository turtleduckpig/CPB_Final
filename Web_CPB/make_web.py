# Make the web copies of the cleaned pages: 1600px wide WebP, about a tenth the size.
# 1600px covers the source viewer's ~760px width at 2x screen density.
# Run from the repo root: python Web_CPB/make_web.py
from pathlib import Path
from PIL import Image

for src in sorted(Path('Clean_CPB').glob('*.jpg')):
    im = Image.open(src).convert('RGB')
    if im.width > 1600:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(Path('Web_CPB') / (src.stem + '.webp'), quality=80, method=6)
