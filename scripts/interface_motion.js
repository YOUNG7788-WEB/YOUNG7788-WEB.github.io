(() => {
  if (!window.matchMedia || !window.requestAnimationFrame) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const root = document.documentElement;
  const figure = document.querySelector('.hero-art');
  const photo = figure.querySelector('img');
  const canvas = figure.querySelector('canvas');
  const toggle = document.querySelector('#motion-toggle');
  const fields = document.querySelectorAll('.particle-field');
  const context = canvas.getContext('2d');
  const colorPalettes = [
    ['#8c9c91', '#506a5f', '#233c31', '#b05e3e'],
    ['#7c948a', '#9db9ad', '#c9ded0', '#ee9b79'],
  ];
  const revealDuration = 1750;
  const holdUntil = 4900;
  const cycleDuration = holdUntil + revealDuration;

  let portrait;
  let enabled = false, frozen = false, visible = !window.IntersectionObserver;
  let frame = 0, timer = 0, phase = 0, startedAt = null;

  function samplePortrait() {
    const width = figure.clientWidth;
    const height = figure.clientHeight;
    if (!width || !height) return null;

    const columns = Math.min(172, Math.ceil(width / 3.3));
    const rows = Math.ceil(columns * height / width);
    const sampler = document.createElement('canvas');
    sampler.width = columns;
    sampler.height = rows;
    const pixels = sampler.getContext('2d', {willReadFrequently: true});
    if (!pixels) return null;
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
    return {width, height, layers};
  }

  function drawPortrait(now) {
    const elapsed = (phase + now - startedAt) % cycleDuration;
    const progress = Math.max(0, Math.min(1, (elapsed <= holdUntil ? elapsed : cycleDuration - elapsed) / revealDuration));
    const settle = Math.pow(1 - Math.min(1, progress / .61), 3);
    const finish = Math.max(0, (progress - .57) / .43);
    const color = finish * finish * (3 - 2 * finish);
    photo.style.opacity = color;
    canvas.style.opacity = 1 - color;

    if (elapsed >= revealDuration && elapsed < holdUntil) {
      timer = setTimeout(() => {
        frame = requestAnimationFrame(drawPortrait);
      }, holdUntil - elapsed);
      return;
    }

    const {width, height, layers} = portrait;
    const colors = colorPalettes[Number(root.classList.contains('dark'))];
    context.clearRect(0, 0, width, height);
    context.globalAlpha = (.32 + .68 * Math.min(1, progress * 6)) * (.8 + .2 * (1 - settle));
    layers.forEach((dots, index) => {
      context.fillStyle = colors[index];
      context.beginPath();
      for (const dot of dots) {
        context.rect(dot.x + dot.driftX * settle, dot.y + dot.driftY * settle, dot.size, dot.size);
      }
      context.fill();
    });
    frame = requestAnimationFrame(drawPortrait);
  }

  function syncPortrait() {
    const now = performance.now();
    if (enabled && !frozen && !document.hidden && visible && portrait) {
      if (startedAt === null) {
        startedAt = now;
        figure.classList.add('is-developing');
        frame = requestAnimationFrame(drawPortrait);
      }
      return;
    }
    if (startedAt !== null) {
      phase = (phase + now - startedAt) % cycleDuration;
      startedAt = null;
    }
    cancelAnimationFrame(frame);
    clearTimeout(timer);
    if (!enabled) {
      phase = 0;
      figure.classList.remove('is-developing');
      photo.style.removeProperty('opacity');
      canvas.style.removeProperty('opacity');
    }
  }

  function syncSettings() {
    enabled = !reduced.matches;
    root.classList.toggle('motion-enabled', enabled);
    root.classList.toggle('motion-frozen', frozen);
    root.classList.toggle('motion-hidden', document.hidden);
    toggle.hidden = !enabled;
    toggle.setAttribute('aria-pressed', String(frozen));
    syncPortrait();
  }

  function toggleFreeze() {
    if (!enabled) return;
    frozen = !frozen;
    syncSettings();
  }

  async function preparePortrait() {
    if (!enabled || portrait || !context || !photo.decode) return;
    try {
      await photo.decode();
      if (!portrait) portrait = samplePortrait();
      syncPortrait();
    } catch {
      // The original photo remains visible if canvas sampling is unavailable.
    }
  }

  toggle.addEventListener('click', toggleFreeze);
  document.querySelector('main').addEventListener('click', event => {
    if (event.defaultPrevented || event.target.closest('a, button, input, label, select, textarea, summary, [contenteditable]')) return;
    if (window.getSelection()?.isCollapsed === false) return;
    if (event.target.closest('main > section')) toggleFreeze();
  });
  document.addEventListener('visibilitychange', syncSettings);
  reduced.addEventListener('change', () => {
    syncSettings();
    preparePortrait();
  });

  if (window.IntersectionObserver) {
    const visibility = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.target === figure) visible = entry.isIntersecting;
        else entry.target.classList.toggle('is-visible', entry.isIntersecting);
      }
      syncPortrait();
    });
    visibility.observe(figure);
    for (const field of fields) visibility.observe(field);
  } else {
    for (const field of fields) field.classList.add('is-visible');
  }
  syncSettings();
  preparePortrait();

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
      if (!enabled || frozen || section.contains(document.activeElement)) continue;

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
