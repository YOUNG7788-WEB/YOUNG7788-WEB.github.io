"""Add related notes and measure static delivery budgets."""
from pathlib import Path
import gzip,json
from html import escape
from cover_art import cover_files

def optimize(data,out,source_root=None):
 root=Path(source_root) if source_root is not None else Path(__file__).resolve().parent.parent
 budget=json.loads((out/'performance-budget.json').read_text())
 reports={}
 for i in data['items']:
  if i.get('placeholder') or i.get('status')!='published':continue
  compact,large=cover_files(i["id"])
  related=[j for j in data['items'] if j.get('status')=='published' and not j.get('placeholder') and j['id']!=i['id'] and j['category']==i['category']][:2]
  if not related:related=[j for j in data['items'] if j.get('status')=='published' and not j.get('placeholder') and j['id']!=i['id'] and j['category']!='contact'][:2]
  for language, prefix in [('zh', '/'), ('en', '/en/')]:
   path=out/prefix.lstrip('/')/'posts'/f'{i["id"]}.html'
   text=path.read_text()
   heading='Keep reading' if language=='en' else '接着读'
   action='Read next' if language=='en' else '读下一篇'
   cards=''.join(f'<a href="{prefix}posts/{j["id"]}.html"><h3>{escape(j["title"][language])}</h3><span>{action}</span></a>' for j in related)
   section=f'<section class="shell related-notes" aria-label="{heading}"><p>{heading}</p><div class="related-grid">{cards}</div></section>'
   text=text.replace('<div class="shell article-end">',section+'<div class="shell article-end">')
   path.write_text(text)
  reports[i['id']]={'webp_960_bytes':(root/compact).stat().st_size,'webp_1536_bytes':(root/large).stat().st_size}
 html=(out/'index.html').read_text()
 scenes = root/'assets/workbench'
 foreground_bytes = (scenes/'test-leads-820.webp').stat().st_size
 portrait_bytes = (root/'assets/portrait/young-wide-768.webp').stat().st_size
 budget.update(
  design='Field Notes · From workbench to dawn',
  homepage_required_html_bytes=len(html.encode()),
  homepage_gzip_bytes_for_comparison=len(gzip.compress(html.encode())),
  responsive_covers=reports, external_runtime_dependencies=0, homepage_eager_images=3,
  homepage_image_bytes=(scenes/'blue-hour-800.webp').stat().st_size + foreground_bytes + portrait_bytes,
  homepage_large_image_bytes=(scenes/'blue-hour-1664.webp').stat().st_size + foreground_bytes + portrait_bytes,
  delivery_notes=[
   'HTML contains all article titles and summaries; article bodies are static HTML.',
   'System fonts and a self-hosted display font; no external font or script CDN.',
   'The hero ships responsive WebP art, a transparent foreground and a WebP portrait. The work, journal and about artwork loads lazily.',
   'Covers offer 960w and 1536w WebP; localized titles remain in HTML.',
   'No mainland availability assertion without actual mainland-node evidence.',
  ],
 )
 (out/'performance-budget.json').write_text(json.dumps(budget,ensure_ascii=False,indent=2)+'\n')
