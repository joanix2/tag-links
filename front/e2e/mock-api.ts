import type { Page, Route } from "@playwright/test";

export const USER = {
  id: "user-1",
  username: "alice",
  email: "alice@example.com",
  full_name: null,
  is_active: true,
  tag_match_mode: "OR",
  profile_picture: null,
  theme: "slate",
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};

export const TAGS = [
  { id: "t-news", user_id: "user-1", name: "news", color: "#3b82f6", description: null, is_system: false, created_at: USER.created_at, updated_at: USER.updated_at },
];

export const LINKS = [
  { id: "u-1", user_id: "user-1", url: "https://playwright.dev", title: "Playwright Docs", description: null, tags: [TAGS[0]], created_at: USER.created_at, updated_at: USER.updated_at },
  { id: "u-2", user_id: "user-1", url: "https://vitejs.dev", title: "Vite Guide", description: null, tags: [], created_at: USER.created_at, updated_at: USER.updated_at },
];

const page_of = (items: unknown[]) => ({ items, total: items.length, skip: 0, limit: 50, has_more: false });
const json = (route: Route, body: unknown, status = 200) => route.fulfill({ status, contentType: "application/json", body: JSON.stringify(body) });

type Options = { loginStatus?: number };

/** Answers every /api call with deterministic data; unknown calls fail loudly. */
export async function mockApi(page: Page, { loginStatus = 200 }: Options = {}) {
  await page.route("**/api/**", (route) => {
    const request = route.request();
    const { pathname } = new URL(request.url());
    const path = pathname.replace(/^.*\/api/, "");
    const method = request.method();

    if (path === "/auth/token" && method === "POST") {
      return loginStatus === 200
        ? json(route, { access_token: "test-token", token_type: "bearer" })
        : json(route, { detail: "Incorrect username or password" }, loginStatus);
    }
    if (path === "/auth/me") return json(route, USER);
    if (path.startsWith("/urls/ids")) return json(route, { ids: LINKS.map((l) => l.id), total: LINKS.length });
    if (path.startsWith("/urls")) return json(route, page_of(LINKS));
    if (path.startsWith("/tags/initialize") || path.startsWith("/tags/migrate")) return json(route, { message: "ok" }, 200);
    if (path.startsWith("/tags")) return json(route, page_of(TAGS));
    return json(route, { detail: `Unmocked ${method} ${path}` }, 501);
  });
}

export async function signIn(page: Page) {
  await page.goto("/login");
  await page.getByLabel("Username").fill("alice");
  await page.getByLabel("Password").fill("s3cret-pass");
  await page.getByRole("button", { name: "Login" }).click();
}
