/* Shared browser helpers. No framework, no network until called. */
'use strict';
window.NLP4J = Object.freeze({
  byId: id => document.getElementById(id),
  initNavigation() {
    const links = [...document.querySelectorAll('[data-page]')];
    const show = () => {
      const key = location.hash.slice(1);
      const active = links.find(a => a.dataset.page === key) || links[0];
      for (const a of links) {
        const selected = a === active;
        a.classList.toggle('active', selected);
        if (selected) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
        document.getElementById(a.dataset.page).hidden = !selected;
      }
    };
    window.addEventListener('hashchange', show); show();
  },
  async requestJSON(url, options = {}) {
    const start = performance.now();
    const response = await fetch(url, options);
    const data = await response.json();
    return { data, ok: response.ok, status: response.status, elapsedMs: performance.now() - start };
  },
  formatJSON: data => JSON.stringify(data, null, 2),
  async copyJSON(text) { await navigator.clipboard.writeText(text); },
  downloadJSON(text, filename = 'result.json') {
    const url = URL.createObjectURL(new Blob([text], {type:'application/json'}));
    const a = document.createElement('a'); a.href = url; a.download = filename;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
});
