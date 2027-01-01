const { test, expect } = require('@playwright/test');

test.describe('Policy knowledge layer', () => {
  test('BDD-011: filters and sort the policy library, restores URL state, and clears', async ({ page }) => {
    await page.goto('/policies/', { waitUntil: 'load' });
    await expect(page.locator('#policy-filters')).toBeVisible();

    await page.selectOption('#filter-hazard', 'extreme-heat');
    await expect(page).toHaveURL(/hazard=extreme-heat/);

    const visible = page.locator('.policy-list-item:visible');
    expect(await visible.count()).toBeGreaterThan(0);
    const mismatches = await visible.evaluateAll(items =>
      items.filter(item => !(item.dataset.hazards || '').split(' ').includes('extreme-heat')).length
    );
    expect(mismatches).toBe(0);

    await page.selectOption('#filter-sort', 'title-desc');
    const titles = await visible.locator('h2 a').allTextContents();
    expect(titles).toEqual([...titles].sort((a, b) => b.localeCompare(a)));

    await page.reload({ waitUntil: 'load' });
    await expect(page.locator('#filter-hazard')).toHaveValue('extreme-heat');
    await expect(page.locator('#filter-sort')).toHaveValue('title-desc');
    await expect(page.locator('.policy-list-item:visible').first()).toBeVisible();

    await page.locator('#filter-reset').click();
    await expect(page).not.toHaveURL(/hazard=/);
    await expect(page.locator('#filter-hazard')).toHaveValue('');
    await expect(page.locator('#policy-count')).toHaveText('32');
  });

  test('BDD-012: policy pages show explained related links and link to topic hubs', async ({ page }) => {
    await page.goto('/policies/urban-heat-model/', { waitUntil: 'load' });

    const related = page.locator('.related-policies .related-policies-list li');
    await expect(related.first()).toBeVisible();
    await expect(page.locator('.related-reason').first()).toBeVisible();
    await expect(related.first().locator('a').first()).toHaveAttribute('href', /^\/policies\//);

    const tag = page.locator('.policy-taxonomy .taxonomy-tag').first();
    await expect(tag).toBeVisible();
    const topicHref = await tag.getAttribute('href');
    await tag.click();
    await expect(page).toHaveURL(new RegExp(topicHref.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '$'));
    await expect(page.locator('main a[href="/policies/urban-heat-model/"]').first()).toBeVisible();
  });

  test('BDD-013: ideas index and detail link to policies and a topic hub', async ({ page }) => {
    await page.goto('/ideas/', { waitUntil: 'load' });
    const ideaItems = page.locator('.idea-list-item');
    await expect(ideaItems.first()).toBeVisible();
    await expect(ideaItems.first()).toContainText('Status:');

    const ideaLink = ideaItems.first().locator('h2 a');
    const ideaTitle = (await ideaLink.textContent()).trim();
    await ideaLink.click();
    await expect(page.locator('.idea-banner')).toContainText('Idea, not adopted policy');
    await expect(page.locator('article a[href^="/policies/"]').first()).toBeVisible();

    const tag = page.locator('.policy-taxonomy .taxonomy-tag').first();
    await expect(tag).toBeVisible();
    await tag.click();
    await expect(page.locator('main')).toContainText('Related ideas');
    await expect(page.locator('main')).toContainText(ideaTitle);
  });
});

test.describe('Policy media', () => {
  test('BDD-014: policy media shows its text alternative, caption, and loads', async ({ page }) => {
    await page.goto('/policies/urban-heat-model/', { waitUntil: 'load' });

    const media = page.locator('.policy-media').first();
    await expect(media).toBeVisible();
    const image = media.locator('img');
    await expect(image).toHaveAttribute('alt', /city skyline with trees/i);
    await expect(media.locator('figcaption')).toContainText('Illustrative graphic of urban green infrastructure');

    await image.scrollIntoViewIfNeeded();
    await expect.poll(() => image.evaluate((element) => element.naturalWidth)).toBeGreaterThan(0);
  });
});

test.describe('Equity and cost', () => {
  test('BDD-015: policies show standardized equity and cost summaries', async ({ page }) => {
    await page.goto('/policies/15-minute-city-model/', { waitUntil: 'load' });
    const section = page.locator('.policy-equity-cost');
    await expect(section).toBeVisible();
    await expect(section.getByRole('heading', { name: 'Equity and cost' })).toBeVisible();
    await expect(section).toContainText('Equity mechanisms');
    await expect(section).toContainText('inclusionary housing');
    await expect(section).toContainText('Cost considerations');
    await expect(section).toContainText('parking minimums');

    await page.goto('/policies/congestion-pricing-nyc-model/', { waitUntil: 'load' });
    await expect(page.locator('.policy-equity-cost')).toContainText('low-income driver toll credit');

    await page.goto('/policies/solar-parking/', { waitUntil: 'load' });
    await expect(page.locator('.policy-equity-cost')).toContainText('Cost profile');
    await expect(page.locator('.policy-equity-cost')).toContainText('private sector investment');
  });
});
