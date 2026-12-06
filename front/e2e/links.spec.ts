import { expect, test } from "@playwright/test";
import { makeLink, makeTag, mockApi, signIn } from "./mock-api";

const favoris = makeTag("t-fav", "Favoris", { is_system: true });
const partage = makeTag("t-share", "Partage", { is_system: true });

test.describe("link cards", () => {
  test("tags are listed alphabetically, ignoring case and accents", async ({ page }) => {
    const tags = [makeTag("t1", "Zebra"), makeTag("t2", "apple"), makeTag("t3", "Éclair")];
    await mockApi(page, { links: [makeLink("u1", "Sorted tags", tags)], tags });
    await signIn(page);
    const card = page.locator("div.group").filter({ hasText: "Sorted tags" });
    await expect(card.getByText("Zebra")).toBeVisible();
    const order = await card.getByText(/^(Zebra|apple|Éclair)$/).allTextContents();
    expect(order).toEqual(["apple", "Éclair", "Zebra"]);
  });

  test("liked and shared state is visible without hovering", async ({ page }) => {
    const links = [makeLink("u1", "Liked link", [favoris, partage]), makeLink("u2", "Plain link")];
    await mockApi(page, { links, tags: [favoris, partage] });
    await signIn(page);
    await expect(page.getByText("Plain link")).toBeVisible();

    const opacityOf = (title: string) => page.getByTitle(title, { exact: true }).first().evaluate((el) => getComputedStyle(el).opacity);
    expect(await opacityOf("Unlike")).toBe("1");
    expect(await opacityOf("Unshare")).toBe("1");
    expect(await opacityOf("Like")).toBe("0"); // not liked: revealed on hover only
  });

  test("actions are always visible on a phone-sized screen", async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await mockApi(page, { links: [makeLink("u1", "Mobile link")] });
    await signIn(page);
    await expect(page.getByText("Mobile link")).toBeVisible();
    expect(await page.getByTitle("Like", { exact: true }).first().evaluate((el) => getComputedStyle(el).opacity)).toBe("1");
    expect(await page.getByTitle("Delete", { exact: true }).first().evaluate((el) => getComputedStyle(el).opacity)).toBe("1");
  });

  test("the dashboard does not scroll sideways on a phone-sized screen", async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await mockApi(page, { links: [makeLink("u1", "Mobile link", [makeTag("t1", "a-rather-long-tag-name-for-a-small-screen")])] });
    await signIn(page);
    await expect(page.getByText("Mobile link")).toBeVisible();
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow).toBeLessThanOrEqual(0);
  });
});

test.describe("link form", () => {
  test("a tag created from the dialog stays selected even when the tag list does not contain it", async ({ page }) => {
    const created = { tags: [] as unknown[] };
    const brandNew = makeTag("t-new", "zz-brand-new");
    // the tag list the app loads never includes the new tag (it sits beyond the first page)
    await mockApi(page, { links: [], tags: [makeTag("t1", "aaa")], newTag: brandNew, created });
    await signIn(page);

    await page.getByRole("button", { name: /add link/i }).click();
    await page.getByTitle("Create new tag").click();
    await page.getByPlaceholder(/tag name|name/i).last().fill("zz-brand-new");
    await page.getByRole("button", { name: "Create", exact: true }).click();

    await expect(page.getByText("zz-brand-new")).toBeVisible();
    expect(created.tags).toHaveLength(1);
  });
});
