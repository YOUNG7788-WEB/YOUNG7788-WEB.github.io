(() => {
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (motion.matches) return;
  document.documentElement.classList.add('intro-motion');

  if ('IntersectionObserver' in window) {
    const reveal = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add('section-arrived');
        reveal.unobserve(entry.target);
      }
    }, {threshold: 0, rootMargin: '0px 0px -36px 0px'});
    document.querySelectorAll('.section-head, .now-about, .contact-inner').forEach(part => {
      if (part.getBoundingClientRect().top > window.innerHeight) reveal.observe(part);
    });
    motion.addEventListener('change', event => {
      if (event.matches) reveal.disconnect();
    });
  }

  const articleList = document.querySelector('#article-list');
  document.querySelectorAll('[data-view]').forEach(button => {
    button.addEventListener('click', () => {
      if (motion.matches || !articleList.animate) return;
      articleList.getAnimations().forEach(animation => animation.cancel());
      articleList.animate(
        [{opacity: 0.68, transform: 'translateY(5px)'}, {opacity: 1, transform: 'translateY(0)'}],
        {duration: 220, easing: 'ease-out'}
      );
    });
  });
})();
