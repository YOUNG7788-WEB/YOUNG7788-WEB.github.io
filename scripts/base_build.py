"""Generate notebook articles, text index, legacy links, and cover assets.

The homepage has one renderer: editorial_home.render in build_site.py.
"""
from pathlib import Path
from html import escape
from io import BytesIO
import argparse, base64, hashlib, json, re
from PIL import Image
from cover_art import ARTICLE_SIZES, cover_files, cover_sources

parser=argparse.ArgumentParser()
parser.add_argument('--data', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--source-root', default='.')
parser.add_argument('--manifest')
parser.add_argument('--css', default=str(Path(__file__).with_name('site.css')))
parser.add_argument('--js', default=str(Path(__file__).with_name('site.js')))
parser.add_argument('--baseline', type=int, default=0)
args=parser.parse_args()
data=json.loads(Path(args.data).read_text(encoding='utf-8'))
out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
source=Path(args.source_root)
manifest=json.loads(Path(args.manifest).read_text(encoding='utf-8')) if args.manifest else {}
css=re.sub(r'/\*.*?\*/','',Path(args.css).read_text(encoding='utf-8'),flags=re.S)
css=re.sub(r'\s+',' ',css).strip()
js=Path(args.js).read_text(encoding='utf-8').strip()
items=[i for i in data['items'] if not i.get('placeholder') and i.get('status')=='published']
cats=sorted(data['categories'],key=lambda c:c.get('order',0))
assert all(re.fullmatch(r'[a-z0-9-]+',i['id']) for i in items)
assert all(re.fullmatch(r'[a-z0-9_]+',c['id']) for c in cats)
labels={c['id']:c['zh'] for c in cats}
root='https://young7788-web.github.io/'
email='1809039935@qq.com'
files=[];covers={}

def write(path,text):
    dest=out/path;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(text,encoding='utf-8');files.append(path)

def cover(scope,ident,original):
    group='categories' if scope=='category' else 'articles'
    path=Path(manifest.get(group,{}).get(ident,source/original))
    image=Image.open(path).convert('RGB')
    thumb=image.copy();thumb.thumbnail((480,320),Image.Resampling.LANCZOS)
    stream=BytesIO();thumb.save(stream,'WEBP',quality=77,method=6)
    raw=stream.getvalue();digest=hashlib.sha256(raw).hexdigest()[:10]
    name=f'assets/thumbs/{scope}-{ident}-{digest}.webp'
    dest=out/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw);files.append(name)
    tiny=image.copy();tiny.thumbnail((64,43),Image.Resampling.LANCZOS)
    stream=BytesIO();tiny.save(stream,'JPEG',quality=24,optimize=True)
    placeholder='data:image/jpeg;base64,'+base64.b64encode(stream.getvalue()).decode()
    result={'thumb':'/'+name,'tiny':placeholder,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
    covers[scope+'-'+ident]=result
    return result

for c in cats: cover('category',c['id'],data['categoryImages'][c['id']])
for i in items: cover('article',i['id'],i['image'])
assert len(covers)==len({c['sha256'] for c in covers.values()})==len(cats)+len(items)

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
                html.append('<pre><code class="language-'+escape(language)+'">'+escape('\n'.join(code))+'</code><button class="copy-code" type="button">' + copy_label + '</button></pre>');code=None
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
                'loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:12px"></figure>'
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
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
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
    brand = label('Young 的手记', "Young’s Notebook")
    title = item['title'][language]
    summary = item['summary'][language]
    text = item['body'][language]
    body, toc = markdown(text, label('复制', 'Copy'))
    toc_links = ''.join(f'<a href="#{ident}">{escape(name)}</a>' for ident, name in toc)
    if not toc_links:
        toc_links = f'<a href="#body">{label("从头读起", "Start reading")}</a>'
    compact, large = cover_files(item['id'])
    for cover_path in (compact, large):
        if not (source / cover_path).is_file():
            raise ValueError('Missing responsive cover: ' + cover_path)
    art_url = '/' + large
    sources = cover_sources(item['id'], ARTICLE_SIZES)
    category = next(c[language] for c in cats if c['id'] == item['category'])
    minutes = max(1, (len(text.split()) + 219) // 220 if english else (len(text) + 449) // 450)
    duration = label(f'约 {minutes} 分钟', f'{minutes} min read')
    switch = '<a href="/' + alternate + '" lang="' + label('en', 'zh-CN') + '">' + label('English', '中文') + '</a>'
    html = head(title + ' · ' + brand, summary, path, alternate, lang, art_url) + f"""
<body class="article-page"><a class="skip" href="#body">{label('跳到正文', 'Skip to article')}</a>
<div class="shell"><header class="topbar article-header"><a class="brand" href="{home}"><b aria-hidden="true">y</b> {brand}</a>
<nav class="main-nav" aria-label="{label('主导航', 'Main navigation')}">
<a href="{home}#writing">{label('所有手记', 'All notes')}</a><a href="/{prefix}lite.html">{label('省流阅读', 'Text-only')}</a>{switch}
</nav></header></div>
<main id="main"><header class="shell article-cover">
<div class="article-cover-inner">
<a class="back" href="{home}#writing">{label('← 回到手记', '← Back to notes')}</a>
<p class="article-category">{escape(category)}</p><h1>{escape(title)}</h1>
<p class="article-deck">{escape(summary)}</p>
<p class="article-meta"><time datetime="{escape(item.get('date', ''))}">{escape(item.get('date', ''))}</time> · {duration}</p>
</div>
<figure class="article-figure">
<img class="article-art" {sources} width="960" height="640" alt="" decoding="async" fetchpriority="high">
<figcaption><a href="{art_url}">{label('查看高清封面', 'View full-size cover')} ↗</a></figcaption>
</figure>
</header>
<div class="shell reading-layout"><details class="toc" open><summary>{label('这篇写了什么', 'On this page')} ＋</summary>
<nav aria-label="{label('文章目录', 'Table of contents')}">{toc_links}</nav></details>
<article class="story" id="body">{body}</article></div>
<div class="shell article-end"><a href="{home}#writing">{label('继续读手记 →', 'Read more notes →')}</a></div></main>
<div class="shell"><footer><span>{brand}</span><a href="mailto:{email}">{email}</a>
<a href="#main">{label('返回顶部 ↑', 'Back to top ↑')}</a></footer></div><div class="progress" aria-hidden="true"></div>
<button class="back-top" type="button" aria-label="{label('回到顶部', 'Back to top')}" hidden>↑</button>
<script>{js}</script></body></html>"""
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
legacy='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>正在打开文章 · Young 的手记</title><style>body{background:#f5f3eb;color:#192622;font:16px/1.7 system-ui;margin:0;padding:24px}main{max-width:540px;margin:13vh auto;background:#172625;color:#f7f7e9;border-radius:12px;padding:clamp(24px,6vw,60px)}a{color:#dce99c}</style></head><body><main><h1>正在打开手记</h1><p><a href="/index.html#writing">← 返回文章目录</a></p></main><script>const id=new URLSearchParams(location.search).get("id");if('+json.dumps(ids)+'.includes(id))location.replace("/posts/"+id+".html");</script></body></html>'
write('article.html',legacy)
lite_css = (Path(__file__).with_name('lite.css')).read_text()
for lang, prefix in [('zh', ''), ('en', 'en/')]:
    english = lang == 'en'
    locale = 'en' if english else 'zh-CN'
    home = '/index.html?lang=' + lang
    path = prefix + 'lite.html'
    alternate = '/lite.html' if english else '/en/lite.html'
    other_lang = 'zh-CN' if english else 'en'
    switch_label = '中文' if english else 'English'
    title = 'Text-only index' if english else '省流目录'
    brand = "Young’s Notebook" if english else 'Young 的手记'
    back = '← Notebook home' if english else '← 手记首页'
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
<meta name="theme-color" content="#f5f3eb"><link rel="canonical" href="{root}{path}">
<link rel="alternate" hreflang="{other_lang}" href="{root.rstrip('/')}{alternate}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{lite_css}</style></head>
<body><header><nav aria-label="{brand}"><a href="{home}">{back}</a><a href="{alternate}" lang="{other_lang}">{switch_label}</a></nav>
<h1>{title}</h1></header><div class="layout"><aside><nav aria-label="{topic_label}">{links}</nav></aside>
<main>{"".join(sections)}</main></div><footer><a href="{home}">{brand}</a><a href="mailto:{email}">{email}</a></footer></body></html>"""
    write(path, lite)
    if not english:
        lite_bytes = len(lite.encode())

write('search-index.json',json.dumps([{'id':i['id'],'text':i['title']['zh']+' '+i['summary']['zh']+' '+i['body']['zh'],'text_en':i['title']['en']+' '+i['summary']['en']+' '+i['body']['en']} for i in items],ensure_ascii=False,separators=(',',':')))
budget={'design':'Young · Curiosity in circuit','content_latest_date':max(i.get('date','') for i in items),'articles':len(items),'unique_covers':len(covers),'lite_index_html_bytes':lite_bytes,'homepage_blocking_external_files':0,'previous_required_files_uncompressed_bytes':args.baseline,'article_html_bytes':article_sizes,'thumbnail_bytes':{key:value['bytes'] for key,value in covers.items()},'notes':'Byte counts are not a mainland speed measurement. All article text is present in HTML; search index is fetched only on search intent. Full-size art is used on article pages.'}
write('performance-budget.json',json.dumps(budget,ensure_ascii=False,indent=2)+'\n')
for path in files:
    if path.endswith(('.html','.json')):
        text=(out/path).read_text(encoding='utf-8')
        assert not re.search(r'[\u4e00-\u9fff]{2,}(?:大学|学院)',text),path
(out/'publish-manifest.json').write_text(json.dumps(files,ensure_ascii=False),encoding='utf-8')
print(json.dumps({key:budget[key] for key in ['articles','unique_covers','homepage_blocking_external_files','previous_required_files_uncompressed_bytes']}))

