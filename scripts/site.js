(() => {
'use strict';
const root=document.documentElement;
const scheme=matchMedia('(prefers-color-scheme: dark)');let pref;try{pref=localStorage.getItem('young-theme')}catch{} root.classList.toggle('dark',pref?pref==='dark':scheme.matches);scheme.addEventListener('change',e=>{if(!pref){root.classList.toggle('dark',e.matches);updateTheme()}});
const english=root.lang==='en';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
root.classList.add('js');
const themeBtn=$('#theme');
function updateTheme(){
  const dark=root.classList.contains('dark');
  $('meta[name="theme-color"]')?.setAttribute('content',dark?'#131c24':'#f7f6ef');
  if(themeBtn){
    themeBtn.hidden=false;
    themeBtn.textContent=english?(dark?'Light':'Dark'):(dark?'浅色':'深色');
    themeBtn.setAttribute('aria-pressed',String(dark));
    themeBtn.setAttribute('aria-label',english?(dark?'Switch to light mode':'Switch to dark mode'):(dark?'切换到浅色模式':'切换到深色模式'));
  }
}
updateTheme();
themeBtn?.addEventListener('click',()=>{
  const dark=root.classList.toggle('dark');pref=dark?'dark':'light';
  try{localStorage.setItem('young-theme',dark?'dark':'light')}catch{}
  updateTheme();
});
const progress=$('.progress'),back=$('.back-top');let queued=false;
function track(){const range=root.scrollHeight-innerHeight;if(progress)progress.style.transform='scaleX('+Math.max(0,Math.min(1,range>0?scrollY/range:0))+')';if(back)back.hidden=scrollY<520;queued=false;}
addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(track);}},{passive:true});addEventListener('resize',track,{passive:true});track();
back?.addEventListener('click',()=>scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}));
function imageState(img){if(img.complete&&img.currentSrc&&img.naturalWidth===0)img.hidden=true;}
document.addEventListener('error',e=>{if(e.target instanceof HTMLImageElement)e.target.hidden=true;},true);$$('img').forEach(imageState);
const toc = $('.toc');
if (toc) {
  const singleColumn = matchMedia('(max-width: 60rem)');
  const updateContents = () => { toc.open = !singleColumn.matches; };
  updateContents();
  singleColumn.addEventListener('change', updateContents);
  $('a[href="#contents"]')?.addEventListener('click', () => { toc.open = true; });
  toc.addEventListener('click', event => {
    if (singleColumn.matches && event.target.closest('a')) toc.open = false;
  });
}
$$('.copy-code').forEach(button=>button.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(button.parentElement.querySelector('code').textContent);button.textContent=english?'Copied':'已复制';}catch{button.textContent=english?'Select the code to copy it':'请长按代码复制';}setTimeout(()=>button.textContent=english?'Copy':'复制',1800);}));
if(toc&&'IntersectionObserver' in window){const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(!entry.isIntersecting)return;$$('.toc a').forEach(a=>{if(a.hash==='#'+entry.target.id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});});},{rootMargin:'-8% 0px -65% 0px'});$$('.story h2').forEach(h=>observer.observe(h));}
})();
