/**
 * Comprehensive Accessibility Crawl for OCRaP.ai Policy Library
 * Dynamically queries all site HTML files for WCAG 2.2 AA compliance across themes.
 */

const { test, expect } = require('@playwright/test');
const { injectAxe, getViolations } = require('axe-playwright');
const fs = require('fs');
const path = require('path');

const baseURL = 'http://localhost:8080';
const axeOptions = {
  runOnly: {
    type: 'tag',
    values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']
  },
  rules: {
    // Experimental in axe-core, so the tags above do not turn it on (WCAG 2.5.3 Label in Name)
    'label-content-name-mismatch': { enabled: true },
    // Best practice, so the tags do not turn it on: headings must not skip a level
    'heading-order': { enabled: true }
  }
};
// WCAG 1.4.10 Reflow: no horizontal scrolling at a width of 320 CSS pixels
const REFLOW_WIDTH = 320;

const SITE_DIR = path.resolve(__dirname, '../../_site');

// Recursively find all HTML files
function getAllHtmlFiles(dirPath, fileArray) {
  if (!fs.existsSync(dirPath)) return [];
  const files = fs.readdirSync(dirPath);
  fileArray = fileArray || [];

  files.forEach(function(file) {
    if (fs.statSync(dirPath + "/" + file).isDirectory()) {
      fileArray = getAllHtmlFiles(dirPath + "/" + file, fileArray);
    } else {
      if (file.endsWith('.html')) {
        let relativePath = path.relative(SITE_DIR, path.join(dirPath, file));
        let urlPath = '/' + relativePath.replace(/\\/g, '/');
        // Handle index.html paths cleanly
        if (urlPath.endsWith('index.html')) {
            urlPath = urlPath.slice(0, -10);
        }
        fileArray.push(urlPath);
      }
    }
  });
  return fileArray;
}

const pagesToTest = getAllHtmlFiles(SITE_DIR);
const themes = ['light', 'dark'];

// One readable line per failing element, used as the failure message
function describeViolations(violations) {
  return violations.flatMap(v => v.nodes.map(node =>
    `${v.id} (${v.impact}): ${v.help}\n    at ${node.target.join(' ')}\n    ${node.html.substring(0, 160)}`
  ));
}

test.describe('WCAG 2.2 AA Accessibility Deep Crawl', () => {

  // For testing timeouts/memory drops on large sites
  test.setTimeout(120000); // 2 mins total per worker

  test('the built site has pages to test', () => {
    expect(pagesToTest.length, `No HTML files found in ${SITE_DIR}. Build the site first.`).toBeGreaterThan(0);
  });

  test('A11y Test: explicit theme preference overrides the OS preference', async ({ page }) => {
    await page.emulateMedia({ colorScheme: 'light' });
    await page.goto(`${baseURL}/`, { waitUntil: 'load' });
    await page.evaluate(() => localStorage.setItem('theme', 'dark'));
    await page.reload({ waitUntil: 'load' });
    await injectAxe(page);
    const violations = await getViolations(page, undefined, axeOptions);
    expect(describeViolations(violations), 'axe violations with explicit dark preference').toEqual([]);

    await page.goto(`${baseURL}/`, { waitUntil: 'load' });
    await page.evaluate(() => localStorage.setItem('theme', 'light'));
    await page.emulateMedia({ colorScheme: 'dark' });
    await page.reload({ waitUntil: 'load' });
    await injectAxe(page);
    const lightViolations = await getViolations(page, undefined, axeOptions);
    expect(describeViolations(lightViolations), 'axe violations with explicit light preference').toEqual([]);
  });

  pagesToTest.forEach(pageUrl => {
    for (const theme of themes) {
      test(`A11y Test: ${pageUrl || '/'} in ${theme.toUpperCase()} mode`, async ({ page }) => {
        const pageErrors = [];
        page.on('pageerror', err => pageErrors.push(err.message));

        // Emulate color scheme
        await page.emulateMedia({ colorScheme: theme });

        // Navigate
        const targetUrl = pageUrl === '/search/' ? '/search/?q=climate' : pageUrl;
        const fullUrl = `${baseURL}${targetUrl}`;
        await page.goto(fullUrl, { waitUntil: 'load' });
        if (pageUrl === '/search/') {
          await page.locator('.pagefind-ui__result').first().waitFor({ timeout: 15000 });
        }

        // Inject Axe-core
        await injectAxe(page);

        // getViolations returns the results, so the assertion below decides pass or fail.
        // (The 4th argument of checkA11y is the boolean skipFailures, not a callback.)
        const violations = await getViolations(page, undefined, axeOptions);

        expect(describeViolations(violations), `axe violations on ${pageUrl} (${theme})`).toEqual([]);
        expect(pageErrors, `JavaScript errors on ${pageUrl}`).toEqual([]);
      });
    }

      test(`Reflow Test: ${pageUrl || '/'} at ${REFLOW_WIDTH}px`, async ({ page, isMobile }) => {
        test.skip(isMobile, 'The width is set here, so one project is enough');
        await page.setViewportSize({ width: REFLOW_WIDTH, height: 640 });
        const targetUrl = pageUrl === '/search/' ? '/search/?q=climate' : pageUrl;
        await page.goto(`${baseURL}${targetUrl}`, { waitUntil: 'load' });
        if (pageUrl === '/search/') {
          await page.locator('.pagefind-ui__result').first().waitFor({ timeout: 15000 });
        }

      const overflow = await page.evaluate((width) => {
        const pageWidth = document.documentElement.scrollWidth;
        if (pageWidth <= width) return [];
        // Name the elements that stick out, ignoring those inside their own scroll container
        const inScroller = (el) => {
          for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
            if (['auto', 'scroll', 'hidden'].includes(getComputedStyle(p).overflowX)) return true;
          }
          return false;
        };
        const causes = Array.from(document.body.querySelectorAll('*'))
          .filter(el => el.getBoundingClientRect().right > width + 1 && !inScroller(el))
          .slice(-5)
          .map(el => `${Math.round(el.getBoundingClientRect().right)}px: ${el.outerHTML.substring(0, 140)}`);
        return [`page is ${pageWidth}px wide`, ...causes];
      }, REFLOW_WIDTH);

      expect(overflow, `horizontal scrolling on ${pageUrl} at ${REFLOW_WIDTH}px`).toEqual([]);
    });
  });

});
