"""Generate notebook articles, text index and legacy links.

The homepage has one renderer: editorial_home.render in build_site.py.
"""
from pathlib import Path
from html import escape
import argparse, base64, hashlib, json, re
from html.parser import HTMLParser
from PIL import Image
from cover_art import ARTICLE_SIZES, cover_files, cover_sources, cover_vector

parser=argparse.ArgumentParser()
parser.add_argument('--data', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--source-root', default='.')
parser.add_argument('--css', default=str(Path(__file__).with_name('site.css')))
parser.add_argument('--js', default=str(Path(__file__).with_name('site.js')))
args=parser.parse_args()
data=json.loads(Path(args.data).read_text(encoding='utf-8'))
out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
source=Path(args.source_root)
css=re.sub(r'/\*.*?\*/','',Path(args.css).read_text(encoding='utf-8'),flags=re.S)
css=re.sub(r'\s+',' ',css + Path(__file__).with_name('type.css').read_text()).strip()
js=Path(args.js).read_text(encoding='utf-8').strip()
items=[i for i in data['items'] if not i.get('placeholder') and i.get('status')=='published']
cats=sorted(data['categories'],key=lambda c:c.get('order',0))
assert all(re.fullmatch(r'[a-z0-9-]+',i['id']) for i in items)
assert all(re.fullmatch(r'[a-z0-9_]+',c['id']) for c in cats)
root='https://young7788-web.github.io/'
email='1809039935@qq.com'
files=[]

def write(path,text):
    dest=out/path;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(text,encoding='utf-8');files.append(path)

def verify_covers():
    digests = [set(), set()]
    for item in items:
        for index, name in enumerate(cover_files(item['id'])):
            path = source / name
            if not path.is_file():
                raise ValueError('Missing responsive cover: ' + name)
            digest = hashlib.sha256(path.read_bytes()).digest()
            if digest in digests[index]:
                raise ValueError('Duplicate responsive cover: ' + name)
            digests[index].add(digest)
    return len(digests[0])


unique_covers = verify_covers()

def inline(text):
    value=escape(text,quote=True)
    value=re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)',r'<a href="\2" target="_blank" rel="noopener noreferrer">\1 ↗</a>',value)
    value=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',value)
    return re.sub(r'`([^`]+)`',r'<code>\1</code>',value)

def markdown(text, copy_label):
    html=[];headings=[];paragraph=[];listing=None;code=None;language=''
    def flush():
        nonlocal listing
        if paragraph: html.append('<p>'+inline(' '.join(paragraph))+'</p>');paragraph.clear()
        if listing: html.append('</'+listing+'>');listing=None
    for raw in text.splitlines():
        line=raw.strip()
        if line.startswith('```'):
            flush()
            if code is None: code=[];language=line[3:]
            else:
                html.append(
                    '<div class="code-block"><button class="copy-code" type="button">' + copy_label
                    + '</button><pre tabindex="0"><code class="language-' + escape(language) + '">'
                    + escape('\n'.join(code)) + '</code></pre></div>'
                )
                code=None
            continue
        if code is not None: code.append(raw);continue
        if not line: flush();continue
        figure = re.fullmatch(r"!\[([^\]]+)\]\((/assets/articles/[a-z0-9_/-]+\.webp)\)", line)
        if figure:
            flush()
            alt, src = figure.groups()
            with Image.open(source / src.lstrip("/")) as image:
                width, height = image.size
            html.append(
                '<figure style="margin:1.5rem 0 2rem">'
                f'<img src="{escape(src)}" width="{width}" height="{height}" alt="{escape(alt)}" '
                'loading="lazy" decoding="async" style="display:block;width:100%;height:auto"></figure>'
            )
            continue
        heading=re.match(r'^\*\*(.+?)\*\*\s*(.*)$',line)
        if heading:
            flush();ident='section-'+str(len(headings));headings.append((ident,heading[1]));html.append('<h2 id="'+ident+'">'+inline(heading[1])+'</h2>')
            if heading[2]:html.append('<p>'+inline(heading[2])+'</p>')
            continue
        match=re.match(r'^(?:(\d+)\.\s+|-\s+)(.+)$',line)
        if match:
            tag='ol' if match[1] else 'ul'
            if listing!=tag: flush();listing=tag;html.append('<'+tag+'>')
            html.append('<li>'+inline(match[2])+'</li>');continue
        if listing:html.append('</'+listing+'>');listing=None
        paragraph.append(line)
    flush()
    if code is not None:html.append('<pre><code>'+escape('\n'.join(code))+'</code></pre>')
    return ''.join(html),headings

