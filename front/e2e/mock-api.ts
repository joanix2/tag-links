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

type Options = {
  loginStatus?: number;
  links?: unknown[];
  tags?: unknown[];
  /** Tags returned by POST /tags/ (also recorded in `created`). */
  newTag?: Record<string, unknown>;
  created?: { tags: unknown[] };
};

export const makeTag = (id: string, name: string, extra: Record<string, unknown> = {}) => ({
  id,
  user_id: "user-1",
  name,
  color: "#3b82f6",
  description: null,
  is_system: false,
  created_at: USER.created_at,
  updated_at: USER.updated_at,
  ...extra,
});

export const makeLink = (id: string, title: string, tags: ReturnType<typeof makeTag>[] = []) => ({
  id,
  user_id: "user-1",
  url: `https://example.com/${id}`,
  title,
  description: null,
  tags,
  created_at: USER.created_at,
  updated_at: USER.updated_at,
});

/** Answers every /api call with deterministic data; unknown calls fail loudly. */
export async function mockApi(page: Page, { loginStatus = 200, links = LINKS, tags = TAGS, newTag, created }: Options = {}) {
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
    if (path.startsWith("/urls/ids")) return json(route, { ids: (links as { id: string }[]).map((l) => l.id), total: links.length });
    if (path.startsWith("/urls")) return json(route, page_of(links));
    if (path.startsWith("/tags/initialize") || path.startsWith("/tags/migrate")) return json(route, { message: "ok" }, 200);
    if (path === "/tags/" && method === "POST" && newTag) {
      created?.tags.push(request.postDataJSON());
      return json(route, newTag, 201);
    }
    if (path.startsWith("/tags")) return json(route, page_of(tags));
    return json(route, { detail: `Unmocked ${method} ${path}` }, 501);
  });
}

export async function signIn(page: Page) {
  await page.goto("/login");
  await page.getByLabel("Username").fill("alice");
  await page.getByLabel("Password").fill("s3cret-pass");
  await page.getByRole("button", { name: "Login" }).click();
}
