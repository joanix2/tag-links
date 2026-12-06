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

test.describe("password reset", () => {
  test("asking for a link shows the confirmation", async ({ page }) => {
    await page.route("**/auth/forgot-password", (route) => route.fulfill({ status: 202, json: { detail: "ok" } }));
    await page.goto("/reset-password");
    await page.getByLabel("Email").fill("me@example.com");
    await page.getByRole("button", { name: /send reset/i }).click();
    await expect(page.getByText("Check your email")).toBeVisible();
  });

  test("a link with a token lets you choose a new password", async ({ page }) => {
    let body: unknown;
    await page.route("**/auth/reset-password", (route) => {
      body = route.request().postDataJSON();
      return route.fulfill({ status: 200, json: { detail: "ok" } });
    });
    await page.goto("/reset-password?token=abc");
    await page.getByLabel("New password").fill("brand-new-pass");
    await page.getByRole("button", { name: /set new password/i }).click();
    await expect(page).toHaveURL(/\/login/);
    expect(body).toEqual({ token: "abc", password: "brand-new-pass" });
  });

  test("an expired link shows the error", async ({ page }) => {
    await page.route("**/auth/reset-password", (route) =>
      route.fulfill({ status: 400, json: { detail: "Invalid or expired reset link" } }));
    await page.goto("/reset-password?token=old");
    await page.getByLabel("New password").fill("brand-new-pass");
    await page.getByRole("button", { name: /set new password/i }).click();
    await expect(page.getByRole("alert")).toContainText("expired");
  });
});