def head(title, description, path, alternate, lang, image=''):
    meta = f'<meta property="og:image" content="{root.rstrip("/")+image}">' if image else ''
    other_lang = 'en' if lang == 'zh-CN' else 'zh-CN'
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="theme-color" content="#f5f3eb">'
        f'<meta name="description" content="{escape(description)}"><title>{escape(title)}</title>'
        f'<link rel="canonical" href="{root+path}">'
        f'<link rel="alternate" hreflang="{lang}" href="{root+path}">'
        f'<link rel="alternate" hreflang="{other_lang}" href="{root+alternate}">'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
        f'<link rel="alternate" type="application/rss+xml" title="Young" href="{root}feed.xml">'
        f'<meta property="og:title" content="{escape(title)}">'
        f'<meta property="og:description" content="{escape(description)}">{meta}<style>{css}</style></head>'
    )

def night_video_player(label, poster):
    video = 'https://github.com/YOUNG7788-WEB/YOUNG7788-WEB.github.io/releases/download/chasing-the-night-2026/chasing-the-night-1080p.mp4'
    cities = [
        ("巴黎", "Paris", "00:00", 0),
        ("伦敦", "London", "03:24", 204),
        ("纽约", "New York", "05:55", 355),
        ("东京", "Tokyo", "09:01", 541),
        ("上海", "Shanghai", "12:00", 720),
    ]
    links = ''.join(f'<li><a href="{video}#t={s}" data-night-start="{s}"><strong>{label(zh,en)}</strong><time>{tc}</time></a></li>' for zh,en,tc,s in cities)
    title = label('追夜·世界亮灯了', 'Chasing the Night')
    return f"""
<section class="shell night-screen" aria-labelledby="watch-title" id="watch">
<div class="night-screen__frame"><video controls playsinline preload="none" width="1920" height="1080" poster="{escape(poster)}" aria-label="{title}"><source src="{video}" type="video/mp4">{label("此浏览器无法播放该影片。","Your browser cannot play this film.")}</video></div>
<div class="night-screen__legend"><h2 id="watch-title">{title}</h2><span>{label("14:15 · 五城夜景","14:15 · Five cities after dark")}</span></div>
<ol class="night-screen__stops" aria-label="{label("五城章节","City chapters")}">{links}</ol>
</section>
"""

def pelican_video_player(label, poster):
    video = 'https://github.com/YOUNG7788-WEB/YOUNG7788-WEB.github.io/releases/download/pelican-evening-ride-2026/pelican-evening-ride-1080p.mp4'
    shots = [
        ("起步特写", "Opening crank", "00:00", 0),
        ("长堤中景", "Causeway ride", "00:04", 3.8),
        ("车铃与灯", "Bell & lamp", "00:09", 9.2),
        ("湖岸溜车", "Lakeside coast", "00:13", 13.4),
        ("暮色路灯", "Twilight lanterns", "00:18", 18.4),
    ]
    links = ''.join(f'<li><a href="{video}#t={s}" data-night-start="{s}"><strong>{label(zh,en)}</strong><time>{tc}</time></a></li>' for zh,en,tc,s in shots)
    title = label('晚风长堤', "Pelican's Evening Ride")
    return f"""
<section class="shell night-screen" aria-labelledby="watch-title" id="watch">
<div class="night-screen__frame"><video controls playsinline preload="metadata" width="1920" height="1080" poster="{escape(poster)}" aria-label="{title}"><source src="{video}" type="video/mp4">{label("此浏览器无法播放该影片。","Your browser cannot play this film.")}</video></div>
<div class="night-screen__legend"><h2 id="watch-title">{title}</h2><span>{label("00:22 · 1080p 有声短片","00:22 · 1080p animated short with sound")}</span></div>
<ol class="night-screen__stops" aria-label="{label("五个镜头","Five shots")}">{links}</ol>
</section>
"""

