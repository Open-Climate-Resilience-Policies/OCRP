document.addEventListener('DOMContentLoaded', () => {
  const themeSelect = document.getElementById('theme-select');
  if (!themeSelect) return;

  const root = document.documentElement;
  const prefersDarkScheme = window.matchMedia('(prefers-color-scheme: dark)');
  const allowed = ['system', 'light', 'dark'];
  let preference = 'system';

  try {
    const savedTheme = localStorage.getItem('theme');
    if (allowed.includes(savedTheme)) preference = savedTheme;
  } catch (e) {
    // Storage can be unavailable in private or restricted contexts.
  }

  function applyTheme() {
    const theme = preference === 'system'
      ? (prefersDarkScheme.matches ? 'dark' : 'light')
      : preference;
    root.setAttribute('data-theme', theme);
    root.setAttribute('data-theme-preference', preference);
    themeSelect.value = preference;
  }

  themeSelect.addEventListener('change', () => {
    preference = allowed.includes(themeSelect.value) ? themeSelect.value : 'system';
    try {
      localStorage.setItem('theme', preference);
    } catch (e) {
      // The choice still applies for this page when storage is unavailable.
    }
    applyTheme();
  });

  // Follow the OS only while the user has chosen "System".
  prefersDarkScheme.addEventListener('change', () => {
    if (preference === 'system') applyTheme();
  });

  applyTheme();
});
