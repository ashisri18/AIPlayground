```
const playwright = require('playwright');

(async () => {
  const browser = await playwright.chromium.launch();
  const context = await browser.newContext();
  const page = await context.newPage();

  // Given the user is on the login page
  await page.goto('https://example.com/login');

  // When the user enters valid credentials and logs in
  await page.fill('#username', 'your_username');
  await page.fill('#password', 'your_password');
  await page.click('[type="submit"]');

  // And the user searches for a top rated laptop under two lakh
  await page.goto('https://example.com/search');
  await page.fill('#search-input', 'top-rated-laptop-under-200000');
  await page.keyboard.press('Enter');

  // Then the laptop should be displayed in search results
  const laptop = await page.$('.search-result .product-name');
  expect(laptop).not.toBeNull();

  // And the user can add this product to the cart
  await laptop.click();
  await page.goto('https://example.com/cart');
  const cartItems = await page.$$('[data-test="cart-item"]');
  expect(cartItems.length).toBe(1);
  await browser.close();
})();
```
// NOTE: Replace 'https://example.com' with the actual URL of the e-commerce application
// and update selectors as per the application's HTML structure.