def render_article(item, language):
    english = language == 'en'
    lang = 'en' if english else 'zh-CN'
    prefix = 'en/' if english else ''
    article = 'posts/' + item['id'] + '.html'
    path = prefix + article
    alternate = article if english else 'en/' + article
    home = '/index.html?lang=' + language
    def label(zh, en):
        return en if english else zh
    brand = label('文章', 'Writing')
    title = item['title'][language]
    summary = item['summary'][language]
    text = item['body'][language]
    body, toc = markdown(text, label('复制', 'Copy'))
    toc_links = ''.join(f'<a href="#{ident}">{escape(name)}</a>' for ident, name in toc)

    contents = ''
    if toc_links:
        contents = f'<details class="toc" id="contents"><summary>{label("文中章节", "Chapters")}</summary><nav aria-label="{label("文章目录", "Contents")}">{toc_links}</nav></details>'
    contents_link = f'<a href="#contents">{label("目录", "Contents")}</a>' if toc_links else ''
    _, large = cover_files(item['id'])
    art_url = '/' + large
    art_full_url = '/' + cover_vector(item['id'])
    sources = cover_sources(item['id'], ARTICLE_SIZES)
    category = next(c[language] for c in cats if c['id'] == item['category'])
    minutes = max(1, (len(text.split()) + 219) // 220 if english else (len(text) + 449) // 450)
    duration = label(f'约 {minutes} 分钟', f'{minutes} min read')
    switch = '<a href="/' + alternate + '" lang="' + label('en', 'zh-CN') + '">' + label('English', '中文') + '</a>'
    is_night = item['id'] == 'night-video'
    is_pelican = item['id'] == 'pelican-evening-ride'
    has_video = is_night or is_pelican
    player = night_video_player(label, art_url) if is_night else (pelican_video_player(label, art_url) if is_pelican else '')
    night_styles = '<style>' + Path(__file__).with_name('night-video.css').read_text() + '</style>' if has_video else ''
    night_script = '<script>' + Path(__file__).with_name('night-video.js').read_text() + '</script>' if has_video else ''
    article_head = head(title + ' · ' + brand, summary, path, alternate, lang, art_url)
    html = article_head.replace('</head>', night_styles + '</head>') + f"""
<body class="article-page"><a class="skip" href="#body">{label('跳到正文', 'Skip to article')}</a>
<div class="topbar-wrap"><div class="shell"><header class="topbar article-header"><a class="brand" href="{home}"><em>Young</em><span aria-hidden="true">.</span></a>
<nav class="main-nav" aria-label="{label('主导航', 'Main navigation')}">
<a href="{home}#writing">{label('文章', 'Writing')}</a>{contents_link}{switch}<button id="theme" class="theme-toggle" type="button" hidden></button>
</nav></header></div></div>
<main id="main"><header class="shell article-cover">
<div class="article-cover-inner">
<p class="plate-index" aria-hidden="true">YOUNG <span>/</span> FIELD NOTES</p>
<h1>{escape(title)}</h1>
<p class="article-meta"><span class="article-category">{escape(category)}</span><time datetime="{escape(item.get('date', ''))}">{escape(item.get('date', ''))}</time><span>{duration}</span></p>
<p class="article-deck">{escape(summary)}</p>
</div>
<figure class="article-figure">
<img class="article-art" {sources} width="960" height="640" alt="" decoding="async" fetchpriority="high">
<figcaption><a href="{art_full_url}">{label('查看高清封面', 'View full-size cover')}</a></figcaption>
</figure>
</header>
{player}<div class="shell reading-layout">{contents}
<article class="story" id="body">{body}</article></div>
<div class="shell article-end"><a href="{home}#writing">{label('浏览更多文章', 'Read more articles')}</a></div></main>
<div class="shell"><footer><span>{brand}</span><a href="mailto:{email}">{email}</a>
<a href="/{prefix}lite.html">{label("纯文字目录", "Text-only index")}</a><a href="#main">{label('返回顶部', 'Back to top')}</a></footer></div><div class="progress" aria-hidden="true"></div>
<button class="back-top" type="button" aria-label="{label('回到顶部', 'Back to top')}" hidden>↑</button>
<script>{js}</script>{night_script}</body></html>"""
    write(path, html)

article_sizes = {}
for item in items:
    for language in ('zh', 'en'):
        missing = [field for field in ('title', 'summary', 'body') if not item[field].get(language, '').strip()]
        if missing:
            raise ValueError(f"{item['id']}: missing {language} {', '.join(missing)}")
        render_article(item, language)
    article_sizes[item['id']] = (out / 'posts' / f"{item['id']}.html").stat().st_size

ids=[i['id'] for i in items]
merged={'google-cloud-vps':'vps-review','garden-origin':'website-build','my-path':'engineering-study','network-life':'study-rhythm','creative-reading':'night-video'}
legacy='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>正在打开文章 · Young</title><style>body{background:#f5f3eb;color:#1e1d1a;font:16px/1.7 system-ui;margin:0;padding:24px}main{max-width:540px;margin:13vh auto;background:#f1ede4;color:#1e1d1a;border-top:4px solid #9e4125;border-radius:14px;padding:clamp(24px,6vw,56px)}a{color:#9e4125}@media(prefers-color-scheme:dark){body{background:#161513;color:#f4f2ec}main{background:#201e1b;color:#f4f2ec;border-top-color:#f2a183}a{color:#f2a183}}</style></head><body><main><h1>正在打开文章</h1><p><a href="/index.html#writing">返回文章目录</a></p></main><script>const id=new URLSearchParams(location.search).get("id");if('+json.dumps(ids+list(merged))+'.includes(id))location.replace("/posts/"+id+".html");</script></body></html>'
write('article.html',legacy)
# Preserve retired article URLs as hardened aliases, without repeating their content.
for old, new in merged.items():
    for prefix, locale, lang, title, summary, action in [
        ('', 'zh-CN', 'zh', '这篇文章已合并', '原文的有效内容已整理进相关主题的新版文章。', '阅读新版'),
        ('en/', 'en', 'en', 'This note has been consolidated', 'The useful material from this note is now part of the revised article on the same topic.', 'Read the revised article'),
    ]:
        target=f'/{prefix}posts/{new}.html'
        name=escape(next(i['title'][lang] for i in items if i['id']==new))
        alias=f"""<!doctype html><html lang="{locale}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{root.rstrip('/')}{target}"><title>{title} · Young</title>
<style>body{{margin:0;padding:2rem;background:#f5f3eb;color:#202320;font:16px/1.8 system-ui}}main{{max-width:38rem;margin:12vh auto;padding:1.5rem;border-top:2px solid #a24e35}}h1{{font:400 2rem/1.4 Georgia,serif}}a{{color:#8b412d;display:inline-flex;min-height:44px;align-items:center}}</style></head><body><main><h1>{title}</h1><p>{summary}</p><a href="{target}">{action}：{name} ↗</a></main></body></html>"""
        write(f'{prefix}posts/{old}.html',alias)

lite_css = (Path(__file__).with_name('lite.css')).read_text()
for lang, prefix in [('zh', ''), ('en', 'en/')]:
    english = lang == 'en'
    locale = 'en' if english else 'zh-CN'
    home = '/index.html?lang=' + lang
    path = prefix + 'lite.html'
    alternate = '/lite.html' if english else '/en/lite.html'
    other_lang = 'zh-CN' if english else 'en'
    switch_label = '中文' if english else 'English'
    title = 'Text-only index' if english else '纯文字目录'
    brand = 'Field Notes' if english else '文章'
    back = 'Field Notes' if english else '返回首页'
    topic_label = 'Topics' if english else '栏目'
    links = ''.join(f'<a href="#{c["id"]}">{escape(c[lang])}</a>' for c in cats)
    sections = []
    for category in cats:
        notes = []
        for item in items:
            if item['category'] != category['id']:
                continue
            date = escape(item['date'])
            url = f'/{prefix}posts/{item["id"]}.html#body'
            notes.append(f"""<article><time datetime="{date}">{date}</time><div>
<h3><a href="{url}">{escape(item['title'][lang])}</a></h3>
<p>{escape(item['summary'][lang])}</p></div></article>""")
        sections.append(f'<section id="{category["id"]}"><h2>{escape(category[lang])}</h2>{"".join(notes)}</section>')
    lite = f"""<!doctype html><html lang="{locale}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · {brand}</title>
<meta name="theme-color" content="#faf9f5"><link rel="canonical" href="{root}{path}">
<link rel="alternate" hreflang="{other_lang}" href="{root.rstrip('/')}{alternate}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{lite_css}</style></head>
<body><header><nav aria-label="{brand}"><a href="{home}">{back}</a><a href="{alternate}" lang="{other_lang}">{switch_label}</a></nav>
<h1>{title}</h1></header><div class="layout"><aside><nav aria-label="{topic_label}">{links}</nav></aside>
<main>{"".join(sections)}</main></div><footer><a href="{home}">{brand}</a><a href="mailto:{email}">{email}</a></footer></body></html>"""
    write(path, lite)
    if not english:
        lite_bytes = len(lite.encode())

# The public search hint contains hashed character trigrams, never whole stories.
class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, value):
        self.parts.append(value)


