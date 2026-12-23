(() => {
  const layer=document.querySelector('#portrait-layer'),img=document.querySelector('#portrait-source');
  if(!layer||!img)return;
  const canvas=layer.querySelector('canvas'),toggle=document.querySelector('#portrait-toggle'),replay=document.querySelector('#portrait-replay');
  const ctx=canvas.getContext('2d',{alpha:true}),motion=matchMedia('(prefers-reduced-motion: reduce)');
  const shape=[[0,100],[0,63],[3,60],[12,58],[20,56],[22,52],[23,48],[20,44],[18,40],[18,33],[16,29],[15,24],[15,21],[14,18],[17,15],[15,13],[20,11],[18,10],[23,8],[25,6],[31,5],[35,4],[39,4],[43,2],[46,5],[51,3],[55,5],[60,5],[65,6],[70,7],[75,10],[79,12],[81,15],[84,19],[85,24],[85,28],[84,31],[86,33],[86,37],[83,42],[80,44],[79,46],[82,49],[87,52],[91,55],[95,58],[100,62],[100,100]];
  let points=[],frame=0,start=0,elapsed=0,visible=true,enabled=true,finished=true,paused=false;
  const clamp=x=>Math.max(0,Math.min(1,x)),ease=x=>1-Math.pow(1-clamp(x),3);
  const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
  // A deterministic, stratified sample of the actual illustration; not generative facial replacement.
  let seed=18731;function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
  function sample(){
    if(points.length||!ctx)return;
    const tmp=document.createElement('canvas');tmp.width=86;tmp.height=153;
    const a=tmp.getContext('2d',{willReadFrequently:true});a.save();a.beginPath();
    shape.forEach(([x,y],i)=>a[i?'lineTo':'moveTo'](x*.86,y*1.53));a.closePath();a.clip();a.drawImage(img,0,0,86,153);a.restore();
    const pixels=a.getImageData(0,0,86,153).data;
    seed=18731;
    for(let y=0;y<153;y++)for(let x=0;x<86;x++){
      const i=4*(y*86+x),alpha=pixels[i+3]/255;if(alpha<.5)continue;
      const fx=(x+.5+(random()-.5)*.55)/86,fy=(y+.5+(random()-.5)*.55)/153;
      const r=pixels[i],g=pixels[i+1],b=pixels[i+2];
      points.push({x:fx,y:fy,c:'rgb('+r+','+g+','+b+')',angle:random()*Math.PI*2,dist:.12+random()*.51,
        trail:random(),delay:.05+random()*.24,alpha:alpha*(1-smooth((fy-.83)/.17))});
    }
  }
  function finish(){cancelAnimationFrame(frame);frame=0;finished=true;layer.classList.remove('is-forming');img.style.opacity='';replay.disabled=!enabled||motion.matches;ctx?.clearRect(0,0,canvas.width,canvas.height)}
  function paint(t){
    const rect=layer.getBoundingClientRect(),ir=img.getBoundingClientRect();if(!rect.width||!rect.height)return;
    const d=window.devicePixelRatio||1,w=rect.width,h=rect.height;
    const cw=Math.round(w*d),ch=Math.round(h*d);if(canvas.width!==cw||canvas.height!==ch){canvas.width=cw;canvas.height=ch}
    ctx.setTransform(d,0,0,d,0,0);ctx.clearRect(0,0,w,h);
    const ix=ir.left-rect.left,iy=ir.top-rect.top,scale=ir.width/86;
    const solid=smooth((t-2.0)/.85);img.style.opacity=String(solid);
    for(const p of points){
      const q=ease((t-p.delay*2.4)/2.2),rem=1-q;
      const arc=p.angle+rem*(.55+p.trail*.8);
      const x=ix+p.x*ir.width+Math.cos(arc)*p.dist*w*rem;
      const y=iy+p.y*ir.height+Math.sin(arc)*p.dist*h*rem+(rem*.08*h);
      const size=Math.max(.65,scale*(.40+.65*q))*(.78+p.trail*.44);
      ctx.globalAlpha=clamp(p.alpha*smooth(t/.28)*(1-solid*.95)*(.45+.55*q));
      ctx.fillStyle=p.c;ctx.fillRect(x-size/2,y-size/2,size,size);
    }
    ctx.globalAlpha=1;
  }
  function loop(now){frame=0;if(finished||!enabled||!visible||document.hidden||paused)return;
    if(!start)start=now;const t=elapsed+(now-start)/1000;paint(t);
    if(t>=2.9)finish();else frame=requestAnimationFrame(loop)
  }
  function suspend(){if(start){elapsed+=(performance.now()-start)/1000;start=0}cancelAnimationFrame(frame);frame=0}
  function resume(){if(!frame&&!finished&&enabled&&visible&&!document.hidden&&!paused)frame=requestAnimationFrame(loop)}
  function play(){
    if(!enabled)return;
    if(motion.matches||paused||!ctx||!img.complete||!img.naturalWidth){finish();return}
    try{sample()}catch{finish();return}
    if(!points.length){finish();return}
    suspend();finished=false;elapsed=0;start=0;layer.classList.add('is-forming');img.style.opacity='0';paint(0);resume()
  }
  toggle.hidden=false;replay.hidden=false;
  toggle.addEventListener('click',()=>{enabled=!enabled;layer.hidden=!enabled;toggle.setAttribute('aria-pressed',String(enabled));replay.disabled=!enabled||motion.matches;if(!enabled)finish();else if(!motion.matches)play()});
  replay.addEventListener('click',()=>{if(enabled){if(paused&&!motion.matches)window.FilmBackground?.play();play()}});
  window.addEventListener('filmchange',e=>{paused=e.detail.paused;if(paused){if(!finished&&elapsed===0&&!start)finish();else suspend()}else resume()});
  document.addEventListener('visibilitychange',()=>document.hidden?suspend():resume());
  if('IntersectionObserver'in window)new IntersectionObserver(([e])=>{visible=e.isIntersecting;visible?resume():suspend()},{threshold:.02}).observe(layer);
  motion.addEventListener?.('change',()=>{if(motion.matches)finish();replay.disabled=!enabled||motion.matches});
  if(motion.matches)finish();else if(img.complete&&img.naturalWidth)play();else img.addEventListener('load',play,{once:true});
  img.addEventListener('error',()=>{layer.hidden=true;toggle.hidden=true;replay.hidden=true;finish()},{once:true});
})();
