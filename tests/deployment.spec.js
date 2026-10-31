import { test, expect } from "@playwright/test";

test("TolNyaya production website loads", async ({ page }) => {
  const pageErrors = [];

  page.on("pageerror", (error) => {
    pageErrors.push(error.message);
  });

  const response = await page.goto("/", {
    waitUntil: "domcontentloaded",
  });

  // The server should respond successfully.
  expect(response).not.toBeNull();
  expect(response.status()).toBeLessThan(400);

  // The document should have a non-empty title.
  await expect(page).toHaveTitle(/.+/);

  // Capture the deployed homepage.
  await page.screenshot({
    path: "test-results/tolnyaya-homepage.png",
    fullPage: true,
  });

  // No uncaught JavaScript errors should occur.
  expect(pageErrors).toEqual([]);
});
