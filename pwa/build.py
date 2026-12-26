"""index.html から docs/ を作る。 使い方: python3 pwa/build.py"""
import hashlib, json, pathlib, shutil
root = pathlib.Path(__file__).resolve().parent.parent
src, out = root / 'pwa', root / 'docs'
out.mkdir(exist_ok=True)
html = (root / 'index.html').read_text()
def sub(a, b):
    global html
    assert html.count(a) == 1, a
    html = html.replace(a, b)
sub('content="width=device-width,initial-scale=1"', 'content="width=device-width,initial-scale=1,viewport-fit=cover"')
sub('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&display=swap">',
    '''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#59c3ec">
<meta name="description" content="おもちの ぷくまると あそぶ、横スクロールアクションゲーム">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="MOCHI POP">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="mochiy.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{font-family:"Mochiy Pop One";src:url(mochiy.woff2) format("woff2");font-display:swap}</style>''')
sub('</body>', '<script src="install.js"></script>\n</body>')
(out / 'index.html').write_text(html)
assets = ['install.js', 'manifest.webmanifest', 'mochiy.woff2', 'icon-192.png', 'icon-512.png', 'icon-maskable.png', 'apple-touch-icon.png']
for f in assets + ['FONT-LICENSE.txt']:
    shutil.copy(src / f, out / f)
h = hashlib.sha256()
for f in ['index.html'] + assets:
    h.update((out / f).read_bytes())
sw = (src / 'sw.js').read_text().replace('__VERSION__', h.hexdigest()[:10]).replace('__FILES__', json.dumps(['./'] + assets))
(out / 'sw.js').write_text(sw)
(out / '.nojekyll').write_text('')
print('built', out)
