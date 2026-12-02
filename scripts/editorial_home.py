"""Render the bilingual Night Flights home page."""
from datetime import datetime, timezone
from email.utils import format_datetime
from html import escape
import re
import xml.etree.ElementTree as ET

from cover_art import PREVIEW_SIZES, cover_sources


def tr(tag, zh, en, attrs=''):
    return f'<{tag} data-zh="{escape(zh, quote=True)}" data-en="{escape(en, quote=True)}" {attrs}>{escape(zh)}</{tag}>'


def link(ident):
    return f'/posts/{ident}.html'


def note_entry(item, category):
    ident = item['id']
    title, summary = item['title'], item['summary']
    keywords = escape(' '.join([*title.values(), *summary.values(), category['zh'], category['en']]), quote=True)
    return f'''<article class="note-card" data-id="{ident}" data-category="{category['id']}" data-search="{keywords}">
      <a href="{link(ident)}"><img {cover_sources(ident, '(max-width: 720px) 88vw, 26vw')} width="960" height="640" loading="lazy" alt="">
      <div class="note-info"><div class="byline">{tr('span', category['zh'], category['en'], 'class="cat"')}<time datetime="{item['date']}">{item['date']}</time></div>
      {tr('h3', title['zh'], title['en'])}{tr('p', summary['zh'], summary['en'], 'class="row-summary"')}</div></a>
      <button hidden type="button" class="note-preview" aria-haspopup="dialog" aria-controls="note-dialog">{tr('span','速览','Preview')}</button></article>'''


def render(data, root, out):
    items = [i for i in data['items'] if i.get('status') == 'published' and not i.get('placeholder')]
    cats = sorted(data['categories'], key=lambda c: c['order'])
    labels = {c['id']: c for c in cats}
    entries = ''.join(note_entry(i, labels[i['category']]) for i in items)
    filters = tr('button', '全部', 'All', 'type="button" data-filter="all" aria-pressed="true"')
    for cat in cats:
        filters += tr('button', cat['zh'], cat['en'], f'type="button" data-filter="{cat["id"]}" aria-pressed="false"')
    sections = [('work','项目','Projects'), ('writing','手记','Journal'), ('now','近况','Now'), ('about','关于','About'), ('contact','联系','Contact')]
    nav = ''.join(tr('a', zh, en, f'href="#{ident}"') for ident, zh, en in sections)
    projects = [
        ('parallel-universe', '虚构出版', 'Fiction', '多出来的那一小时', 'The extra hour', '假如一天有 25 个小时，第二天的报纸会登什么？我把这个设定做成了一份可以翻阅、检索和收藏的报纸。', 'What makes tomorrow’s paper in a world with a 25-hour day? I built a newspaper for that world, with stories to browse, search and save.'),
        ('a-share-quant-research', '量化研究', 'Research', '回测里的盲点', 'Blind spots in a backtest', '一条策略跑出好看的曲线时，我最该查哪一行数据？这是我和 AI 核对规则、假设和模拟结果的记录。', 'When a strategy produces a beautiful curve, which row should I check first? My notes on testing rules, assumptions and simulated results with AI.'),
        ('night-video', '影像', 'Film', '五座城市亮灯之后', 'Five cities after dark', '我把五座城市放在同一段夜色里，试着让灯光的变化带着画面往前走。', 'I put five cities into a single night and tried letting their changing light carry the film.')
    ]
    work = []
    for ident, kind, kind_en, title, title_en, desc, desc_en in projects:
        opened = ' open' if not work else ''
        work.append(f'''<details class="project"{opened}><summary>{tr('small',kind,kind_en)}{tr('h3',title,title_en)}<i aria-hidden="true"></i></summary>
        <div class="project-body"><div>{tr('p',desc,desc_en)}<a href="{link(ident)}">{tr('span','读项目手记','Read project notes')}</a></div>
        <img {cover_sources(ident,'(max-width: 720px) 85vw, 410px')} width="960" height="640" loading="lazy" alt=""></div></details>''')
    interests = [
        ('engineering-study','课桌上','At my desk','把错过两次的数学题，从第一步再算一次。','Working through a maths problem I missed twice, starting at the first line.'),
        ('ai-workflow','浏览器里','In my browser','找个能做出来的小想法，也查一查 AI 给的答案。','Trying a small idea I can actually build and checking the answers AI gives me.'),
        ('study-rhythm','跑道边','By the track','合上课本，换上跑鞋，给今天留一点空白。','Closing the textbook, lacing up and leaving part of the day unplanned.')
    ]
    now = ''.join(f'<li><a href="{link(ident)}">{tr("h3",zh,en)}{tr("p",desc,desc_en)}</a></li>' for ident,zh,en,desc,desc_en in interests)
    mail = escape(data['site']['contact']['zh'], quote=True)
    template = (root/'scripts/nightflight.html').read_text()
    css = (root/'scripts/editorial.css').read_text()
    js = '\n'.join((root/'scripts'/name).read_text() for name in ['editorial.js', 'interface_motion.js', 'note_preview.js'])
    template = re.sub(r'\{%([^|]+)\|([^|]+)\|(.+?)%\}', lambda m: tr(*m.groups()), template)
    slots = dict(css=css, js=js, nav=nav, entries=entries, filters=filters, work=''.join(work), now=now, mail=mail, preview_sizes=PREVIEW_SIZES)
    html = re.sub(r'\{\{(\w+)\}\}',lambda m: slots[m[1]],template)
    (out/'index.html').write_text(html)
    (out/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="18" fill="#10172b"/><ellipse cx="32" cy="32" rx="25" ry="8" transform="rotate(-35 32 32)" fill="none" stroke="#b9edcc" stroke-width="4"/><circle cx="32" cy="32" r="10" fill="#c1b7fc"/></svg>')
    rss = ET.Element('rss', version='2.0')
    channel = ET.SubElement(rss, 'channel')
    origin = 'https://young7788-web.github.io'
    for tag, value in [('title', 'Young 的夜航手记'), ('link', origin + '/'),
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
