import { expect, test } from "@playwright/test";
import { mockApi, signIn } from "./mock-api";

test.describe("authentication", () => {
  test("the login page offers sign-in and registration", async ({ page }) => {
    await page.goto("/login");
    await expect(page.getByText("Manage your tags, URLs, and files")).toBeVisible();
    await expect(page.getByRole("tab", { name: "Login" })).toBeVisible();
    await expect(page.getByRole("tab", { name: "Register" })).toBeVisible();
    await page.getByRole("tab", { name: "Register" }).click();
    await expect(page.getByLabel("Username *")).toBeVisible();
  });

  test("a protected page redirects anonymous visitors to the login page", async ({ page }) => {
    await mockApi(page);
    await page.goto("/dashboard");
    await expect(page).toHaveURL(/\/login$/);
  });

  test("signing in lands on the dashboard with the user's links", async ({ page }) => {
    await mockApi(page);
    await signIn(page);
    await expect(page).toHaveURL(/\/dashboard$/);
    await expect(page.getByText("Playwright Docs")).toBeVisible();
    await expect(page.getByText("Vite Guide")).toBeVisible();
  });

  test("wrong credentials show an error and stay on the login page", async ({ page }) => {
    await mockApi(page, { loginStatus: 401 });
    await signIn(page);
    await expect(page.getByRole("alert")).toBeVisible();
    await expect(page).toHaveURL(/\/login$/);
  });

  test("the session survives a reload", async ({ page }) => {
    await mockApi(page);
    await signIn(page);
    await expect(page.getByText("Playwright Docs")).toBeVisible();
    await page.reload();
    await expect(page).toHaveURL(/\/dashboard$/);
    await expect(page.getByText("Playwright Docs")).toBeVisible();
  });
});
