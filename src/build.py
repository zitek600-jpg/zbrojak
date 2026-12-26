"""Sestaví index.html (vše v jednom souboru) a sw.js.  Spuštění: python3 src/build.py"""
import base64, hashlib, json, pathlib
src = pathlib.Path(__file__).parent; root = src.parent
data = json.loads((src / 'data.json').read_text())
data['images'] = {p.stem: 'data:image/webp;base64,' + base64.b64encode(p.read_bytes()).decode() for p in sorted((src / 'img').glob('*.webp'))}
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = (src / 'app.html').read_text()
assert html.count('/*__DATA__*/null') == 1
html = html.replace('/*__DATA__*/null', js)
sw = (src / 'sw.js').read_text()
h = hashlib.sha1((html + sw + (root / 'manifest.webmanifest').read_text()).encode()).hexdigest()[:10]
(root / 'index.html').write_text(html.replace('__VERSION__', h))
(root / 'sw.js').write_text(sw.replace('__VERSION__', h))
print('verze', h, (root / 'index.html').stat().st_size, 'B')
