/**
 * Lets keyboard users scroll wide tables and code blocks.
 * Only boxes that really scroll become a tab stop, so other pages gain no extra stops.
 */
(() => {
  const boxes = document.querySelectorAll('.table-scroll, pre');
  if (!boxes.length) return;

  function update() {
    boxes.forEach((box) => {
      if (box.scrollWidth > box.clientWidth) {
        box.setAttribute('tabindex', '0');
        box.setAttribute('role', 'group');
        box.setAttribute('aria-label', box.tagName === 'PRE' ? 'Code, scrolls sideways' : 'Table, scrolls sideways');
      } else {
        box.removeAttribute('tabindex');
        box.removeAttribute('role');
        box.removeAttribute('aria-label');
      }
    });
  }

  update();
  window.addEventListener('resize', update);
})();
