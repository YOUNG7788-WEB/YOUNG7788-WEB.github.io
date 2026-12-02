(() => {
  const one = selector => document.querySelector(selector);
  const all = selector => Array.from(document.querySelectorAll(selector));
  const rows = all('.note-card');
  const search = one('#search');
  const more = one('#load-more');
  const filters = all('[data-filter]');
  const views = all('[data-view]');
  const root = document.documentElement;
  let lang = new URLSearchParams(location.search).get('lang') === 'en' ? 'en' : 'zh';
  let category = 'all';
  let expanded = false;
  const stories = new Map();
  let hintRequest, searchTimer, revision = 0;
  const normalize = text => text.toLowerCase().replace(/\s+/gu, ' ').trim();
  try {
    root.classList.toggle('light', localStorage.getItem('young-theme') === 'light');
  } catch {}
  function themeLabel() {
    const light = root.classList.contains('light');
    const button = one('#theme');
    button.textContent = lang === 'zh' ? (light ? '深色' : '浅色') : (light ? 'Dark' : 'Light');
    button.setAttribute('aria-pressed', String(light));
  }
  function display() {
    const query = normalize(search.value);
    let found = 0, visible = 0;
    for (const row of rows) {
      const body = stories.get(lang + row.dataset.id);
      const words = row.dataset.search + ' ' + (body || '');
      const match = (category === 'all' || category === row.dataset.category) && normalize(words).includes(query);
      if (match) found++;
      row.hidden = !(match && (expanded || category !== 'all' || query || visible < 6));
      if (!row.hidden) visible++;
    }
    one('#empty').hidden = found > 0;
    one('#result-count').textContent = lang === 'zh' ? '已显示 ' + visible + ' / ' + found + ' 篇' : visible + ' of ' + found + ' notes';
    more.hidden = category !== 'all' || Boolean(query) || found <= 6;
    more.setAttribute('aria-expanded', String(expanded));
    more.textContent = lang === 'zh' ? (expanded ? '收起' : '显示全部') : (expanded ? 'Show fewer' : 'Show all');
  }
  function translate() {
    root.lang = lang === 'en' ? 'en' : 'zh-CN';
    all('[data-zh][data-en]').forEach(node => {node.textContent = node.dataset[lang]});
    all('a[href]').forEach(anchor => {
      const path = anchor.getAttribute('href');
      if (/^\/(?:en\/)?(?:posts\/[a-z0-9-]+\.html|lite\.html)$/.test(path)) {
        anchor.setAttribute('href', (lang === 'en' ? '/en' : '') + path.replace(/^\/en\//, '/'));
      }
    });
    document.title = lang === 'en' ? 'Night Flights · Young' : '夜航手记 · Young';
    one('#mainnav').setAttribute('aria-label', lang === 'en' ? 'Navigation' : '导航');
    one('#language').textContent = lang === 'en' ? '中文' : 'EN';
    one('#language').setAttribute('aria-label', lang === 'en' ? '切换到中文' : 'Switch to English');
    search.placeholder = lang === 'en' ? 'Title or keyword…' : '标题、关键词…';
    themeLabel();
    display();
  }
  one('#theme').addEventListener('click', () => {
    root.classList.toggle('light');
    try { localStorage.setItem('young-theme',root.classList.contains('light') ? 'light' : 'dark') } catch {}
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
    one('#article-list').classList.toggle('archive',button.dataset.view === 'archive');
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
              !possible(hints[row.dataset.id][language],query)) continue;
          const response = await fetch(row.querySelector('a').getAttribute('href'));
          if (!response.ok) continue;
          const page = new DOMParser().parseFromString(await response.text(),'text/html');
          const walker = page.createTreeWalker(page.querySelector('.story'), NodeFilter.SHOW_TEXT);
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
  translate();
})();
