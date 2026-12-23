(() => {
  const dialog = document.querySelector('#note-dialog');
  if (typeof dialog?.showModal !== 'function') return;

  const previous = dialog.querySelector('#preview-previous');
  const next = dialog.querySelector('#preview-next');
  const close = dialog.querySelector('#preview-close');
  const image = dialog.querySelector('#preview-image');
  const title = dialog.querySelector('#preview-title');
  const summary = dialog.querySelector('#preview-summary');
  const meta = dialog.querySelector('#preview-meta');
  const read = dialog.querySelector('#preview-read');
  const position = dialog.querySelector('#preview-position');
  let selection = [];
  let index = 0;
  let opener;

  function render() {
    const card = selection[index];
    const photo = card.querySelector('img');
    image.setAttribute('srcset', photo.getAttribute('srcset'));
    image.src = photo.getAttribute('src');
    title.textContent = card.querySelector('h3').textContent;
    summary.textContent = card.querySelector('.row-summary').textContent;
    meta.textContent = [card.querySelector('.cat'), card.querySelector('time')]
      .map(element => element.textContent).join(' · ');
    read.setAttribute('href', card.querySelector('a').getAttribute('href'));
    position.value = `${index + 1} / ${selection.length}`;
    previous.disabled = index === 0;
    next.disabled = index === selection.length - 1;
  }

  function flip(offset) {
    const destination = index + offset;
    if (destination < 0 || destination >= selection.length) return;
    index = destination;
    const active = document.activeElement;
    render();
    if (active === previous && previous.disabled) (next.disabled ? close : next).focus();
    if (active === next && next.disabled) (previous.disabled ? close : previous).focus();
  }

  document.querySelectorAll('.note-preview').forEach(button => {
    button.hidden = false;
    button.addEventListener('click', () => {
      selection = [...document.querySelectorAll('.note-card:not([hidden])')];
      index = selection.indexOf(button.closest('.note-card'));
      if (index < 0) return;
      opener = button;
      render();
      dialog.showModal();
    });
  });

  close.addEventListener('click', () => dialog.close());
  previous.addEventListener('click', () => flip(-1));
  next.addEventListener('click', () => flip(1));
  dialog.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    flip(event.key === 'ArrowLeft' ? -1 : 1);
  });
  dialog.addEventListener('close', () => {
    // Native dialogs normally restore focus. Never steal it from a newly focused field.
    if (document.activeElement === document.body || !document.activeElement) opener?.focus();
  });
})();
