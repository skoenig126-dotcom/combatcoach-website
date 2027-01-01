(() => {
  const page = document.currentScript.dataset.page;
  if (!['https://combatcoach.org', 'https://www.combatcoach.org'].includes(location.origin)
      || !page || navigator.globalPrivacyControl || navigator.doNotTrack === '1') return;

  function count(event) {
    if (!event.isTrusted || event.defaultPrevented ||
        event.button !== (event.type === 'click' ? 0 : 1)) return;
    const link = event.target.closest?.('a[href]');
    if (!link) return;
    const url = new URL(link.href);
    if (url.origin !== 'https://apps.apple.com' || url.pathname !== '/app/apple-store/id6744414102') return;
    let button = url.searchParams.get('ct');
    if (!/^website-[a-z-]+$/.test(button)) return;
    if (button === 'website-landingpage') {
      button += link.classList.contains('store-badge') ? ':badge' : ':hero';
    }
    // Never delay navigation. Only send the site's fixed page and placement labels.
    fetch('https://cc-website-counter-1024017519186.europe-west3.run.app/tap', {
      method: 'POST', mode: 'no-cors', credentials: 'omit', keepalive: true,
      referrerPolicy: 'origin', body: page + '|' + button
    }).catch(() => {});
  }
  window.addEventListener('click', count);
  window.addEventListener('auxclick', count);
})();
