// The native radio controls and both store links also work with scripting disabled.
(() => {
  const demos = document.querySelector('[data-walkthroughs]');
  const stores = document.querySelector('[data-stores]');
  if (!demos || !stores) return;
  const share = demos.querySelector('[data-share-demo]');
  const status = demos.querySelector('[role="status"]');
  const linkField = demos.querySelector('[data-demo-link]');

  const storeParent = stores.parentElement;
  const storeNext = stores.nextElementSibling;
  const userAgent = navigator.userAgent;
  const appleMobile = /iPhone|iPad|iPod/i.test(userAgent) ||
    (/Macintosh/i.test(userAgent) && navigator.maxTouchPoints > 1);
  const deviceStore = appleMobile ? 'iphone' : /Android/i.test(userAgent) ? 'android' : null;
  let openedFromDemoLink = false;

  function select(platform) {
    const radio = demos.querySelector('input[value="' + platform + '"]');
    radio.checked = true;
    for (const panel of demos.querySelectorAll('[data-film]')) {
      const film = panel.querySelector('video');
      if (panel.dataset.film !== platform) {
        film.pause();
      } else if (openedFromDemoLink) {
        film.after(stores);
      }
    }
    const preferredStore = stores.querySelector('[data-store="' + (deviceStore || platform) + '"]');
    if (preferredStore !== stores.firstElementChild) stores.prepend(preferredStore);
    status.textContent = '';
    linkField.hidden = true;
  }

  function selectFromLink() {
    openedFromDemoLink = location.hash === '#demo-iphone' || location.hash === '#demo-android';
    if (openedFromDemoLink) {
      select(location.hash.slice(6));
    } else {
      if (stores.parentElement !== storeParent) storeParent.insertBefore(stores, storeNext);
      select(deviceStore || 'iphone');
    }
  }

  demos.addEventListener('change', event => {
    if (!event.target.matches('input[name="demo-platform"]')) return;
    select(event.target.value);
    history.replaceState(history.state, '', '#demo-' + event.target.value);
  });
  window.addEventListener('hashchange', selectFromLink);
  selectFromLink();

  const nativeShare = typeof navigator.share === 'function';
  share.textContent = nativeShare ? 'Share walkthrough' : 'Copy walkthrough link';
  share.hidden = false;
  share.addEventListener('click', async () => {
    if (share.getAttribute('aria-disabled') === 'true') return;
    const platform = demos.querySelector('input:checked').value;
    const url = new URL(document.querySelector('link[rel="canonical"]').href);
    url.hash = 'demo-' + platform;
    status.textContent = '';
    linkField.hidden = true;
    share.setAttribute('aria-disabled', 'true');
    try {
      if (nativeShare) {
        const film = demos.querySelector('[data-film="' + platform + '"] video');
        await navigator.share({ title: film.getAttribute('aria-label'), url: url.href });
      } else {
        await navigator.clipboard.writeText(url.href);
        if (demos.querySelector('input:checked').value === platform) status.textContent = 'Link copied.';
      }
    } catch (error) {
      if (error.name !== 'AbortError' && demos.querySelector('input:checked').value === platform) {
        linkField.value = url.href;
        linkField.hidden = false;
        linkField.focus();
        linkField.select();
        status.textContent = 'Copy the selected link.';
      }
    } finally {
      share.removeAttribute('aria-disabled');
    }
  });
})();
