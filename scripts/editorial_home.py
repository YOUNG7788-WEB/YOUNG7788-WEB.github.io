"""Render the bilingual Field Notes home page."""
from datetime import datetime, timezone
from email.utils import format_datetime
from html import escape
import re
import xml.etree.ElementTree as ET

from cover_art import PREVIEW_SIZES, cover_sources


def icon(paths):
    return ('<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true" focusable="false">{paths}</svg>')


ARROW = icon('<path d="M4 12h15m-6-6 6 6-6 6"/>')
DOWN = icon('<path d="M12 4v15m-6-6 6 6 6-6"/>')
SEARCH = icon('<circle cx="10.75" cy="10.75" r="5.75"/><path d="m15 15 4.5 4.5"/>')


def tr(tag, zh, en, attrs=''):
    return f'<{tag} data-zh="{escape(zh, quote=True)}" data-en="{escape(en, quote=True)}" {attrs}>{escape(zh)}</{tag}>'


def link(ident):
    return f'/posts/{ident}.html'


def note_entry(item, category):
    ident = item['id']
    title, summary = item['title'], item['summary']
    keywords = escape(' '.join([*title.values(), *summary.values(), category['zh'], category['en']]), quote=True)
    return f'''<article class="note-card" data-id="{ident}" data-category="{category['id']}" data-search="{keywords}">
      <a href="{link(ident)}"><img {cover_sources(ident, '(max-width: 464px) 90vw, (max-width: 700px) 44vw, 29vw')} width="960" height="640" loading="lazy" decoding="async" alt="">
      <div class="note-info"><div class="byline">{tr('span', category['zh'], category['en'], 'class="cat"')}<time datetime="{item['date']}">{item['date']}</time></div>
      {tr('h3', title['zh'], title['en'])}{tr('p', summary['zh'], summary['en'], 'class="row-summary"')}</div></a>
      <button hidden type="button" class="note-preview" aria-haspopup="dialog" aria-controls="note-dialog">{tr('span','速览','Preview')}</button></article>'''


def render(data, root, out):
    items = [i for i in data['items'] if i.get('status') == 'published' and not i.get('placeholder')]
    cats = sorted(data['categories'], key=lambda c: c['order'])
    labels = {c['id']: c for c in cats}
    featured = ('vps-review', 'briefing-process', 'engineering-study', 'night-talk')
    priority = {ident: index for index, ident in enumerate(featured)}
    journal = sorted(items, key=lambda item: priority.get(item['id'], len(priority)))
    entries = ''.join(note_entry(i, labels[i['category']]) for i in journal)
    filters = tr('button', '全部', 'All', 'type="button" data-filter="all" aria-pressed="true"')
    for cat in cats:
        filters += tr('button', cat['zh'], cat['en'], f'type="button" data-filter="{cat["id"]}" aria-pressed="false"')
    sections = [('work', '项目', 'Projects'), ('writing', '手记', 'Journal'), ('about', '关于', 'About')]
    nav = ''.join(tr('a', zh, en, f'href="#{ident}"') for ident, zh, en in sections)
    projects = [
        ('vps-review', 'VPS 部署与维护', 'VPS setup and maintenance',
         '从选机器、排查连接，到后来把它用顺手。', 'Choosing a server, tracing connection failures and making it useful day to day.'),
        ('briefing-process', 'AI 晨间简报', 'AI morning briefing',
         '整理每天的新闻和邮件，把需要确认的事情留在台面上。', 'Sorting the news and mail, with unresolved items kept in view.'),
        ('website-build', '个人网站', 'This website',
         '记录这个站怎么建起来，又为什么重做。', 'How this site came together and why I rebuilt it.'),
    ]
    work = []
    for ident, zh, en, desc, desc_en in projects:
        work.append(f'''<li class="project">
        <a href="{link(ident)}"><h3>{tr('span', zh, en)}</h3>
        {tr('p', desc, desc_en)}{ARROW}</a></li>''')
    mail = escape(data['site']['contact']['zh'], quote=True)
    template = (root/'scripts/nightflight.html').read_text()
    css = '\n'.join((root/'scripts'/name).read_text() for name in ['editorial.css', 'type.css'])
    js = '\n'.join((root/'scripts'/name).read_text() for name in [
        'editorial.js', 'note_preview.js', 'interface_motion.js', 'portrait_motion.js', 'window_rain.js',
    ])
    template = re.sub(r'\{%([^|]+)\|([^|]+)\|(.+?)%\}', lambda m: tr(*m.groups()), template)
    slots = dict(css=css, js=js, nav=nav, entries=entries, filters=filters,
                 work=''.join(work), mail=mail, preview_sizes=PREVIEW_SIZES,
                 arrow=ARROW, down=DOWN, search_icon=SEARCH)
    html = re.sub(r'\{\{(\w+)\}\}',lambda m: slots[m[1]],template)
    (out/'index.html').write_text(html)
    (out/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#101916"/><path d="M13 16h13v4h-3l10 14 10-14h-4v-4h12v4h-3L35 38v10h6v4H24v-4h6V38L17 20h-4z" fill="#f3f1e7"/><circle cx="49" cy="47" r="4" fill="#dbe992"/></svg>')
    rss = ET.Element('rss', version='2.0')
    channel = ET.SubElement(rss, 'channel')
    origin = 'https://young7788-web.github.io'
    for tag, value in [('title', 'Young 的工作手记'), ('link', origin + '/'),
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
