"""Render the bilingual Field Notes home page."""
from datetime import datetime, timezone
from email.utils import format_datetime
from html import escape
import re
import xml.etree.ElementTree as ET

from cover_art import PREVIEW_SIZES, cover_files, cover_sources


def icon(paths):
    return ('<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true" focusable="false">{paths}</svg>')


ARROW = icon('<path d="M4 12h15m-6-6 6 6-6 6"/>')
SEARCH = icon('<circle cx="10.75" cy="10.75" r="5.75"/><path d="m15 15 4.5 4.5"/>')


def tr(tag, zh, en, attrs=''):
    return f'<{tag} data-zh="{escape(zh, quote=True)}" data-en="{escape(en, quote=True)}" {attrs}>{escape(zh)}</{tag}>'


def link(ident):
    return f'/posts/{ident}.html'


def note_entry(item, category, ordinal):
    ident = item['id']
    title, summary = item['title'], item['summary']
    keywords = escape(' '.join([*title.values(), *summary.values(), category['zh'], category['en']]), quote=True)
    return f'''<article class="note-card" data-id="{ident}" data-category="{category['id']}" data-search="{keywords}">
      <a href="{link(ident)}"><span class="folio" aria-hidden="true">{ordinal:02d}</span><span class="card-media"><img {cover_sources(ident, '(max-width: 650px) 92vw, 24vw')} width="960" height="640" loading="lazy" decoding="async" alt=""></span>
      <div class="note-info"><div class="byline"><time datetime="{item['date']}">{item['date']}</time>{tr('span',category['zh'],category['en'],'class="cat"')}</div>
      {tr('h3', title['zh'], title['en'], f'id="note-title-{ident}"')}{tr('p', summary['zh'], summary['en'], 'class="row-summary"')}</div></a>
      <button hidden type="button" class="note-preview" aria-haspopup="dialog" aria-controls="note-dialog" aria-labelledby="preview-label-{ident} note-title-{ident}">{tr('span','速览','Preview', f'id="preview-label-{ident}"')}</button></article>'''


def render(data, root, out):
    items = [i for i in data['items'] if i.get('status') == 'published' and not i.get('placeholder')]
    cats = sorted(data['categories'], key=lambda c: c['order'])
    labels = {c['id']: c for c in cats}
    journal = sorted((i for i in items if i['category'] != 'contact'), key=lambda i:i['date'], reverse=True)
    entries = ''.join(note_entry(i, labels[i['category']], n) for n,i in enumerate(journal,1))
    filters = tr('button','全部','All','type="button" data-filter="all" aria-pressed="true"')
    for cat in cats:
        if any(i['category']==cat['id'] for i in journal):
            filters += tr('button', cat['zh'], cat['en'], f'type="button" data-filter="{cat["id"]}" aria-pressed="false"')
    features = []
    for n,(ident, tag, tag_en) in enumerate([('night-video','影像','Film'),('engineering-study','课堂','Study'),('website-build','网页','Web')],1):
        i=next(x for x in journal if x['id']==ident)
        features.append(f'''<article class="pick pick-{n}"><a href="{link(ident)}">
        <div class="pick-media"><img {cover_sources(ident, '(max-width:650px) 92vw, (max-width:1000px) 45vw, 38vw')} alt="" loading="lazy" decoding="async" width="960" height="640"></div>
        <div class="pick-copy"><small>{tr('span',tag,tag_en)} <i aria-hidden="true">/</i> {n:02d}</small>{tr('h3',i['title']['zh'],i['title']['en'])}{tr('p',i['summary']['zh'],i['summary']['en'])}<span class="go" aria-hidden="true">↗</span></div></a></article>''')
    template=(root/'scripts/portfolio.html').read_text(encoding='utf-8')
    scripts=root/'scripts'
    css='\n'.join((scripts/name).read_text(encoding='utf-8') for name in ('type.css','editorial.css','portrait.css'))+'\n'+(root/'assets/film/film.css').read_text(encoding='utf-8')
    js='\n'.join((scripts/name).read_text(encoding='utf-8') for name in ('editorial.js','note_preview.js','portfolio.js','portrait.js'))+'\n'+(root/'assets/film/film.js').read_text(encoding='utf-8')
    template=re.sub(r'\{%([^|]+)\|([^|]+)\|(.+?)%\}',lambda m:tr(*m.groups()),template)
    slots=dict(css=css, js=js, entries=entries, count=str(len(journal)), filters=filters, work=''.join(features),
               mail=escape(data['site']['contact']['zh'],quote=True), arrow=ARROW, search_icon=SEARCH,
               preview_sizes=PREVIEW_SIZES, latest=max(i['date'] for i in journal), share=escape('/'+cover_files('night-video')[1]))
    html=re.sub(r'\{\{(\w+)\}\}',lambda m:slots[m[1]],template)
    (out/'index.html').write_text(html,encoding='utf-8')
    (out/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#292b26"/><path d="M10 12h8l14 19 14-19h7L35 38v14h-7V38z" fill="#f6f2e7"/><path d="M49 46h5v6h-5z" fill="#ed7957"/></svg>',encoding='utf-8')
    rss = ET.Element('rss', version='2.0')
    channel = ET.SubElement(rss, 'channel')
    origin = 'https://young7788-web.github.io'
    for tag, value in [('title', 'Young 的文章'), ('link', origin + '/'),
                       ('description', data['site']['description']['zh']), ('language', 'zh-CN')]:
        ET.SubElement(channel, tag).text = value
    for note in sorted(items, key=lambda note: note['date'], reverse=True):
        item = ET.SubElement(channel, 'item')
        url = origin + link(note['id'])
        published = datetime.strptime(note['date'], '%Y-%m-%d').replace(tzinfo=timezone.utc)
        for tag, value in [('title', note['title']['zh']), ('link', url), ('guid', url),
                           ('description', note['summary']['zh']), ('pubDate', format_datetime(published))]:
            ET.SubElement(item, tag).text = value
    ET.ElementTree(rss).write(out/'feed.xml', encoding='utf-8', xml_declaration=True)
