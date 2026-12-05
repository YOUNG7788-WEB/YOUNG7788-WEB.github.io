(() => {
  if (!window.matchMedia || !window.requestAnimationFrame) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const root = document.documentElement;
  const figure = document.querySelector('.hero-art');
  const photo = figure.querySelector('img');
  const canvas = figure.querySelector('canvas');
  const replay = document.querySelector('#replay-intro');
  const context = canvas.getContext('2d');
  let frame = 0, deadline = 0, run = 0;

  function resetIntro() {
    run++;
    cancelAnimationFrame(frame);
    clearTimeout(deadline);
    figure.classList.remove('is-developing');
    photo.style.removeProperty('opacity');
    canvas.style.removeProperty('opacity');
  }

  async function develop() {
    resetIntro();
    if (reduced.matches || !context || !photo.decode) return;

    const current = run;
    figure.classList.add('is-developing');
    // If a slow image stalls, keep the regular hero available.
    deadline = setTimeout(resetIntro, 2700);
    try {
      await photo.decode();
      if (current !== run || reduced.matches) return;
      const width = figure.clientWidth;
      const height = figure.clientHeight;
      if (!width || !height) return resetIntro();

      const columns = Math.min(172, Math.ceil(width / 3.3));
      const rows = Math.ceil(columns * height / width);
      const sampler = document.createElement('canvas');
      sampler.width = columns;
      sampler.height = rows;
      const pixels = sampler.getContext('2d', {willReadFrequently: true});
      pixels.drawImage(photo, 0, 0, columns, rows);
      const data = pixels.getImageData(0, 0, columns, rows).data;
      const cell = width / columns;
      const ratio = Math.min(1.5, window.devicePixelRatio || 1);
      canvas.width = Math.ceil(width * ratio);
      canvas.height = Math.ceil(height * ratio);
      context.setTransform(ratio, 0, 0, ratio, 0, 0);

      const layers = Array.from({length: 4}, () => []);
      for (let row = 0; row < rows; row++) {
        for (let col = 0; col < columns; col++) {
          const index = 4 * (row * columns + col);
          const coverage = data[index + 3] / 255;
          if (!coverage) continue;
          const light = (.2126 * data[index] + .7152 * data[index + 1] + .0722 * data[index + 2]) / 255;
          const warm = data[index] - data[index + 1] > 38;
          const darkness = 1 - light;
          if (Math.random() > (.13 + darkness * .87) * coverage) continue;
          layers[warm ? 3 : Math.min(2, Math.floor(darkness * 3))].push({
            x: (col + .5 + (Math.random() - .5) * .38) * cell,
            y: (row + .5 + (Math.random() - .5) * .38) * height / rows,
            driftX: (Math.random() - .5) * cell * 29,
            driftY: (Math.random() - .5) * cell * 23,
            size: cell * (.12 + darkness * darkness * .54),
          });
        }
      }
      const dark = root.classList.contains('dark');
      const colors = dark ? ['#7c948a', '#9db9ad', '#c9ded0', '#ee9b79'] : ['#8c9c91', '#506a5f', '#233c31', '#b05e3e'];
      const start = performance.now();
      clearTimeout(deadline);

      function draw(now) {
        const elapsed = Math.min(1, Math.max(0, (now - start) / 1750));
        const settle = Math.pow(1 - Math.min(1, elapsed / .61), 3);
        const finish = Math.max(0, (elapsed - .57) / .43);
        const color = finish * finish * (3 - 2 * finish);
        context.clearRect(0, 0, width, height);
        context.globalAlpha = Math.min(1, elapsed * 6) * (.8 + .2 * (1 - settle));
        layers.forEach((dots, index) => {
          context.fillStyle = colors[index];
          context.beginPath();
          for (const dot of dots) {
            context.rect(dot.x + dot.driftX * settle, dot.y + dot.driftY * settle, dot.size, dot.size);
          }
          context.fill();
        });
        photo.style.opacity = color;
        canvas.style.opacity = 1 - color;
        if (elapsed < 1) frame = requestAnimationFrame(draw);
        else resetIntro();
      }
      frame = requestAnimationFrame(draw);
    } catch {
      if (current === run) resetIntro();
    }
  }

  function introAvailability() {
    replay.hidden = reduced.matches || !context || !photo.decode;
    if (reduced.matches) resetIntro();
  }

  replay.addEventListener('click', develop);
  reduced.addEventListener('change', introAvailability);
  introAvailability();
  if (!location.hash || location.hash === '#home') develop();

  if (!window.IntersectionObserver || !Element.prototype.animate) return;
  const groups = new Map([
    [document.querySelector('#work'), '.section-title, .work-art, .project'],
    [document.querySelector('#writing'), '.section-title, .journal-controls, .note-card:not([hidden])'],
    [document.querySelector('#about'), '.about-grid > div, .site-footer'],
  ]);
  const animations = new Set();
  reduced.addEventListener('change', () => {
    if (reduced.matches) {
      for (const animation of animations) animation.cancel();
      animations.clear();
    }
  });
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      const section = entry.target;
      observer.unobserve(section);
      if (reduced.matches || section.contains(document.activeElement)) continue;

      section.querySelectorAll(groups.get(section)).forEach((part, index) => {
        const animation = part.animate(
          [
            {opacity: 0, transform: 'translateY(19px)'},
            {opacity: 1, transform: 'none'},
          ],
          {duration: 620, delay: Math.min(index, 5) * 75, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards'}
        );
        animations.add(animation);
        animation.onfinish = animation.oncancel = () => animations.delete(animation);
      });
    }
  }, {rootMargin: '0px 0px -42px 0px'});
  for (const section of groups.keys()) observer.observe(section);
})();
