from cover_art import CARD_SIZES, PREVIEW_SIZES, cover_sources
from html import escape as e
from datetime import datetime,timezone
from email.utils import format_datetime
import xml.etree.ElementTree as ET

def render(data,root,out):
 css=(root/'scripts/editorial.css').read_text();js=(root/'scripts/editorial.js').read_text()+'\n'+(root/'scripts/interface_motion.js').read_text()+'\n'+(root/'scripts/note_preview.js').read_text()
 items=[i for i in data['items'] if not i.get('placeholder') and i.get('status')=='published'];byid={i['id']:i for i in items}
 cats=sorted(data['categories'],key=lambda c:c.get('order',0));labels={c['id']:c for c in cats}
 latest=max(i.get('date','') for i in items)
 def tr(tag,zh,en,attrs=''):
  return f'<{tag} data-zh="{e(zh,quote=True)}" data-en="{e(en,quote=True)}" {attrs}>{e(zh)}</{tag}>'
 def link(ident):return '/posts/'+ident+'.html'
 nav=''.join(tr('a',zh,en,f'href="#{ident}"') for ident,zh,en in [('work','项目','Work'),('writing','手记','Notes'),('now','此刻','Now'),('about','关于','About'),('contact','联系','Contact')])
 filters=tr('button','全部手记','All notes','type="button" data-filter="all" aria-pressed="true"')
 for c in cats:
  count=sum(i['category']==c['id'] for i in items)
  filters+=f'<button type="button" data-filter="{c["id"]}" aria-pressed="false"><span><i class="seed" aria-hidden="true"></i>{tr("span",c["zh"],c["en"])}</span><b>{count:02d}</b></button>'
 # Provide all content in HTML. JavaScript progressively shows the first six.
 entries=[]
 for i in items:
  cat=labels[i['category']];minutes=max(1,(len(i['body']['zh'])+449)//450)
  keywords=' '.join([i['title']['zh'],i['title']['en'],i['summary']['zh'],cat['zh']])
  date=i.get('date','')
  minutes_en=max(1,(len(i['body']['en'].split())+219)//220)
  entries.append(f"""
  <article class="note-card" data-category="{i['category']}" data-id="{i['id']}" data-search="{e(keywords,quote=True)}">
  <a class="article-row" href="{link(i['id'])}">
  <div class="note-picture"><img {cover_sources(i['id'], CARD_SIZES)} width="960" height="640" loading="lazy" decoding="async" alt=""></div>
  <div class="entry-line">{tr('span',cat['zh'],cat['en'],'class="cat"')}<time datetime="{date}">{date.replace('-','.')}</time>
  {tr('span',f'约 {minutes} 分钟',f'{minutes_en} min read','class="reading-time"')}</div>
  {tr('h3',i['title']['zh'],i['title']['en'])}
  {tr('p',i['summary']['zh'],i['summary']['en'],'class="row-summary"')}
  <span class="row-arrow" aria-hidden="true">↗</span></a>
  <button type="button" class="note-preview" aria-haspopup="dialog" aria-controls="note-dialog" hidden>
  {tr('span','快速预览','Quick view')} <span aria-hidden="true">＋</span></button>
  </article>""")
 project_notes=[]
 specs=[('parallel-universe','平行宇宙报社','Parallel Universe Press','创作实验 / 与 AI 协作','CREATIVE / WITH AI','把一个“25 小时世界”的设定，做成可以阅读、搜索和收藏的报纸。','A fictional 25-hour world, made into a newspaper you can read, search and save.'),('vps-review','两台 VPS 的折腾记录','Learning to care for two VPSs','部署与维护 / 过程记录','SERVERS / FIELD NOTES','从开通到连接、线路、备份与维护，把遇到的问题逐个记下来。','Notes on setup, connectivity, backups and the less glamorous work of maintenance.'),('website-build','这座不断改版的小站','This ever-changing little site','个人网站 / 迭代记录','WEB / ITERATIONS','关于网页怎样从“能打开”，走到手机上也愿意读。','From a page that loads to a place worth reading on a phone.')]
 for ident,zh,en,kz,ke,desc,descen in specs:
  i=byid[ident]
  project_notes.append(f'<a class="project-note" href="{link(ident)}"><img {cover_sources(i['id'], '83px')} width="83" height="66" loading="lazy" decoding="async" alt=""><div>{tr("span",kz,ke,"class=\"small-label\"")}{tr("h3",zh,en)}{tr("p",desc,descen)}</div><span class="arrow" aria-hidden="true">↗</span></a>')
 q=byid['a-share-quant-research']
 html=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#f2eee4"><meta name="description" content="{e(data['site']['description']['zh'])}"><title>Young 的手记 · 在工程与好奇心之间</title><link rel="canonical" href="https://young7788-web.github.io/"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="alternate" type="application/rss+xml" title="Young 的数字花园" href="https://young7788-web.github.io/feed.xml"><style>{css}</style></head><body><a class="skip" href="#main">跳到正文</a><header class="top"><div class="shell top-inner"><a class="brand" href="#home" aria-label="Young 首页"><span class="brand-mark" aria-hidden="true">y</span>Young{tr('small','的手记',' / Notebook')}</a><nav class="nav" id="mainnav" aria-label="主导航">{nav}</nav><div class="utility"><button id="language" type="button" aria-label="切换中英文">EN / 中</button><button id="theme" type="button" class="theme" aria-label="切换深浅主题" aria-pressed="false">☾ 夜读</button><button id="menu" type="button" class="menu" aria-label="展开导航" aria-controls="mainnav" aria-expanded="false">☰</button></div></div></header><main class="shell" id="main">
<section class="hero" id="home"><div class="hero-copy">
{tr('p','你好，我是 Young。','Hi, I’m Young.','class="intro"')}
<h1>{tr('span','做过的事，','Things I’ve tried,')}{tr('span','慢慢记。','notes I’ve kept.','class="under"')}</h1>
{tr('p','我在北方某本科高校读电气工程及其自动化。这里放我做过的项目、算错的题，还有试过才弄懂的东西。','I study electrical engineering and automation at a university in northern China. Here are the projects I’ve made, the problems I’ve got wrong, and the things I only understood by trying.','class="hero-description"')}
<div class="hero-actions">
<a class="button" href="#writing">{tr('span','翻翻我的手记','Browse the notes')}<span aria-hidden="true">↗</span></a>
<a class="text-link" href="#work">{tr('span','看看做过的事','Explore my work')}<span aria-hidden="true">↓</span></a>
</div></div>
<figure class="hero-avatar">
<img src="/assets/portrait/young-540.webp"
     srcset="/assets/portrait/young-540.webp 540w, /assets/portrait/young-1080.webp 1080w, /assets/portrait/young-2160.webp 2160w"
     sizes="(max-width: 680px) min(100vw - 28px, 338px), 360px"
     width="540" height="960" decoding="async" fetchpriority="high" alt="Young">
<figcaption><a href="/assets/portrait/young-2160.webp">{tr('span','查看 4K 头像','View 4K portrait')} ↗</a></figcaption>
</figure></section>
<section class="section" id="writing">
<span id="collection" class="section-alias" aria-hidden="true"></span>
<div class="section-head">{tr('h2','手记书架','The notebook shelf')}<a class="more" href="/lite.html">{tr('span','纯文字目录','Text-only index')} ↗</a></div>
<div class="shelf-tools">
<label class="searchbox"><span aria-hidden="true">⌕</span><input type="search" id="search" aria-label="搜索手记" placeholder="搜索手记…"></label>
<div class="view-switch" role="group" aria-label="文章展示方式">
<button type="button" data-view="archive" aria-pressed="true">{tr('span','封面','Covers')}</button>
<button type="button" data-view="list" aria-pressed="false">{tr('span','列表','List')}</button>
</div></div>
<div class="garden-map" aria-label="按主题筛选">{filters}</div>
<div class="article-list archive" id="article-list">{''.join(entries)}</div>
{tr('p','没有找到这篇手记，换个词试试。','No matching notes. Try another word.','class="empty" id="empty" hidden')}
<div class="shelf-end"><p class="count" id="result-count" aria-live="polite">{len(items)} 篇公开记录</p>
<button class="load-more" type="button" id="load-more" aria-controls="article-list" aria-expanded="false" hidden>展开全部记录 ↓</button></div>
</section>
<section class="section" id="work"><span class="section-alias" id="explore" aria-hidden="true"></span><div class="section-head"><div>{tr('h2','把过程也留下来。','Keep the process, too.')}</div><a class="more" href="#writing" data-group="making">{tr('span','更多动手记录','More making notes')} ↗</a></div><div class="work-grid"><a class="feature-work" href="{link(q['id'])}"><div class="feature-picture"><img {cover_sources(q['id'], '(max-width: 680px) calc(100vw - 28px), (max-width: 880px) 56vw, (max-width: 1280px) 61vw, 760px')} width="480" height="320" loading="lazy" decoding="async" alt=""></div><div class="feature-copy">{tr('span','01 · 规则 / 数据 / 回测','01 · RULES / DATA / BACKTESTS','class="small-label"')}{tr('h3','先核对数据，再相信回测。','Check the data before trusting the backtest.')}{tr('p','一次 A 股量化研究的过程记录：和 AI 一起整理规则，检查数据与假设，再复盘那些没有按愿望发展的结果。','A record of researching A-share strategies with AI: making rules explicit, checking data and assumptions, and reviewing results that did not follow the plan.')}<div class="project-foot">{tr('span','规则整理 · 数据核对 · 虚拟回测','Rules · Data checks · Simulated backtests','class="role"')}{tr('span','读研究过程 ↗','Read the process ↗')}</div></div></a><div class="project-stack">{''.join(project_notes)}</div></div>{tr('p','每个入口都通向过程记录：做了什么、卡在哪里、后来怎么改。','Each link leads to the process: what I tried, what went wrong, and what changed.','class="work-note"')}</section>
<section class="section" id="about"><div class="now-about"><div class="about-block">{tr('h2','还在学，也还在试。','Still learning. Still trying.')}{tr('p',data['site']['about']['zh'],data['site']['about']['en'])}{tr('p','我不想把“正在学”包装成“精通”。比起一张漂亮的技能清单，我更想留下：一道题怎样想通，一个点子怎样落地，哪里做错了，下次怎么试。','I do not want to dress up learning as mastery. I would rather show how a question became clear, how an idea became real, what went wrong, and what I will try next.')}<a class="text-link" href="{link('my-path')}">{tr('span','我现在在学什么','What I am learning')} ↗</a><p class="signature">Young, still figuring things out.</p></div><div class="now-block" id="now">{tr('h2','此刻，留在纸上的关注。','What has my attention.')}<a class="now-item" href="{link('my-path')}">{tr('strong','学习，回到基本功','Learning, back to the basics')}{tr('small','数学、电路、控制。把“好像懂了”变成能自己解释、自己动手。','Math, circuits and control. From recognition to explaining and doing it myself.')}</a><a class="now-item" href="{link('ai-workflow')}">{tr('strong','AI，拿来做一点东西','Using AI to make something')}{tr('small','从想法到能打开的网站，也认真核对它说得对不对。','From an idea to a website you can open, while checking what the model gets wrong.')}</a><a class="now-item" href="{link('study-rhythm')}">{tr('strong','生活，留一点空白','Life, with room to breathe')}{tr('small','课本、跑鞋、电影和 F1。学习之外，也好好过日子。','Textbooks, running shoes, films and F1. A life beyond studying.')}</a><p class="now-date">{tr('span','依据最近公开手记整理','From the latest published notes')} / {latest.replace('-','.')}</p></div></div></section>
<section class="contact" id="contact"><div class="contact-inner"><div>{tr('h2','如果你也有一点好奇。','If you are curious, too.')}{tr('p','学工程、玩 AI，或者有一个想一起折腾的小点子，都可以聊。你可以从一篇手记里的问题开始，也可以只说声你好。','Engineering, AI, or a small idea to try together—I would be happy to talk. Start with a question from a note, or just say hello.')}</div><a class="button" href="mailto:{e(data['site']['contact']['zh'])}">{tr('span','写封邮件给我','Write me a letter')} ↗</a></div><div class="contact-links"><a href="mailto:{e(data['site']['contact']['zh'])}">{e(data['site']['contact']['zh'])}</a><a href="https://github.com/YOUNG7788-WEB" target="_blank" rel="noopener noreferrer">GitHub ↗</a><a href="https://young7788-web.github.io/feed.xml">RSS ↗</a><a href="/lite.html">{tr('span','省流阅读','Text-only index')} ↗</a></div></section></main>
<dialog id="note-dialog" class="note-dialog" aria-labelledby="preview-title">
 <div class="preview-head">
  <output id="preview-position"></output>
  <button id="preview-close" type="button" autofocus>{tr('span','关闭','Close')} <span aria-hidden="true">×</span></button>
 </div>
 <div class="preview-layout">
  <div class="preview-art"><img id="preview-image" sizes="{PREVIEW_SIZES}" width="960" height="640" alt=""></div>
  <div class="preview-copy">
   <p id="preview-meta"></p><h2 id="preview-title"></h2><p id="preview-summary"></p>
   <a id="preview-read" class="button" href="/lite.html">{tr('span','阅读全文','Read article')} ↗</a>
  </div>
 </div>
 <div class="preview-nav">
  <button id="preview-previous" type="button">← {tr('span','上一篇','Previous')}</button>
  <button id="preview-next" type="button">{tr('span','下一篇','Next')} →</button>
 </div>
</dialog><footer class="shell"><span>© 2026 Young</span>{tr('span','在工程与好奇心之间，慢慢生长。','Growing slowly, between engineering and curiosity.','class="footer-note"')}<a href="#home" class="footer-top">{tr('span','回到页首','Back to top')} ↑</a></footer><script>{js}</script></body></html>'''
 (out/'index.html').write_text(html,encoding='utf-8')
 (out/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#dce99c"/><text x="32" y="46" text-anchor="middle" fill="#172625" font-family="Georgia,serif" font-style="italic" font-size="52">y</text></svg>')
 # A public, backend-free way for readers to return to new notes.
 rss=ET.Element('rss',version='2.0');channel=ET.SubElement(rss,'channel')
 for tag,value in [('title','Young 的数字花园'),('link','https://young7788-web.github.io/'),('description',data['site']['description']['zh']),('language','zh-CN')]:ET.SubElement(channel,tag).text=value
 for i in sorted(items,key=lambda x:x.get('date',''),reverse=True):
  item=ET.SubElement(channel,'item');url='https://young7788-web.github.io'+link(i['id'])
  for tag,value in [('title',i['title']['zh']),('link',url),('guid',url),('description',i['summary']['zh']),('pubDate',format_datetime(datetime.strptime(i['date'],'%Y-%m-%d').replace(tzinfo=timezone.utc)))]:ET.SubElement(item,tag).text=value
 ET.ElementTree(rss).write(out/'feed.xml',encoding='utf-8',xml_declaration=True)
