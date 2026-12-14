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


def note_entry(item, category):
    ident = item['id']
    title, summary = item['title'], item['summary']
    keywords = escape(' '.join([*title.values(), *summary.values(), category['zh'], category['en']]), quote=True)
    return f'''<article class="note-card" data-id="{ident}" data-category="{category['id']}" data-search="{keywords}">
      <a href="{link(ident)}"><div class="card-media"><img {cover_sources(ident, '(max-width: 464px) 90vw, (max-width: 700px) 44vw, 29vw')} width="960" height="640" loading="lazy" decoding="async" alt=""></div>
      <div class="note-info"><div class="byline">{tr('span', category['zh'], category['en'], 'class="cat"')}<time datetime="{item['date']}">{item['date']}</time></div>
      {tr('h3', title['zh'], title['en'])}{tr('p', summary['zh'], summary['en'], 'class="row-summary"')}</div></a>
      <button hidden type="button" class="note-preview" aria-haspopup="dialog" aria-controls="note-dialog">{tr('span','速览','Preview')}</button></article>'''


def render(data, root, out):
    items = [i for i in data['items'] if i.get('status') == 'published' and not i.get('placeholder')]
    cats = sorted(data['categories'], key=lambda c: c['order'])
    labels = {c['id']: c for c in cats}
    featured = ('google-cloud-vps', 'engineering-study', 'ai-workflow', 'night-video')
    priority = {ident: index for index, ident in enumerate(featured)}
    journal = sorted(items, key=lambda item: priority.get(item['id'], len(priority)))
    entries = ''.join(note_entry(i, labels[i['category']]) for i in journal)
    filters = tr('button', '全部', 'All', 'type="button" data-filter="all" aria-pressed="true"')
    for cat in cats:
        filters += tr('button', cat['zh'], cat['en'], f'type="button" data-filter="{cat["id"]}" aria-pressed="false"')
    sections = [('work', '项目', 'Work'), ('experience', '经历', 'Experience'),
                ('writing', '文章', 'Writing'), ('about', '联系', 'Contact')]
    nav = ''.join(tr('a', zh, en, f'href="#{ident}"') for ident, zh, en in sections)
    projects = [
        ('website-build', '01', 'WEB · STATIC', '个人网站', 'Personal website',
         '从建站到改版，我把写过的文章和做过的项目整理到一个地方。', 'Building and revising a home for my writing and projects.'),
        ('vps-review', '02', 'LINUX · INFRA', 'VPS 部署与维护', 'VPS setup and maintenance',
         '从选机器、排查连接，到后来把它用顺手。', 'Choosing a server, tracing connection failures and making it useful day to day.'),
        ('briefing-process', '03', 'AI · WORKFLOW', 'AI 晨间简报', 'AI morning briefing',
         '整理每天的新闻和邮件，把需要确认的事情留在台面上。', 'Sorting the news and mail, with unresolved items kept in view.'),
    ]
    work = []
    for idx, (ident, num, tag, zh, en, desc, desc_en) in enumerate(projects):
        sizes = "(max-width: 700px) 92vw, 48vw" if idx == 0 else "(max-width: 700px) 92vw, 44vw"
        cls = 'project project-featured' if idx == 0 else 'project'
        work.append(f'''<li class="{cls}"><a href="{link(ident)}">
        <div class="project-media"><img {cover_sources(ident, sizes)} width="960" height="640" loading="lazy" decoding="async" alt=""></div>
        <div class="project-copy"><span class="item-meta"><span>{num}</span><span class="meta-sep" aria-hidden="true">/</span><span>{tag}</span></span>
        <h3>{tr('span', zh, en)}</h3>{tr('p', desc, desc_en)}
        <span class="project-more">{tr('span','查看项目','View project')}{ARROW}</span></div></a></li>''')
    experience = []
    for num, (ident, zh, en) in enumerate([('engineering-study','电气工程学习','Electrical engineering'),
                                           ('ai-workflow','AI 工作流','AI workflows'),
                                           ('night-video','影像剪辑','Film editing')], start=1):
        item = next(note for note in items if note['id'] == ident)
        experience.append(f'''<li><a href="{link(ident)}">
        <span class="exp-head"><span class="exp-num" aria-hidden="true">0{num}</span>{tr('span',zh,en,'class="experience-topic"')}</span>
        <div>{tr('h3',item['title']['zh'],item['title']['en'])}
        {tr('p',item['summary']['zh'],item['summary']['en'])}</div>
        {ARROW}</a></li>''')
    mail = escape(data['site']['contact']['zh'], quote=True)
    template = (root/'scripts/portfolio.html').read_text()
    css = (root/'scripts/editorial.css').read_text()
    js = '\n'.join((root/'scripts'/name).read_text() for name in [
        'editorial.js', 'note_preview.js', 'portfolio.js',
    ])
    template = re.sub(r'\{%([^|]+)\|([^|]+)\|(.+?)%\}', lambda m: tr(*m.groups()), template)
    slots = dict(css=css, js=js, nav=nav, entries=entries, filters=filters,
                 work=''.join(work), experience=''.join(experience), mail=mail, preview_sizes=PREVIEW_SIZES,
                 preview_cover='/' + cover_files('vps-review')[0],
                 arrow=ARROW, search_icon=SEARCH)
    html = re.sub(r'\{\{(\w+)\}\}',lambda m: slots[m[1]],template)
    (out/'index.html').write_text(html)
    (out/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#a64226"/><path d="M13 15h10l10 16 10-16h10L38 40v12H28V40z" fill="#faf8f3"/><circle cx="51" cy="48" r="4" fill="#faf8f3"/></svg>')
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
