---
layout: default
title: Search Policy Library
summary: Search the full text of every policy in the Open Climate Resilience Policies library.
permalink: /search/
---

# Search {#search-heading}

<noscript>
  <div class="search-alert" role="alert">
    <strong>JavaScript is disabled.</strong> The search feature operates locally in your browser and requires JavaScript. You can still navigate all policies sequentially in the <a href="{{ '/policies/' | relative_url }}">Policy Library</a>.
  </div>
</noscript>

<div id="search" class="search-container"></div>

<script src="/pagefind/pagefind-ui.js"></script>
<script>
  window.addEventListener('DOMContentLoaded', (event) => {
    const container = document.getElementById('search');
    const queryFromLocation = () => new URLSearchParams(window.location.search).get('q') || '';

    function updateUrl(query) {
      const url = new URL(window.location.href);
      const term = query.trim();
      if (term) {
        url.searchParams.set('q', term);
      } else {
        url.searchParams.delete('q');
      }
      window.history.replaceState(null, '', url.toString());
    }

    try {
      if (typeof PagefindUI !== 'undefined') {
        const search = new PagefindUI({
          element: "#search",
          showSubResults: false,
          showImages: false
        });

        const initialQuery = queryFromLocation();
        if (initialQuery) {
          let attempts = 0;
          const applyInitialQuery = () => {
            if (!container.querySelector('.pagefind-ui__search-input')) {
              if (attempts++ < 50) window.setTimeout(applyInitialQuery, 100);
              return;
            }
            try {
              search.triggerSearch(initialQuery);
            } catch (error) {
              // The UI bundle can still be mounting on a cold load.
              if (attempts++ < 50) window.setTimeout(applyInitialQuery, 100);
              else console.error("Pagefind initial search failed", error);
            }
          };
          window.requestAnimationFrame(applyInitialQuery);
        }

        // Keep the query in the URL, so a search can be shared or reloaded.
        let urlTimer;
        container.addEventListener('input', (event) => {
          if (!event.target.matches('.pagefind-ui__search-input')) return;
          window.clearTimeout(urlTimer);
          urlTimer = window.setTimeout(() => updateUrl(event.target.value), 150);
        });
        container.addEventListener('click', (event) => {
          if (event.target.closest('.pagefind-ui__search-clear')) updateUrl('');
        });

        window.addEventListener('popstate', () => {
          search.triggerSearch(queryFromLocation());
        });
      } else {
        throw new Error("PagefindUI script did not load.");
      }
    } catch (e) {
      console.error("Pagefind initialization failed", e);
      container.innerHTML =
        `<div class="search-alert" role="alert">
           Search failed to load. Please verify your network connection and try again later.
         </div>`;
    }
  });
</script>

<!-- Pre-fetch CSS to prevent FOUC, Pagefind styles default -->
<link rel="stylesheet" href="/pagefind/pagefind-ui.css">

<style>
/* Pagefind ships light-only colors. Map its variables to the site tokens so
   every theme, including an explicit light/dark override, is readable. */
#search {
  --pagefind-ui-primary: var(--color-primary);
  --pagefind-ui-text: var(--color-text);
  --pagefind-ui-background: var(--color-bg-light);
  --pagefind-ui-border: var(--color-border);
  --pagefind-ui-tag: var(--color-bg-secondary);
  --pagefind-ui-font: inherit;
}

.search-container {
    margin-top: 2rem;
    margin-bottom: 4rem;
}
#search .pagefind-ui__search-input {
    color: var(--color-text);
    border: 2px solid var(--color-text-muted);
    border-radius: 4px;
}
#search .pagefind-ui__search-input::placeholder {
    color: var(--color-text-muted);
    opacity: 1;
}
#search .pagefind-ui__search-input:focus {
    outline: 3px solid var(--color-primary);
    outline-offset: 2px;
}
#search .pagefind-ui__search-clear {
    color: var(--color-text);
}
#search .pagefind-ui__result-excerpt mark {
    background: var(--color-warning-bg);
    color: var(--color-text);
}
#search .pagefind-ui__filter-checkbox {
    border-color: var(--color-text-muted);
}
.search-alert {
    padding: 1rem;
    border: 2px solid var(--color-warning-border);
    background-color: var(--color-warning-bg);
    color: var(--color-text);
    margin-bottom: 1rem;
    border-radius: 4px;
}
</style>
