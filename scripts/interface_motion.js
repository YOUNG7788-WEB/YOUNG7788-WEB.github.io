(() => {
  const mast = document.querySelector('.mast');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const scenes = Array.from(document.querySelectorAll('[data-scene]'), scene => ({
    scene,
    background: scene.querySelector('[data-depth="background"]'),
    foreground: scene.querySelector('[data-depth="foreground"]'),
  }));
  const clamp = value => Math.min(1, Math.max(0, value));
  let frame = 0;

  function update() {
    frame = 0;
    mast.classList.toggle('is-scrolled', window.scrollY > 36);
    const height = window.innerHeight;
    for (const {scene, background, foreground} of scenes) {
      if (reduced.matches) {
        background.style.removeProperty('--shift');
        foreground?.style.removeProperty('--shift');
        continue;
      }
      const bounds = scene.getBoundingClientRect();
      if (bounds.bottom <= 0 || bounds.top >= height) continue;
      const hero = scene.dataset.scene === 'hero';
      const progress = hero ? clamp(-bounds.top / bounds.height) : clamp((height - bounds.top) / (height + bounds.height));
      const span = Math.min(64, bounds.height * .085);
      const offset = hero ? span * progress : span * (progress - .5);
      background.style.setProperty('--shift', offset.toFixed(1) + 'px');
      foreground?.style.setProperty('--shift', (-offset * 2.15).toFixed(1) + 'px');
    }
  }

  function schedule() {
    if (!frame) frame = requestAnimationFrame(update);
  }

  window.addEventListener('scroll', schedule, {passive: true});
  window.addEventListener('resize', schedule, {passive: true});
  window.addEventListener('pageshow', schedule);
  reduced.addEventListener('change', schedule);
  update();
})();
