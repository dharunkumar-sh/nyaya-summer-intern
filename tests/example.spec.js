import { test, expect } from "@playwright/test";

test("deployed website loads successfully", async ({ page }) => {
  const pageErrors = [];

  page.on("pageerror", (error) => {
    pageErrors.push(error.message);
  });

  const response = await page.goto("/", {
    waitUntil: "domcontentloaded",
  });

  // Verify that the deployed site responds successfully.
  expect(response).not.toBeNull();
  expect(response.status()).toBeLessThan(400);

  // Verify that the page has a title.
  await expect(page).toHaveTitle(/.+/);

  // Capture a screenshot for the testing report.
  await page.screenshot({
    path: "test-results/deployed-homepage.png",
    fullPage: true,
  });

  // Check for uncaught browser JavaScript errors.
  expect(pageErrors).toEqual([]);
});
