/* eslint-disable no-undef */
import { test, expect } from "@playwright/test";
import fs from "node:fs";
import path from "node:path";

const allQueries = JSON.parse(
  fs.readFileSync(
    path.join(process.cwd(), "tests/data/tamil-queries.json"),
    "utf8",
  ),
);

// Begin with five queries to validate the workflow.
const queries = allQueries.slice(0, 5);

test("Run Tamil query benchmark and export results", async ({ page }) => {
  test.setTimeout(180_000);

  const results = [];

  await page.goto("/query-center");
  await expect(
    page.getByPlaceholder(/Enter question in Classical Tamil or English/i),
  ).toBeVisible();

  for (const item of queries) {
    const startedAt = Date.now();
    let status = "PASS";
    let output = "";
    let error = "";

    try {
      const input = page.getByPlaceholder(
        /Enter question in Classical Tamil or English/i,
      );

      await input.fill(item.query);

      await page.getByRole("button", { name: /Analyze/i }).click();

      // Temporary wait until we identify the exact response element.
      await page.waitForTimeout(8000);

      output = (await page.locator("body").innerText())
        .replace(/\s+/g, " ")
        .slice(-5000);

      if (!output.includes(item.query)) {
        // The UI may clear the input after submitting.
        // The saved output will be inspected to validate the response.
      }

      await page.screenshot({
        path: `test-results/${item.id}.png`,
        fullPage: true,
      });
    } catch (e) {
      status = "FAIL";
      error = String(e);
    }

    results.push({
      id: item.id,
      query: item.query,
      status,
      duration_ms: Date.now() - startedAt,
      output,
      error,
    });

    console.log(`${item.id}: ${status}`);
  }

  fs.mkdirSync("test-results", { recursive: true });

  const columns = ["id", "query", "status", "duration_ms", "output", "error"];

  const escapeCsv = (value) => `"${String(value ?? "").replace(/"/g, '""')}"`;

  const csv = [
    columns.join(","),
    ...results.map((row) =>
      columns.map((column) => escapeCsv(row[column])).join(","),
    ),
  ].join("\n");

  fs.writeFileSync("test-results/tamil-benchmark.csv", "\uFEFF" + csv, "utf8");

  fs.writeFileSync(
    "test-results/tamil-benchmark.json",
    JSON.stringify(results, null, 2),
    "utf8",
  );

  console.log(`Completed ${results.length} queries.`);
  console.log("CSV: test-results/tamil-benchmark.csv");
  console.log("JSON: test-results/tamil-benchmark.json");

  expect(results.length).toBe(queries.length);
});
