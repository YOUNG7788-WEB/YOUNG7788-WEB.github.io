"""Add related notes and measure static delivery budgets."""
from pathlib import Path
import gzip,json
from html import escape

def optimize(data,out,source_root=None):
 root=Path(source_root) if source_root is not None else Path(__file__).resolve().parent.parent
 budget=json.loads((out/'performance-budget.json').read_text())
 manifest=json.loads((out/'publish-manifest.json').read_text())
 reports={}
 for i in data['items']:
  if i.get('placeholder') or i.get('status')!='published':continue
  cover=root/'assets'/'edition'/f'{i["id"]}.webp'
  related=[j for j in data['items'] if j.get('status')=='published' and not j.get('placeholder') and j['id']!=i['id'] and j['category']==i['category']][:2]
  if not related:related=[j for j in data['items'] if j.get('status')=='published' and not j.get('placeholder') and j['id']!=i['id'] and j['category']!='contact'][:2]
  for language, prefix in [('zh', '/'), ('en', '/en/')]:
   path=out/prefix.lstrip('/')/'posts'/f'{i["id"]}.html'
   text=path.read_text()
   heading='Keep reading' if language=='en' else '再翻两页'
   action='Read next ↗' if language=='en' else '读下一篇 ↗'
   cards=''.join(f'<a href="{prefix}posts/{j["id"]}.html"><h3>{escape(j["title"][language])}</h3><span>{action}</span></a>' for j in related)
   section=f'<section class="shell related-notes" aria-label="{heading}"><p>{heading}</p><div class="related-grid">{cards}</div></section>'
   text=text.replace('<div class="shell article-end">',section+'<div class="shell article-end">')
   path.write_text(text)
  reports[i['id']]={'edition_webp_bytes':cover.stat().st_size,'width':768,'height':512}
 html=(out/'index.html').read_text()
 budget.update(homepage_required_html_bytes=len(html.encode()),homepage_gzip_bytes_for_comparison=len(gzip.compress(html.encode())),responsive_covers=reports,external_runtime_dependencies=0,homepage_eager_images=1,homepage_image_bytes=(root/'assets/workbench.webp').stat().st_size,delivery_notes=['HTML contains all article titles and summaries; article bodies are static HTML.','System fonts; no Google Fonts, external script CDN, analytics or third-party API.','Work artwork lazy-loaded; archive artwork lazy-loaded and hidden in list mode.','Each edition shares one lightweight WebP across languages and views; titles remain localized HTML.','No mainland availability assertion without actual mainland-node evidence.'])
 (out/'performance-budget.json').write_text(json.dumps(budget,ensure_ascii=False,indent=2)+'\n')
 (out/'publish-manifest.json').write_text(json.dumps(list(dict.fromkeys(manifest)),ensure_ascii=False))
 return budget
