(() => {
  const section = document.querySelector('.about');
  const image = section.querySelector('.about-plate img');
  const canvas = section.querySelector('.window-rain');
  const button = section.querySelector('.rain-toggle');
  const [pauseLabel, resumeLabel] = button.children;
  const context = canvas.getContext('2d');
  if (!context || !window.IntersectionObserver || !window.ResizeObserver) return;

  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const drops = Array.from({length: 155}, () => ({
    x: Math.random(), y: Math.random(), speed: .22 + Math.random() * .49,
    length: 8 + Math.random() * 20, opacity: .13 + Math.random() * .35,
  }));
  let width = 0, height = 0, frame = 0, previous = 0;
  let visible = false, paused = false, glass;

  function measure() {
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    if (!width || !height) return;
    const ratio = Math.min(1.5, devicePixelRatio);
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
    const [alignX, alignY] = getComputedStyle(image).objectPosition.split(' ').map(value => parseFloat(value) / 100);
    const aspect = image.naturalWidth / image.naturalHeight || 1376 / 768;
    const photoWidth = Math.max(width, height * aspect);
    const photoHeight = photoWidth / aspect;
    const x = value => (width - photoWidth) * alignX + photoWidth * value;
    const y = value => (height - photoHeight) * alignY + photoHeight * value;
    glass = new Path2D();
    glass.moveTo(x(.502), y(0));
    glass.lineTo(x(1), y(0));
    glass.lineTo(x(1), y(.88));
    glass.lineTo(x(.502), y(.75));
    glass.closePath();
  }

  function paint(now) {
    const dt = previous ? Math.min(.045, (now - previous) / 1000) : 0;
    previous = now;
    context.clearRect(0, 0, width, height);
    if (glass) {
      context.save();
      context.clip(glass);
      context.strokeStyle = '#d6e4de';
      context.lineCap = 'round';
      for (const drop of drops) {
        drop.x = (drop.x + dt * drop.speed * .12) % 1;
        drop.y = (drop.y + dt * drop.speed) % 1;
        const x = drop.x * (width + 34) - 20;
        const y = drop.y * (height + 36) - 30;
        const length = drop.length * Math.min(1, width / 530);
        context.globalAlpha = drop.opacity;
        context.lineWidth = .55 + drop.speed;
        context.beginPath();
        context.moveTo(x, y);
        context.lineTo(x + length * .21, y + length);
        context.stroke();
      }
      context.restore();
    }
    frame = requestAnimationFrame(paint);
  }

  function sync() {
    button.hidden = reduced.matches;
    pauseLabel.hidden = paused;
    resumeLabel.hidden = !paused;
    if (visible && !paused && !reduced.matches && !document.hidden) {
      if (!frame) frame = requestAnimationFrame(paint);
      return;
    }
    cancelAnimationFrame(frame);
    frame = 0;
    previous = 0;
    context.clearRect(0, 0, width, height);
  }

  new ResizeObserver(measure).observe(canvas);
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; sync(); }).observe(section);
  button.addEventListener('click', () => { paused = !paused; sync(); });
  image.addEventListener('load', measure);
  reduced.addEventListener('change', sync);
  document.addEventListener('visibilitychange', sync);
  measure();
  sync();
})();
