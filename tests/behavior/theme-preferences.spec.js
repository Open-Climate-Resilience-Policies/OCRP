const { test, expect } = require('@playwright/test');

function bodyContrastScript() {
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
  const background = parse(getComputedStyle(document.body).backgroundColor);
  const foreground = parse(getComputedStyle(document.body).color);
  const light = Math.max(luminance(foreground), luminance(background));
  const dark = Math.min(luminance(foreground), luminance(background));
  return (light + 0.05) / (dark + 0.05);
}

test.describe('Theme preferences', () => {
  test('BDD-009: System, Light, and Dark preferences persist and override the OS', async ({ page }) => {
    await page.emulateMedia({ colorScheme: 'dark' });
    await page.goto('/', { waitUntil: 'load' });

    const select = page.locator('#theme-select');
    const root = page.locator('html');
    await expect(select).toHaveValue('system');
    await expect(root).toHaveAttribute('data-theme', 'dark');

    // System follows OS changes.
    await page.emulateMedia({ colorScheme: 'light' });
    await expect(root).toHaveAttribute('data-theme', 'light');

    // An explicit choice overrides the OS and survives reload.
    await select.selectOption('dark');
    await expect(root).toHaveAttribute('data-theme', 'dark');
    expect(await page.evaluate(() => localStorage.getItem('theme'))).toBe('dark');
    await page.reload({ waitUntil: 'load' });
    await expect(root).toHaveAttribute('data-theme', 'dark');
    await expect(select).toHaveValue('dark');
    expect(await page.evaluate(bodyContrastScript)).toBeGreaterThanOrEqual(4.5);

    // Dark OS plus explicit Light must still render light.
    await page.emulateMedia({ colorScheme: 'dark' });
    await select.selectOption('light');
    await expect(root).toHaveAttribute('data-theme', 'light');
    await page.reload({ waitUntil: 'load' });
    await expect(root).toHaveAttribute('data-theme', 'light');
    await expect(select).toHaveValue('light');
    expect(await page.evaluate(bodyContrastScript)).toBeGreaterThanOrEqual(4.5);

    // Returning to System follows the dark OS again.
    await select.selectOption('system');
    await expect(root).toHaveAttribute('data-theme', 'dark');
    await expect(select).toHaveValue('system');
  });

  test('BDD-010: reduced motion and forced colours are respected', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('/policies/', { waitUntil: 'load' });

    const transitionSeconds = await page.locator('.policy-list-item').first().evaluate((element) => {
      return parseFloat(getComputedStyle(element).transitionDuration);
    });
    expect(transitionSeconds).toBeLessThan(0.01);

    await page.emulateMedia({ forcedColors: 'active' });
    await page.goto('/', { waitUntil: 'load' });
    expect(await page.evaluate(() => matchMedia('(forced-colors: active)').matches)).toBe(true);
    const borderStyle = await page.locator('#theme-select').evaluate((element) => getComputedStyle(element).borderStyle);
    expect(borderStyle).toBe('solid');
  });
});
