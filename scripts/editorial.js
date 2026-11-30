(()=>{'use strict';const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];let lang=new URLSearchParams(location.search).get('lang')==='en'?'en':'zh',filter='all',expanded=false,extended=null,indexPromise=null;const groups={learning:['study_feelings','study_review'],making:['ai','creative'],living:['personal','travel']};const rows=$$('.article-row'),search=$('#search'),more=$('#load-more'),count=$('#result-count'),empty=$('#empty');const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;try{if(localStorage.getItem('young-theme')==='dark')document.body.classList.add('dark')}catch{}function themeLabel(){const dark=document.body.classList.contains('dark');$('#theme').setAttribute('aria-pressed',String(dark));$('#theme').textContent=lang==='zh'?(dark?'☼ 日光':'☾ 夜读'):(dark?'☼ Light':'☾ Dark');}themeLabel();$('#theme').addEventListener('click',()=>{document.body.classList.toggle('dark');themeLabel();try{localStorage.setItem('young-theme',document.body.classList.contains('dark')?'dark':'light')}catch{}});function apply(){let matches=0,visible=0;const query=search.value.trim().toLocaleLowerCase();for(const row of rows){const category=row.dataset.category;const match=(filter==='all'||category===filter||(groups[filter]||[]).includes(category))&&(row.dataset.search+' '+(extended?.[row.dataset.id]?.[lang==='en'?'text_en':'text']||'')).toLocaleLowerCase().includes(query);if(match)matches++;const show=match&&(expanded||filter!=='all'||query||visible<6);row.hidden=!show;if(show)visible++;}empty.hidden=matches!==0;count.textContent=lang==='zh'?`显示 ${visible} / ${matches} 篇记录`:`SHOWING ${visible} OF ${matches} NOTES`;more.hidden=filter!=='all'||!!query||matches<=6;more.setAttribute('aria-expanded',String(expanded));more.textContent=lang==='zh'?(expanded?'收起部分记录 ↑':`展开全部 ${matches} 篇记录 ↓`):(expanded?'Show fewer ↑':`Show all ${matches} notes ↓`);$$('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===filter)));}function setLanguage(){
 document.documentElement.lang=lang==='zh'?'zh-CN':'en';
 $$('[data-zh][data-en]').forEach(element=>element.textContent=element.dataset[lang]);
 $$('a[href]').forEach(link=>{
  const path=link.getAttribute('href');
  if(/^\/(?:en\/)?(?:posts\/[a-z0-9-]+\.html|lite\.html)$/.test(path)){
   link.setAttribute('href',(lang==='en'?'/en':'')+path.replace(/^\/en\//,'/'));
  }
 });
 $$('img[data-image-en]').forEach(cover=>{
  const src=lang==='en'?cover.dataset.imageEn:cover.dataset.imageZh;
  if(cover.getAttribute('src')!==src)cover.setAttribute('src',src);
 });
 $('#language').textContent=lang==='zh'?'EN / 中':'中 / EN';
 search.placeholder=lang==='zh'?'找一篇手记，或一个你也好奇的问题…':'Find a note or a shared curiosity…';
 search.setAttribute('aria-label',lang==='zh'?'搜索手记':'Search notes');
 themeLabel();
 apply();
}
$('#language').addEventListener('click',()=>{
 lang=lang==='zh'?'en':'zh';
 const url=new URL(location.href);
 url.searchParams.set('lang',lang);
 history.replaceState(null,'',url);
 setLanguage();
});
if(lang==='en')setLanguage();
const menu=$('#menu'),nav=$('#mainnav');function closeMenu(){nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.textContent='☰'}menu.addEventListener('click',()=>{const open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));menu.textContent=open?'×':'☰'});$$('#mainnav a').forEach(a=>a.addEventListener('click',closeMenu));document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()});$$('[data-filter]').forEach(button=>button.addEventListener('click',()=>{filter=button.dataset.filter;expanded=false;apply()}));$$('[data-group]').forEach(link=>link.addEventListener('click',()=>{filter=link.dataset.group;expanded=false;apply()}));function loadIndex(){if(!indexPromise){search.setAttribute('aria-busy','true');indexPromise=fetch('/search-index.json').then(r=>{if(!r.ok)throw Error('Search unavailable');return r.json()}).then(data=>{extended=Object.fromEntries(data.map(i=>[i.id,i]));apply()}).catch(()=>{}).finally(()=>search.removeAttribute('aria-busy'));}return indexPromise;}search.addEventListener('focus',loadIndex,{once:true});search.addEventListener('input',()=>{expanded=false;apply();if(search.value.trim())loadIndex()});$$('[data-view]').forEach(button=>button.addEventListener('click',()=>{$('#article-list').classList.toggle('archive',button.dataset.view==='archive');$$('[data-view]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)))}));more.addEventListener('click',()=>{expanded=!expanded;apply();if(!expanded)$('#writing').scrollIntoView({behavior:reduce?'auto':'smooth'})});apply();if('IntersectionObserver'in window){const observer=new IntersectionObserver(entries=>{for(const entry of entries){if(!entry.isIntersecting)continue;$$('#mainnav a').forEach(a=>{if(a.hash==='#'+entry.target.id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')})}},{rootMargin:'-15% 0px -65% 0px'});$$('main section[id], #now').forEach(s=>observer.observe(s));}})();