def search_hint(page):
    parser = VisibleText()
    parser.feed(page.split('<article class="story" id="body">', 1)[1].split('</article>', 1)[0])
    words = ' '.join(' '.join(parser.parts).lower().split())
    bits = bytearray(2048)
    for n in (1, 2, 3):
        for start in range(len(words) - n + 1):
            h = 0
            for c in words[start:start+n]:
                h = (h * 31 + ord(c)) & 16383
            bits[h // 8] |= 1 << (h % 8)
    return base64.b64encode(bits).decode('ascii')


hints = {}
# Keep contact and infrastructure notes searchable by their public titles and
# summaries only; don't include their body-derived trigrams in the compact hint file.
for ident in ids:
    if ident in {'vps-review','contact-me'}:
        continue
    hints[ident] = {lang: search_hint((out / prefix / 'posts' / (ident + '.html')).read_text())
                    for lang, prefix in [('zh', ''), ('en', 'en')]}
write('search-index.json', json.dumps(hints, separators=(',', ':')))
budget={'design':'Field Notes · Night journal','content_latest_date':max(i.get('date','') for i in items),'articles':len(items),'unique_covers':unique_covers,'lite_index_html_bytes':lite_bytes,'homepage_blocking_external_files':0,'article_html_bytes':article_sizes,'notes':'Byte counts are not a mainland speed measurement. All article text is present in HTML; search index is fetched only on search intent. Full-size art is used on article pages.'}
write('performance-budget.json',json.dumps(budget,ensure_ascii=False,indent=2)+'\n')
for path in files:
    if path.endswith(('.html','.json')):
        text=(out/path).read_text(encoding='utf-8')
        assert not re.search(r'[\u4e00-\u9fff]{2,}(?:大学|学院)',text),path
(out/'publish-manifest.json').write_text(json.dumps(files,ensure_ascii=False),encoding='utf-8')
print(json.dumps({key:budget[key] for key in ['articles','unique_covers','homepage_blocking_external_files']}))

