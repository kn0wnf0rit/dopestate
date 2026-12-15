/* dopestate.io — progressive-enhancement micro-interactions */
(() => {
  // 1. Mobile navigation drawer
  const toggle = document.querySelector('[data-menu-toggle]');
  const drawer = document.querySelector('[data-mobile-drawer]');
  if (toggle && drawer) {
    const setOpen = (open) => {
      toggle.setAttribute('aria-expanded', String(open));
      drawer.classList.toggle('is-open', open);
      toggle.textContent = open ? '×' : '≡';
    };
    toggle.addEventListener('click', () => {
      setOpen(!drawer.classList.contains('is-open'));
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && drawer.classList.contains('is-open')) {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  // 2. Lite YouTube Cinema Theater (zero iframe bloat until click)
  document.querySelectorAll('[data-yt-id]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.getAttribute('data-yt-id');
      const title = btn.getAttribute('data-yt-title') || 'Subversive Agents video';
      if (!id) return;
      const iframe = document.createElement('iframe');
      iframe.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?autoplay=1&rel=0`;
      iframe.title = title;
      iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      iframe.allowFullscreen = true;
      iframe.loading = 'eager';

      const wrapper = document.createElement('div');
      wrapper.className = 'yt-stage';
      wrapper.appendChild(iframe);
      btn.replaceWith(wrapper);
    }, { once: true });
  });

  // 3. Interactive 3D Collector Card Flip (Front Enamel Pins <-> Back Official Receipt)
  document.querySelectorAll('[data-flip-root]').forEach((root) => {
    const scene = root.querySelector('[data-flip-scene]');
    const tabs = root.querySelectorAll('[data-flip-side]');
    const caption = root.querySelector('[data-flip-caption]');
    if (!scene) return;

    const frontCap = scene.getAttribute('data-cap-front') || '';
    const backCap = scene.getAttribute('data-cap-back') || '';

    const setSide = (side) => {
      const isBack = side === 'back';
      scene.classList.toggle('is-flipped', isBack);
      scene.setAttribute('aria-pressed', String(isBack));
      tabs.forEach((t) => {
        const active = t.getAttribute('data-flip-side') === side;
        t.classList.toggle('is-active', active);
        t.setAttribute('aria-selected', String(active));
      });
      if (caption) {
        caption.textContent = isBack ? backCap : frontCap;
      }
    };

    tabs.forEach((tab) => {
      tab.addEventListener('click', () => setSide(tab.getAttribute('data-flip-side')));
    });

    scene.addEventListener('click', () => {
      setSide(scene.classList.contains('is-flipped') ? 'front' : 'back');
    });

    scene.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        setSide(scene.classList.contains('is-flipped') ? 'front' : 'back');
      }
    });
  });

  // 4. Instant client-side Floor tag filtering on /projects/ (keeps static /projects/tag/* links working too)
  const filterRoot = document.querySelector('[data-catalog-filter]');
  if (filterRoot) {
    const pills = filterRoot.querySelectorAll('[data-filter-tag]');
    const cards = document.querySelectorAll('[data-project-tags]');
    const counter = document.querySelector('[data-catalog-count]');

    pills.forEach((pill) => {
      pill.addEventListener('click', (e) => {
        // Allow modifier-click to open static tag route directly
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        const tag = pill.getAttribute('data-filter-tag');
        pills.forEach((p) => p.classList.toggle('is-active', p === pill));
        let visible = 0;
        cards.forEach((card) => {
          const tags = (card.getAttribute('data-project-tags') || '').split(',');
          const match = tag === 'all' || tags.includes(tag);
          card.classList.toggle('is-hidden', !match);
          if (match) visible += 1;
        });
        if (counter) {
          counter.textContent = `${visible} ${visible === 1 ? 'release' : 'releases'}`;
        }
      });
    });
  }
})();
