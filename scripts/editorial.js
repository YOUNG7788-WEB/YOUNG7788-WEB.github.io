(() => {
  const one = selector => document.querySelector(selector);
  const all = selector => Array.from(document.querySelectorAll(selector));
  const rows = all('.note-card');
  const search = one('#search');
  const more = one('#load-more');
  const filters = all('[data-filter]');
  const views = all('[data-view]');
  const root = document.documentElement;
  const articleList = one('#article-list');
  const initialNotes = 6;
  const theme = one('#theme');
  root.classList.add('js');
  all('#theme, #language, .search-label, .journal-controls').forEach(control => { control.hidden = false; });
  let lang = new URLSearchParams(location.search).get('lang') === 'en' ? 'en' : 'zh';
  let category = 'all';
  let expanded = false;
  const stories = new Map();
  let hintRequest, searchTimer, revision = 0;
  const normalize = text => text.toLowerCase().replace(/\s+/gu, ' ').trim();
  const scheme = matchMedia('(prefers-color-scheme: dark)');
  let pref; try { pref = localStorage.getItem('young-theme'); } catch {}
  root.classList.toggle('dark', pref ? pref === 'dark' : scheme.matches);
  scheme.addEventListener('change', e => { if (!pref) { root.classList.toggle('dark', e.matches); themeLabel(); } });
  function syncThemeMeta() {
    const dark = root.classList.contains('dark');
    one('meta[name="theme-color"]')?.setAttribute('content', dark ? '#131c24' : '#f7f6ef');
  }
  function themeLabel() {
    const dark = root.classList.contains('dark');
    theme.textContent = lang === 'zh' ? (dark ? '浅色' : '深色') : (dark ? 'Light' : 'Dark');
    theme.setAttribute('aria-pressed', String(dark));
    theme.setAttribute('aria-label', lang === 'zh' ? (dark ? '切换到浅色模式' : '切换到深色模式') : (dark ? 'Switch to light mode' : 'Switch to dark mode'));
    syncThemeMeta();
  }
  function display() {
    const query = normalize(search.value);
    let found = 0, visible = 0;
    for (const row of rows) {
      const body = stories.get(lang + row.dataset.id);
      const words = row.dataset.search + ' ' + (body || '');
      const match = (category === 'all' || category === row.dataset.category) && normalize(words).includes(query);
      if (match) found++;
      row.hidden = !(match && (expanded || category !== 'all' || query || visible < initialNotes));
      if (!row.hidden) visible++;
    }
    one('#empty').hidden = found > 0;
    one('#result-count').textContent = lang === 'zh' ? '已显示 ' + visible + ' / ' + found + ' 篇' : visible + ' of ' + found + ' articles';
    more.hidden = category !== 'all' || Boolean(query) || found <= initialNotes;
    more.setAttribute('aria-expanded', String(expanded));
    more.textContent = lang === 'zh' ? (expanded ? '收起部分' : '显示全部 (' + found + ')') : (expanded ? 'Show fewer' : 'Show all (' + found + ')');
  }
  function translate() {
    root.lang = lang === 'en' ? 'en' : 'zh-CN';
    one('#second-title').lang = lang === 'en' ? 'zh-CN' : 'en';
    all('[data-zh][data-en]').forEach(node => {node.textContent = node.dataset[lang]});
    all('a[href]').forEach(anchor => {
      const path = anchor.getAttribute('href');
      if (/^\/(?:en\/)?(?:posts\/[a-z0-9-]+\.html|lite\.html)(?:#[a-z0-9-]+)?$/.test(path)) {
        anchor.setAttribute('href', (lang === 'en' ? '/en' : '') + path.replace(/^\/en\//, '/'));
      }
    });
    document.title = lang === 'en' ? 'Night Flight · Young' : '夜航手记 · Young';
    one('#mainnav').setAttribute('aria-label', lang === 'en' ? 'Navigation' : '导航');
    one('#language').textContent = lang === 'en' ? '中文' : 'EN';
    one('#language').setAttribute('aria-label', lang === 'en' ? '切换到中文' : 'Switch to English');
    search.placeholder = lang === 'en' ? 'Search articles' : '搜索文章';
    all('[data-zh-label]').forEach(node => node.setAttribute('aria-label', node.dataset[lang + 'Label']));
    all('[data-zh-alt]').forEach(node => { node.alt = node.dataset[lang + 'Alt']; });
    themeLabel();
    display();
  }
  theme.addEventListener('click', () => {
    const dark = root.classList.toggle('dark'); pref = dark ? 'dark' : 'light';
    try { localStorage.setItem('young-theme', dark ? 'dark' : 'light'); } catch {}
    themeLabel();
  });
  one('#language').addEventListener('click', () => {
    lang = lang === 'en' ? 'zh' : 'en';
    const url = new URL(location.href);
    url.searchParams.set('lang',lang);
    history.replaceState(null,'',url);
    translate();
    scheduleSearch();
  });
  filters.forEach(button => button.addEventListener('click', () => {
    category = button.dataset.filter;
    expanded = false;
    filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    display();
  }));
  views.forEach(button => button.addEventListener('click', () => {
    articleList.classList.toggle('archive',button.dataset.view === 'archive');
    views.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  }));
  function possible(hint, query) {
    const bits = atob(hint);
    const chars = Array.from(query);
    const size = Math.min(3, chars.length);
    for (let i = 0; i <= chars.length - size; i++) {
      let h = 0;
      for (let j = 0; j < size; j++) h = (h * 31 + chars[i+j].codePointAt(0)) & 16383;
      if (!(bits.charCodeAt(h >> 3) & (1 << (h % 8)))) return false;
    }
    return true;
  }
  function scheduleSearch() {
    const current = ++revision;
    clearTimeout(searchTimer);
    search.removeAttribute('aria-busy');
    const query = normalize(search.value);
    if (!query) return;
    searchTimer = setTimeout(async () => {
      const language = lang;
      search.setAttribute('aria-busy','true');
      try {
        hintRequest ??= fetch('/search-index.json').then(r => {
          if (!r.ok) throw Error('Search hints unavailable');
          return r.json();
        }).catch(error => {hintRequest = null; throw error});
        const hints = await hintRequest;
        for (const row of rows) {
          if (current !== revision) break;
          const key = language + row.dataset.id;
          if (stories.has(key) || normalize(row.dataset.search).includes(query) ||
              !hints[row.dataset.id]?.[language] || !possible(hints[row.dataset.id][language],query)) continue;
          const response = await fetch(row.querySelector('a').getAttribute('href'));
          if (!response.ok) continue;
          const page = new DOMParser().parseFromString(await response.text(),'text/html');
          const story = page.querySelector('.story');
          if (!story) continue;
          const walker = page.createTreeWalker(story, NodeFilter.SHOW_TEXT);
          const parts = [];
          while (walker.nextNode()) parts.push(walker.currentNode.data);
          stories.set(key, normalize(parts.join(' ')));
          if (current === revision) display();
        }
      } catch { /* Titles and summaries are always searchable offline. */ }
      finally { if (current === revision) search.removeAttribute('aria-busy') }
    }, 280);
  }
  search.addEventListener('input', () => {expanded = false; display(); scheduleSearch()});
  more.addEventListener('click', () => {
    expanded = !expanded;
    display();
    if (!expanded) one('#writing').scrollIntoView();
  });
  if ('IntersectionObserver' in window) {
    const navLinks = all('#mainnav a');
    const spy = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        navLinks.forEach(link => {
          if (link.getAttribute('href') === '#' + entry.target.id) link.setAttribute('aria-current', 'true');
          else link.removeAttribute('aria-current');
        });
      });
    }, {rootMargin: '-22% 0px -62% 0px'});
    all('main > section[id]').forEach(sec => spy.observe(sec));
  }
  translate();
})();
