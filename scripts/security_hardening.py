"""Add an automatically hashed CSP to each generated HTML page."""
from pathlib import Path
import base64,gzip,hashlib,json,re
from html import escape

SCRIPT=re.compile(r'<script\b([^>]*)>([\s\S]*?)</script\s*>',re.I)

def policy_for(html):
    hashes=[]
    for attributes,code in SCRIPT.findall(html):
        if re.search(r'\bsrc\s*=',attributes,re.I):
            raise ValueError('Generated pages must not depend on external script files')
        value="'sha256-"+base64.b64encode(hashlib.sha256(code.encode('utf-8')).digest()).decode()+"'"
        if value not in hashes:hashes.append(value)
    scripts=' '.join(hashes) if hashes else "'none'"
    allowed_videos = [
        "https://github.com/YOUNG7788-WEB/YOUNG7788-WEB.github.io/releases/download/chasing-the-night-2026/chasing-the-night-1080p.mp4",
        "https://github.com/YOUNG7788-WEB/YOUNG7788-WEB.github.io/releases/download/pelican-evening-ride-2026/pelican-evening-ride-1080p.mp4",
    ]
    matched_videos = [u for u in allowed_videos if u in html] if '<video ' in html else []
    media = ["media-src " + " ".join(matched_videos) + " https://release-assets.githubusercontent.com https://objects.githubusercontent.com"] if matched_videos else []
    return "; ".join([
        "default-src 'none'",'script-src '+scripts,"script-src-attr 'none'",
        "style-src 'self' 'unsafe-inline'","img-src 'self' data:",
        "font-src 'self'","connect-src 'self'","object-src 'none'",
        "base-uri 'none'","form-action 'none'","frame-src 'none'",
        "worker-src 'none'","manifest-src 'self'",'upgrade-insecure-requests'
    ] + media)

def harden_page(html):
    html=re.sub(r'<meta\b[^>]*(?:http-equiv=[\"\']Content-Security-Policy[\"\']|name=[\"\']referrer[\"\'])[^>]*>','',html,flags=re.I)
    policy=policy_for(html)
    tags='<meta http-equiv="Content-Security-Policy" content="'+escape(policy,quote=True)+'"><meta name="referrer" content="no-referrer"><meta name="robots" content="noindex,nofollow,noarchive">'
    html,n=re.subn(r'(<meta\s+charset=[\"\']?utf-8[\"\']?\s*>)',lambda m:m[1]+tags,html,count=1,flags=re.I)
    if n!=1:raise ValueError('Missing charset declaration')
    return html

def harden(out):
    out=Path(out);manifest=json.loads((out/'publish-manifest.json').read_text())
    missing='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>找不到页面 · Young</title><style>*{box-sizing:border-box}body{margin:0;padding:20px;background:#faf8f4;color:#1e1d1a;font:16px/1.7 system-ui}main{max-width:640px;margin:12vh auto;padding:clamp(24px,7vw,60px);background:#f1ede4;color:#1e1d1a;border-top:4px solid #9e4125;border-radius:16px}code,a{color:#9e4125}h1{font-family:Georgia,"Songti SC",serif;font-size:clamp(30px,8vw,52px);line-height:1.12;margin:12px 0}nav{display:flex;gap:18px;flex-wrap:wrap;margin-top:22px}nav a{display:inline-flex;align-items:center;min-height:44px}@media(prefers-color-scheme:dark){body{background:#161513;color:#f4f2ec}main{background:#201e1b;color:#f4f2ec;border-top-color:#f2a183}code,a{color:#f2a183}}</style></head>
<body><main><code>404</code><h1>找不到这一页。</h1><p lang="en">This page could not be found.</p><nav><a href="/index.html">返回首页</a><a href="/index.html?lang=en" lang="en">English home</a><a href="/lite.html">纯文字目录</a></nav></main></body></html>'''
    (out/'404.html').write_text(missing,encoding='utf-8')
    if '404.html' not in manifest:manifest.append('404.html')
    (out/'publish-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False))
    count=0
    for name in manifest:
        if name.endswith('.html'):
            p=out/name;p.write_text(harden_page(p.read_text()),encoding='utf-8');count+=1
    budget=json.loads((out/'performance-budget.json').read_text());raw=(out/'index.html').read_bytes()
    budget.update(homepage_required_html_bytes=len(raw),homepage_gzip_bytes_for_comparison=len(gzip.compress(raw)),lite_index_html_bytes=(out/'lite.html').stat().st_size,csp_protected_pages=count)
    for ident in budget['article_html_bytes']:
        budget['article_html_bytes'][ident]=(out/'posts'/f'{ident}.html').stat().st_size
    (out/'performance-budget.json').write_text(json.dumps(budget,ensure_ascii=False,indent=2)+'\n')
    return count
