```javascript
// playwright-test.js
import { test, expect } from '@playwright/test';

const loginUrl = 'https://example.com/login';
const homeUrl = 'https://example.com/home';
const cartUrl = 'https://example.com/cart';

test.describe('Buying a top rated laptop under ₹200,000 during the Big Billion Sale', () => {
  // ----- Scenario: Login to the e-commerce application -----
  test('Login to the e-commerce application', async ({ page }) => {
    // Navigate to the login page
    await page.goto(loginUrl);

    // Enter credentials
    await page.fill('input[name="email"]', 'user@example.com');
    await page.fill('input[name="password"]', 'Password123');

    // Click the login button
    await page.click('button#loginButton');

    // Verify successful login and redirection to the homepage
    await expect(page).toHaveURL(homeUrl);
    await expect(page.locator('text=Welcome')).toBeVisible();
  });

  // ----- Scenario: Search for a top rated laptop under two lakh and add it to the cart -----
  test('Search for a top rated laptop under ₹200,000 and add it to the cart', async ({ page }) => {
    /* ---------- Login (same steps as in the first scenario) ---------- */
    await page.goto(loginUrl);
    await page.fill('input[name="email"]', 'user@example.com');
    await page.fill('input[name="password"]', 'Password123');
    await page.click('button#loginButton');
    await expect(page).toHaveURL(homeUrl);

    /* ---------- Search for the laptop ---------- */
    await page.fill('input[name="q"]', 'top rated laptop under 200000');
    await page.press('input[name="q"]', 'Enter');

    // Wait for search results to load
    await expect(page.locator('.search-results')).toBeVisible();

    /* ---------- Verify all results are below ₹200,000 ---------- */
    const productItems = page.locator('.product-item');
    const count = await productItems.count();
    for (let i = 0; i < count; i++) {
      const priceText = await productItems.nth(i).locator('.price').innerText(); // e.g. "₹1,98,000"
      // Strip currency symbol and commas to get a numeric value
      const price = parseInt(priceText.replace(/[^\d]/g, ''), 10);
      expect(price).toBeLessThanOrEqual(200000);
    }

    /* ---------- Verify the top rated laptop is listed ---------- */
    const topRated = productItems.filter({
      has: page.locator('.rating-stars', { hasText: '5' }) // assuming 5 stars indicate top rating
    });
    await expect(topRated).toHaveCount(1); // one top rated item should appear

    /* ---------- Select the top rated laptop ---------- */
    await topRated.first().click();

    // Wait for product page to load
    await expect(page.locator('.product-title')).toBeVisible();

    /* ---------- Add to cart ---------- */
    await page.click('button#addToCart');
    await expect(page.locator('.toast')).toContainText('added to your cart'); // optional toast confirmation

    /* ---------- Verify the cart contains the selected laptop with correct price ---------- */
    await page.goto(cartUrl);
    await expect(page.locator('.cart-item')).toBeVisible();

    const cartItemTitle = page.locator('.cart-item .item-title');
    const cartItemPrice = page.locator('.cart-item .item-price');

    // Verify the title matches the product we added
    await expect(cartItemTitle).toContainText('Top Rated Laptop'); // adjust according to actual title

    // Verify the price matches the product page price
    const productPriceText = await page.locator('.product-price').innerText();
    await expect(cartItemPrice).toHaveText(productPriceText);

    /* ---------- Verify Big Billion Sale badge is displayed ---------- */
    const badge = page.locator('.cart-item .badge', { hasText: 'Big Billion Sale' });
    await expect(badge).toBeVisible();
  });
});
```