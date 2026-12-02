(() => {
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const scene = document.querySelector('.orbit-scene');
  const halo = scene.querySelector('.halo');
  let animation;
  function glow(x, y) {
    if (motion.matches || !halo.animate) return;
    const start = getComputedStyle(halo).transform;
    animation?.cancel();
    animation = halo.animate([{transform:start},{transform:'translate(' + x + 'px,' + y + 'px)'}], {duration:220,fill:'forwards'});
  }
  let frame = 0;
  scene.addEventListener('pointermove', event => {
    if (event.pointerType !== 'mouse' || motion.matches || frame) return;
    frame = requestAnimationFrame(() => {
      frame = 0;
      const bounds = scene.getBoundingClientRect();
      glow(((event.clientX - bounds.left) / bounds.width - .5) * 85, ((event.clientY - bounds.top) / bounds.height - .5) * 65);
    });
  });
  scene.addEventListener('pointerleave', () => {cancelAnimationFrame(frame); frame = 0; glow(0,0)});
  motion.addEventListener('change', () => {if (motion.matches) animation?.cancel()});
  if (!('IntersectionObserver' in window)) return;
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      if (!motion.matches && entry.target.animate) {
        entry.target.animate([{opacity:.55,transform:'translateY(.65rem)'},{opacity:1,transform:'none'}],{duration:440,easing:'ease-out'});
      }
      observer.unobserve(entry.target);
    }
  });
  document.querySelectorAll('.timeline li, .about blockquote').forEach(element => observer.observe(element));
})();
