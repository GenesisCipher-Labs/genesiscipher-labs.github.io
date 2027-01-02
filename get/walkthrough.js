// The native radio controls and both store links also work with scripting disabled.
(() => {
  const demos = document.querySelector('[data-walkthroughs]');
  const films = document.querySelector('[data-films]');
  const stores = document.querySelector('[data-stores]');
  if (!demos || !films || !stores) return;
  const share = demos.querySelector('[data-share-demo]');
  const status = demos.querySelector('[role="status"]');
  const linkField = demos.querySelector('[data-demo-link]');

  // A shared film link lands far below the first screen, so the film gets store buttons of its own.
  const filmStores = stores.cloneNode(true);
  for (const store of filmStores.querySelectorAll('[id]')) store.removeAttribute('id');
  const userAgent = navigator.userAgent;
  const appleMobile = /iPhone|iPad|iPod/i.test(userAgent) ||
    (/Macintosh/i.test(userAgent) && navigator.maxTouchPoints > 1);
  const deviceStore = appleMobile ? 'iphone' : /Android/i.test(userAgent) ? 'android' : null;
  let openedFromDemoLink = false;

  // A film's picture is asked for once somebody opens the walkthrough, and the film itself when it is played.
  function showPoster() {
    if (!films.open) return;
    // A browser without :has() shows both films.
    for (const film of demos.querySelectorAll('video')) {
      if (film.offsetParent && !film.poster) film.poster = film.dataset.poster;
    }
  }

  function select(platform) {
    const radio = demos.querySelector('input[value="' + platform + '"]');
    radio.checked = true;
    for (const panel of demos.querySelectorAll('[data-film]')) {
      const film = panel.querySelector('video');
      if (panel.dataset.film !== platform) {
        film.pause();
      } else if (openedFromDemoLink) {
        film.after(filmStores);
      }
    }
    for (const row of document.querySelectorAll('[data-stores]')) {
      const preferredStore = row.querySelector('[data-store="' + (deviceStore || platform) + '"]');
      if (preferredStore !== row.firstElementChild) row.prepend(preferredStore);
    }
    showPoster();
    status.textContent = '';
    linkField.hidden = true;
  }

  function selectFromLink() {
    openedFromDemoLink = location.hash === '#demo-iphone' || location.hash === '#demo-android';
    if (openedFromDemoLink) {
      films.open = true;
      select(location.hash.slice(6));
      demos.scrollIntoView();
    } else {
      filmStores.remove();
      select(deviceStore || 'iphone');
    }
  }

  demos.addEventListener('change', event => {
    if (!event.target.matches('input[name="demo-platform"]')) return;
    select(event.target.value);
    history.replaceState(history.state, '', '#demo-' + event.target.value);
  });
  films.addEventListener('toggle', () => {
    showPoster();
    if (!films.open) for (const film of demos.querySelectorAll('video')) film.pause();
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
