const { test, expect } = require('@playwright/test');

test.describe('Core user journeys (BDD pilot)', () => {
  test('BDD-001: search page supports policy query and results', async ({ page }) => {
    await page.goto('/search/', { waitUntil: 'load' });

    await expect(page.getByRole('heading', { name: 'Search' })).toBeVisible();

    const searchInput = page.locator('.pagefind-ui__search-input');
    await expect(searchInput).toBeVisible();
    await searchInput.fill('solar');

    await expect(page.locator('.pagefind-ui__result').first()).toBeVisible({ timeout: 15000 });
  });

  test('BDD-001: a search query can be shared in the URL', async ({ page }) => {
    await page.goto('/search/?q=climate', { waitUntil: 'load' });

    const searchInput = page.locator('.pagefind-ui__search-input');
    await expect(searchInput).toHaveValue('climate');
    await expect(page.locator('.pagefind-ui__result').first()).toBeVisible({ timeout: 15000 });

    const resultPaths = await page.locator('.pagefind-ui__result-link').evaluateAll(
      links => links.map(link => new URL(link.href, window.location.href).pathname)
    );
    expect(resultPaths.length).toBeGreaterThan(0);
    for (const resultPath of resultPaths) {
      expect(resultPath).toMatch(/^\/policies\//);
    }

    const firstResult = await page.locator('.pagefind-ui__result').first().innerText();
    expect(firstResult).not.toContain('main content');
  });

  test('BDD-001: typing updates the search URL and clearing removes it', async ({ page }) => {
    await page.goto('/search/', { waitUntil: 'load' });

    const searchInput = page.locator('.pagefind-ui__search-input');
    await searchInput.fill('solar');
    await expect(page).toHaveURL(/[?&]q=solar\b/);
    await expect(page.locator('.pagefind-ui__result').first()).toBeVisible({ timeout: 15000 });

    await page.locator('.pagefind-ui__search-clear').click();
    await expect(searchInput).toHaveValue('');
    await expect(page).not.toHaveURL(/[?&]q=/);
  });

  test('BDD-008: search results remain readable in light and dark mode', async ({ page }) => {
    for (const theme of ['light', 'dark']) {
      await page.emulateMedia({ colorScheme: theme });
      await page.goto('/search/?q=climate', { waitUntil: 'load' });
      await expect(page.locator('.pagefind-ui__result').first()).toBeVisible({ timeout: 15000 });

      const contrasts = await page.evaluate(() => {
        const parse = (value) => {
          const match = value.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)/);
          return match ? match.slice(1, 4).map(Number) : null;
        };
        const luminance = (rgb) => {
          const [r, g, b] = rgb.map((channel) => {
            const value = channel / 255;
            return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
          });
          return 0.2126 * r + 0.7152 * g + 0.0722 * b;
        };
        const ratio = (foreground, background) => {
          const light = Math.max(luminance(foreground), luminance(background));
          const dark = Math.min(luminance(foreground), luminance(background));
          return (light + 0.05) / (dark + 0.05);
        };
        const background = parse(getComputedStyle(document.body).backgroundColor);
        const selectors = [
          '.pagefind-ui__result-link',
          '.pagefind-ui__result-excerpt',
          '.pagefind-ui__search-input',
          '.pagefind-ui__search-clear'
        ];
        return selectors.map((selector) => {
          const element = document.querySelector(selector);
          const foreground = parse(getComputedStyle(element).color);
          return { selector, ratio: ratio(foreground, background) };
        });
      });

      for (const { selector, ratio } of contrasts) {
        expect(ratio, `${selector} contrast in ${theme} mode`).toBeGreaterThanOrEqual(4.5);
      }
    }
  });

  test('BDD-002: policy detail is reachable from policy library', async ({ page }) => {
    await page.goto('/policies/', { waitUntil: 'load' });

    const firstPolicyLink = page.locator('.policy-list-item h2 a').first();
    await expect(firstPolicyLink).toBeVisible();
    await firstPolicyLink.click();

    await expect(page).toHaveURL(/\/policies\//);
    await expect(page.locator('article.policy-content h1')).toBeVisible();
    await expect(page.getByRole('link', { name: /Back to Policy Library|Back to policies/i }).first()).toBeVisible();
  });

  test('BDD-003: policy library pagination navigates to next page', async ({ page }) => {
    await page.goto('/policies/', { waitUntil: 'load' });

    const pageIndicator = page.locator('#page-indicator');
    await expect(pageIndicator).toContainText('Page 1 of');

    const nextLink = page.locator('#next-link');
    await expect(nextLink).toBeVisible();
    await nextLink.click();

    await expect(page).toHaveURL(/\/policies\/\?page=2/);
    await expect(pageIndicator).toContainText('Page 2 of');
  });

  test('BDD-007: primary sources and background reading are listed separately', async ({ page }) => {
    await page.goto('/policies/urban-heat-model/', { waitUntil: 'load' });
    const listAfter = name => page.locator('.policy-sources').getByRole('heading', { name, level: 2 })
      .locator('xpath=following-sibling::ul[1]');

    await expect(listAfter('Official Sources').getByRole('link')).not.toHaveCount(0);
    await expect(listAfter('Official Sources').locator('a[href*="wikipedia.org"]')).toHaveCount(0);
    await expect(listAfter('Background Reading').locator('a[href*="wikipedia.org"]')).not.toHaveCount(0);
  });

  test('BDD-004: a policy page does not ask for location or call other sites', async ({ page, context }) => {
    // Grant the permission, so that any location lookup would go ahead without a prompt
    await context.grantPermissions(['geolocation']);
    await context.setGeolocation({ latitude: 45.4215, longitude: -75.6972 });
    await page.addInitScript(() => {
      window.locationRequests = 0;
      const original = Geolocation.prototype.getCurrentPosition;
      Geolocation.prototype.getCurrentPosition = function (...args) {
        window.locationRequests += 1;
        return original.apply(this, args);
      };
    });

    const otherSites = [];
    await page.route(url => url.hostname !== 'localhost', route => {
      otherSites.push(route.request().url());
      return route.abort();
    });

    await page.goto('/policies/healthy-home/', { waitUntil: 'networkidle' });

    const launch = page.locator('.pa-launch');
    await expect(launch).toBeVisible();
    await launch.click();
    await expect(page.getByLabel('City', { exact: true })).toBeVisible();

    expect(await page.evaluate(() => window.locationRequests)).toBe(0);
    expect(otherSites).toEqual([]);

    // The manual location fields still work
    await page.getByLabel('City', { exact: true }).fill('Ottawa');
    await page.locator('#pa-save-profile').click();
    await expect(page.locator('#pa-summary-location')).toHaveText('Ottawa');
  });

  test('BDD-005: keyboard focus moves to the new policies after changing page', async ({ page }) => {
    await page.goto('/policies/', { waitUntil: 'load' });
    const nextLink = page.locator('#next-link');
    const pageCount = Number((await page.locator('#page-indicator').textContent()).match(/of (\d+)/)[1]);

    for (let current = 2; current <= pageCount; current += 1) {
      await nextLink.focus();
      await page.keyboard.press('Enter');
      await expect(page.locator('#page-indicator')).toHaveText(`Page ${current} of ${pageCount}`);
      await expect(page.locator('.policy-list-item:visible h2 a').first()).toBeFocused();
    }

    // Next is hidden on the last page, which used to drop focus to the top of the document
    await expect(nextLink).toBeHidden();
  });

  test('BDD-006: Escape closes the Policy Assistant and its hint', async ({ page }) => {
    await page.goto('/policies/healthy-home/', { waitUntil: 'load' });
    const launch = page.getByRole('button', { name: 'Policy Assistant', exact: true });
    const panel = page.getByRole('dialog', { name: 'Policy Assistant' });

    await launch.focus();
    await page.keyboard.press('Enter');
    await expect(panel).toBeVisible();
    await expect(launch).toHaveAttribute('aria-expanded', 'true');

    await page.keyboard.press('Escape');
    await expect(panel).toBeHidden();
    await expect(launch).toBeFocused();
    await expect(page.locator('.pa-hint')).toBeHidden();
  });
});
