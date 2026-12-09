(() => {
  const figure = document.querySelector('.hero-portrait');
  const image = figure.querySelector('img');
  const canvas = figure.querySelector('canvas');
  const button = document.querySelector('.portrait-toggle');
  const [pauseLabel, resumeLabel] = button.children;
  const context = canvas.getContext('2d');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  if (!context || !image.decode || !window.IntersectionObserver) return;

  const duration = 1470;
  const hold = 3000;
  let frame = 0, timer = 0, sampleData;
  let ready = false, visible = false, paused = false;

  function stop() {
    cancelAnimationFrame(frame);
    clearTimeout(timer);
    frame = 0;
    timer = 0;
    canvas.hidden = true;
    figure.style.removeProperty('--portrait-opacity');
  }

  function prepare() {
    const width = figure.clientWidth;
    const height = figure.clientHeight;
    if (!width || !height) return;
    const scale = Math.min(2, devicePixelRatio);
    if (sampleData?.width === width && sampleData.height === height && sampleData.scale === scale) {
      return sampleData;
    }
    const sample = document.createElement('canvas');
    const columns = Math.min(104, Math.ceil(width / 3.7));
    const rows = Math.ceil(columns * height / width);
    sample.width = columns;
    sample.height = rows;
    const pixels = sample.getContext('2d');
    if (!pixels) return;
    pixels.drawImage(image, 0, 0, columns, rows);
    const data = pixels.getImageData(0, 0, columns, rows).data;
    const cell = width / columns;
    const colors = ['#f4efd0', '#ccda95', '#cf935a'];
    const points = colors.map(() => []);

    for (let row = 0; row < rows; row++) {
      for (let column = 0; column < columns; column++) {
        const index = 4 * (row * columns + column);
        if (data[index + 3] < 134 || Math.random() > .66) continue;
        const brightness = (data[index] + data[index + 1] + data[index + 2]) / 765;
        const group = data[index] > data[index + 2] + 52 ? 2 : Number(brightness < .43);
        points[group].push({
          x: (column + .5) * cell, y: (row + .5) * height / rows,
          dx: (Math.random() - .5) * cell * 32, dy: (Math.random() - .54) * cell * 22,
          size: cell * (.22 + Math.random() * .48),
        });
      }
    }

    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(height * scale);
    context.setTransform(scale, 0, 0, scale, 0, 0);
    sampleData = {width, height, scale, colors, points};
    return sampleData;
  }

  function animate(assembling) {
    const data = prepare();
    if (!data) return;
    const {width, height, colors, points} = data;
    canvas.hidden = false;
    const time = assembling ? duration : duration * .68;
    let start;

    function draw(now) {
      start ??= now;
      const elapsed = Math.min(1, (now - start) / time);
      if (elapsed === 1) {
        if (assembling) {
          stop();
          timer = setTimeout(() => { timer = 0; animate(false); }, hold);
        } else {
          animate(true);
        }
        return;
      }
      const progress = assembling ? elapsed : 1 - elapsed;
      const drift = (1 - progress) ** 3;
      const fade = Math.max(0, (progress - .35) / .65);
      context.clearRect(0, 0, width, height);
      context.globalAlpha = Math.min(1, progress * 7 + .28) * (1 - fade);
      figure.style.setProperty('--portrait-opacity', String(.07 + .93 * fade));
      points.forEach((group, index) => {
        context.fillStyle = colors[index];
        context.beginPath();
        for (const dot of group) {
          context.rect(dot.x + dot.dx * drift, dot.y + dot.dy * drift, dot.size, dot.size);
        }
        context.fill();
      });
      frame = requestAnimationFrame(draw);
    }
    frame = requestAnimationFrame(draw);
  }

  function settings() {
    button.hidden = !ready || reduced.matches;
    pauseLabel.hidden = paused;
    resumeLabel.hidden = !paused;
    if (!ready || !visible || paused || reduced.matches || document.hidden) {
      stop();
    } else if (!frame && !timer) {
      animate(true);
    }
  }

  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; settings(); }).observe(figure);
  button.addEventListener('click', () => { paused = !paused; settings(); });
  reduced.addEventListener('change', settings);
  document.addEventListener('visibilitychange', settings);
  image.decode().then(() => { ready = true; settings(); }).catch(() => {});
})();
