(() => {
  const wide = document.querySelector('#widescreen');
  const label = document.querySelector('#widescreen-label');
  const hero = document.querySelector('.hero');
  wide.hidden = false;
  wide.addEventListener('click', () => {
    const active = hero.classList.toggle('is-wide');
    wide.setAttribute('aria-pressed', String(active));
    label.dataset.zh = active ? '收起全幅' : '全幅放映';
    label.dataset.en = active ? 'Standard view' : 'Wide view';
    label.textContent = document.documentElement.lang === 'en' ? label.dataset.en : label.dataset.zh;
  });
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
