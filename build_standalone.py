#!/usr/bin/env python3
# 把 slides.html 打包成单文件、可在任意电脑双击打开的 太阳系演讲.html：
#   - 所有 assets/*.png 用 sips 压成 JPEG 后内联为 base64 data URI
#   - 删掉在线 Google Fonts 依赖（纯视觉版本无文字，用不到）
import base64, json, os, subprocess, tempfile, re, sys

SRC = 'index.html'
OUT = '太阳系演讲.html'
# slides.html 实际用到的 13 张图（已去掉冥王星）
NAMES = ['cosmos-bg', 'galaxy-bg', 'sun-bg', 'mercury-bg', 'venus-bg', 'earth-bg',
         'mars-bg', 'jupiter-bg', 'saturn-bg', 'uranus-bg', 'neptune-bg',
         'moon-bg', 'protect-earth-bg']

html = open(SRC, encoding='utf-8').read()
tmp = tempfile.mkdtemp()
asset_map = {}
for n in NAMES:
    src = f'assets/{n}.png'
    if not os.path.exists(src):
        print('缺图:', src); sys.exit(1)
    jpg = os.path.join(tmp, n + '.jpg')
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '78',
                    '-Z', '1500', src, '--out', jpg], check=True, capture_output=True)
    b64 = base64.b64encode(open(jpg, 'rb').read()).decode()
    asset_map[n + '.png'] = 'data:image/jpeg;base64,' + b64
    print(f'{n}.png  {os.path.getsize(src)//1024}KB -> {len(b64)//1024}KB(b64)')

# 1) 注入 ASSETS 映射 + 解析助手 A()
inject = ('const ASSETS = ' + json.dumps(asset_map) +
          ';\n  function A(f){ return ASSETS[f] || ("assets/" + f); }\n')
assert '<script>\n' in html
html = html.replace('<script>\n', '<script>\n  ' + inject, 1)

# 2) heroSlide 走 A() 解析（当前所有 heroSlide 调用都不带 opts.bg）
html = html.replace(
    "const bg = opts.bg || ('assets/' + key + '-bg.png');",
    "const bg = opts.bg ? A(opts.bg.replace('assets/','')) : A(key + '-bg.png');")

# 3) scenePage 走 A()
html = html.replace(
    "return '<div class=\"bg scene-zoom\" style=\"background-image:url(' + img + ')\"></div>';",
    "return '<div class=\"bg scene-zoom\" style=\"background-image:url(' + A(img.replace('assets/','')) + ')\"></div>';")

# 4) 月球页字面量
html = html.replace(
    "url(assets/moon-bg.png)",
    "url('+A('moon-bg.png')+')")

# 5) 删掉在线字体（无文字版用不到，去掉联网依赖）
html = re.sub(r'\s*<link rel="preconnect"[^>]*>', '', html)
html = re.sub(r'\s*<link rel="stylesheet" href="https://fonts\.googleapis\.com[^"]*">', '', html)

open(OUT, 'w', encoding='utf-8').write(html)
print('生成:', OUT, f'{os.path.getsize(OUT)//1024//1024}MB ({os.path.getsize(OUT)} bytes)')
