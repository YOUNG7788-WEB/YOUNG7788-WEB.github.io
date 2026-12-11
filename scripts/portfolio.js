(() => {
  const portrait = document.querySelector('.portrait');
  const photo = portrait.querySelector('.portrait-frame');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');

  function ripple(event) {
    if (reduced.matches) return;
    const rect = photo.getBoundingClientRect();
    photo.style.setProperty('--x', (event.clientX - rect.left) + 'px');
    photo.style.setProperty('--y', (event.clientY - rect.top) + 'px');
    portrait.classList.add('is-exploring');
  }
  photo.addEventListener('pointerenter', event => { if (event.pointerType !== 'touch') ripple(event); });
  photo.addEventListener('pointerdown', event => { if (event.pointerType === 'touch') ripple(event); });
  photo.addEventListener('pointerleave', event => { if (event.pointerType !== 'touch') portrait.classList.remove('is-exploring'); });
  photo.addEventListener('animationend', () => portrait.classList.remove('is-exploring'));

  const stage = document.querySelector('.badge-stage');
  const badge = stage.querySelector('.contact-badge');
  stage.hidden = false;
  let drag;
  let ignoreClickUntil = 0;

  badge.addEventListener('click', event => {
    if (event.detail && performance.now() < ignoreClickUntil) return;
    badge.setAttribute('aria-pressed', String(badge.getAttribute('aria-pressed') !== 'true'));
  });
  badge.addEventListener('pointerdown', event => {
    if (event.button !== 0 || !event.isPrimary || reduced.matches) return;
    drag = {id: event.pointerId, x: event.clientX, y: event.clientY, moved: false};
    badge.setPointerCapture(event.pointerId);
  });
  badge.addEventListener('pointermove', event => {
    if (drag?.id !== event.pointerId) return;
    const dx = event.clientX - drag.x;
    const dy = event.clientY - drag.y;
    if (!drag.moved && Math.hypot(dx, dy) < 7) return;
    drag.moved = true;
    badge.classList.add('is-dragging');
    const x = Math.max(-74, Math.min(74, dx * .65));
    const y = Math.max(-38, Math.min(48, dy * .52));
    badge.style.setProperty('--drag-x', x + 'px');
    badge.style.setProperty('--drag-y', y + 'px');
    badge.style.setProperty('--drag-angle', (-5 + x / 6) + 'deg');
    stage.style.setProperty('--lanyard-angle', (-x / 5) + 'deg');
  });
  function release(event) {
    if (drag?.id !== event.pointerId) return;
    if (drag.moved) ignoreClickUntil = performance.now() + 350;
    drag = undefined;
    badge.classList.remove('is-dragging');
    for (const property of ['--drag-x','--drag-y','--drag-angle']) badge.style.removeProperty(property);
    stage.style.removeProperty('--lanyard-angle');
  }
  for (const event of ['pointerup', 'pointercancel', 'lostpointercapture']) badge.addEventListener(event, release);

  const copy = document.querySelector('.copy-email');
  const status = document.querySelector('.copy-status');
  const email = document.querySelector('#contact-email');
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    const english = document.documentElement.lang === 'en';
    try {
      await navigator.clipboard.writeText(email.textContent.trim());
      status.textContent = english ? 'Email copied' : '邮箱已复制';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(email);
      const selection = getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = english ? 'Email selected. You can copy it now.' : '已选中邮箱，可以手动复制。';
    }
  });
})();
