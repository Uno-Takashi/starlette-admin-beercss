// The parts of the shell that Tabler's script does not know: sidebar, colour scheme, password field.
(() => {
  const root = document.documentElement;

  // On a wide window the sidebar stands beside the page and can be closed. On a phone it opens over the page.
  const setUpSidebar = (toggle, sidebar) => {
    const narrow = matchMedia('(width <= 768px)');
    const isOpen = () => (narrow.matches ? 'drawer' in root.dataset : root.dataset.sidebar !== 'closed');
    const update = () => {
      toggle.setAttribute('aria-expanded', isOpen());
      document.getElementById('content').inert = narrow.matches && isOpen();
    };
    const reset = () => {
      delete root.dataset.drawer;
      update();
    };
    const closeDrawer = (returnFocus = true) => {
      if (!narrow.matches || !isOpen()) return;
      reset();
      if (returnFocus) toggle.focus();
    };

    reset();
    requestAnimationFrame(() => root.setAttribute('data-ready', ''));
    narrow.addEventListener('change', reset);
    // Back to a page that the browser has kept
    addEventListener('pageshow', (event) => event.persisted && reset());
    toggle.addEventListener('click', () => {
      if (narrow.matches && isOpen()) {
        closeDrawer();
        return;
      }
      if (narrow.matches) {
        root.dataset.drawer = '';
        update();
        sidebar.querySelector('a, summary, button')?.focus();
        return;
      }
      root.dataset.sidebar = isOpen() ? 'closed' : 'open';
      update();
      try {
        localStorage.setItem('starlette-admin-beercss.sidebar', root.dataset.sidebar);
      } catch {
        // Then the state lasts until the next page.
      }
    });
    document.addEventListener('click', ({ target }) => {
      if (target.closest('#sidebar a') || !target.closest('#sidebar, [data-sidebar-toggle]')) closeDrawer();
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') closeDrawer();
    });
    // Tab goes on after the last entry. What has the focus must not be behind the drawer.
    document.addEventListener('focusin', ({ target }) => {
      if (!target.closest('#sidebar, [data-sidebar-toggle]')) closeDrawer(false);
    });
  };

  const setUpColourScheme = (choices) => {
    const mark = () => {
      for (const choice of choices) {
        choice.setAttribute('aria-pressed', choice.dataset.themeChoice === root.dataset.theme);
      }
    };

    mark();
    new MutationObserver(mark).observe(root, { attributeFilter: ['data-theme'] });
    for (const choice of choices) {
      choice.addEventListener('click', () => {
        dispatchEvent(new CustomEvent('starlette-admin-beercss:theme', { detail: choice.dataset.themeChoice }));
      });
    }
  };

  const setUpPassword = (button) => {
    button.addEventListener('click', () => {
      const input = document.getElementById(button.getAttribute('aria-controls'));
      const show = input.type === 'password';
      input.type = show ? 'text' : 'password';
      button.setAttribute('aria-pressed', show);
    });
  };

  const toggle = document.querySelector('[data-sidebar-toggle]');
  const sidebar = document.getElementById('sidebar');
  if (toggle && sidebar) setUpSidebar(toggle, sidebar);
  setUpColourScheme(document.querySelectorAll('[data-theme-choice]'));
  document.querySelectorAll('[data-password-toggle]').forEach(setUpPassword);
})();

// The text in TinyMCE is a page of its own, out of reach of the stylesheets: it gets the colours of its frame.
addEventListener('DOMContentLoaded', () => {
  if (!window.tinymce) return;
  // A new element has the new colours at once. The frame itself may still be in a transition.
  const coloursOf = (area, own = '') => {
    const sample = area.cloneNode();
    sample.style.color = own;
    area.after(sample);
    const { color, backgroundColor } = getComputedStyle(sample);
    sample.remove();
    return { color, backgroundColor };
  };
  const paint = (editor) => {
    const area = editor.getContainer().querySelector('.tox-edit-area');
    const text = editor.getBody().style;
    Object.assign(text, coloursOf(area));
    text.setProperty('--link', coloursOf(area, 'var(--primary)').color);
    editor.getDoc().documentElement.style.colorScheme = document.documentElement.dataset.bsTheme;
  };
  const start = (editor) => {
    editor.dom.addStyle('body a { color: var(--link); }');
    paint(editor);
  };
  const watch = (editor) => (editor.initialized ? start(editor) : editor.on('init', () => start(editor)));
  tinymce.get().forEach(watch);
  tinymce.on('AddEditor', ({ editor }) => watch(editor));
  const repaint = () => tinymce.get().filter((editor) => editor.initialized).forEach(paint);
  new MutationObserver(repaint).observe(document.documentElement, { attributeFilter: ['data-bs-theme'] });
});
