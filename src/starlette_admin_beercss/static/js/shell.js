// The parts of the shell that Tabler's script does not know: drawer, colour scheme, password field.
(() => {
  const root = document.documentElement;
  const drawer = document.getElementById('sidebar');
  const toggle = document.querySelector('[data-sidebar-toggle]');
  const phone = matchMedia('(width <= 768px)');

  // On a wide window the drawer stands beside the page and can be closed. On a phone it opens over the page.
  if (drawer && toggle) {
    const isOpen = () => (phone.matches ? 'drawer' in root.dataset : root.dataset.sidebar !== 'closed');
    const update = () => {
      toggle.setAttribute('aria-expanded', isOpen());
      document.getElementById('content').inert = phone.matches && isOpen();
    };
    const close = () => {
      if (!phone.matches || !isOpen()) return;
      delete root.dataset.drawer;
      update();
      toggle.focus();
    };
    const open = () => {
      root.dataset.drawer = '';
      update();
      drawer.querySelector('a, summary, button')?.focus();
    };
    const keep = (state) => {
      root.dataset.sidebar = state;
      try {
        localStorage.setItem('starlette-admin-beercss.sidebar', state);
      } catch {
        // Then the state lasts until the next page.
      }
    };

    update();
    requestAnimationFrame(() => root.setAttribute('data-ready', ''));
    phone.addEventListener('change', () => {
      delete root.dataset.drawer;
      update();
    });
    toggle.addEventListener('click', () => {
      if (phone.matches) return open();
      keep(isOpen() ? 'closed' : 'open');
      update();
    });
    document.addEventListener('click', (event) => {
      if (!event.target.closest('#sidebar, [data-sidebar-toggle]')) close();
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') close();
    });
  }

  const choices = document.querySelectorAll('[data-theme-choice]');
  const mark = () => {
    for (const choice of choices) {
      choice.setAttribute('aria-pressed', choice.dataset.themeChoice === root.dataset.theme);
    }
  };
  for (const choice of choices) {
    choice.addEventListener('click', () => {
      dispatchEvent(new CustomEvent('starlette-admin-beercss:theme', { detail: choice.dataset.themeChoice }));
      mark();
    });
  }
  mark();

  for (const button of document.querySelectorAll('[data-password-toggle]')) {
    button.addEventListener('click', () => {
      const input = document.getElementById(button.getAttribute('aria-controls'));
      const show = input.type === 'password';
      input.type = show ? 'text' : 'password';
      button.setAttribute('aria-pressed', show);
    });
  }
})();

// The text in TinyMCE is a page of its own, out of reach of the stylesheets: it gets the colours of its frame.
addEventListener('DOMContentLoaded', () => {
  if (!window.tinymce) return;
  const paint = (editor) => {
    // A new element has the new colours at once. The frame itself may still be in a transition.
    const area = editor.getContainer().querySelector('.tox-edit-area');
    const sample = area.cloneNode();
    area.after(sample);
    const { color, backgroundColor } = getComputedStyle(sample);
    Object.assign(editor.getBody().style, { color, backgroundColor });
    editor.getDoc().documentElement.style.colorScheme = document.documentElement.dataset.bsTheme;
    sample.remove();
  };
  const watch = (editor) => (editor.initialized ? paint(editor) : editor.on('init', () => paint(editor)));
  tinymce.get().forEach(watch);
  tinymce.on('AddEditor', ({ editor }) => watch(editor));
  const repaint = () => tinymce.get().filter((editor) => editor.initialized).forEach(paint);
  new MutationObserver(repaint).observe(document.documentElement, { attributeFilter: ['data-bs-theme'] });
});
