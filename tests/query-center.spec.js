import { test, expect } from "@playwright/test";

test("Query Center accepts a Tamil query and submits it", async ({ page }) => {
  const pageErrors = [];

  page.on("pageerror", (error) => {
    pageErrors.push(error.message);
  });

  await page.goto("/query-center");

  // Verify the Query Center page opens.
  await expect(page.getByText("QUERY CENTER", { exact: true })).toBeVisible();

  // Locate the question field using its visible placeholder.
  const queryInput = page.getByPlaceholder(
    /Enter question in Classical Tamil or English/i,
  );

  await expect(queryInput).toBeVisible();

  // Enter a Tamil question about Tolkāppiyam.
  await queryInput.fill(
    "குறிஞ்சி நிலத்தின் முதற்பொருள், கருப்பொருள், உரிப்பொருள் தொடர்பு எவ்வாறு விளக்கப்படுகிறது?",
  );

  // Verify the Analyze button is available.
  const analyzeButton = page.getByRole("button", {
    name: /Analyze/i,
  });

  await expect(analyzeButton).toBeVisible();
  await expect(analyzeButton).toBeEnabled();

  // Submit the query.
  await analyzeButton.click();

  // Allow time for the first response while we discover the result UI.
  await page.waitForTimeout(15000);

  // Save a screenshot of the resulting interface.
  await page.screenshot({
    path: "test-results/query-center-tamil.png",
    fullPage: true,
  });

  // Print the current page URL and title for diagnostics.
  console.log("Page URL:", page.url());
  console.log("Page title:", await page.title());

  // Fail if the page encounters uncaught JavaScript errors.
  expect(pageErrors).toEqual([]);
});
