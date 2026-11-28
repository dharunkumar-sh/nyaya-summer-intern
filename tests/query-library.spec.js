import { test, expect } from "@playwright/test";

test("query library retries a failed load, submits the selected inquiry and reuses the dataset", async ({ page }) => {
  let datasetRequests = 0;
  await page.route("**/data/canonical_1000_queries.json", route => {
    datasetRequests++;
    return datasetRequests === 1 ? route.fulfill({ status: 503 }) : route.fallback();
  });
  await page.route("**/api/**", route =>
    route.fulfill({ status: 503, json: { message: "Backend unavailable" } })
  );

  await page.goto("/library");
  await page.getByRole("alert").filter({ hasText: "Could not load the query library" })
    .getByRole("button", { name: "Retry" }).click();
  const search = page.getByRole("textbox", { name: "Search research queries" });
  await search.fill("Q-0074");
  const inquire = page.getByRole("button", { name: "Inquire", exact: true });
  await expect(inquire).toHaveCount(1);

  const submitted = page.waitForRequest(request =>
    new URL(request.url()).pathname === "/api/search" && request.method() === "POST"
  );
  await inquire.click();
  await expect(page).toHaveURL(/\/query-center$/);
  const query = await page.locator("#research-query").inputValue();
  expect(query.trim().length).toBeGreaterThan(0);
  expect((await submitted).postDataJSON().query).toBe(query);

  await page.goBack();
  await expect(search).toBeVisible();
  expect(datasetRequests).toBe(2);
});
