// The Elementary icon set (components/ossys-iconsets/Elementary) on the desktop: its drawings of the bundled applications'
// icons show from the start when it is the chosen set. Moved from the base's tests/e2e/modern.spec.ts (its test of every
// set's drawings) with the split.
import { readFileSync } from "node:fs";
import { expect, test, type Locator, type Page } from "@playwright/test";
import { boot } from "@ossys/test-kit/e2e";

test.setTimeout(150_000);

const bar = (page: Page, name: string) => page.locator(`#iconbar .icon[data-icon-name="${name}"]`);
const titled = (page: Page, kind: string, title: RegExp) => page.locator(`.window[data-kind="${kind}"]`).filter({ has: page.locator(".title", { hasText: title }) });
const item = (win: Locator, name: string) => win.locator(".item").filter({ has: win.page().locator("span", { hasText: new RegExp(`^${name.replace(/[!$]/g, "\\$&")}$`) }) });
const apps = (page: Page) => page.locator('.window[data-kind="icons"][data-help^="/apps"]');
async function openApps(page: Page) {
  if ((await apps(page).count()) === 0) await bar(page, "Apps").click();
  // The first Apps of a session waits for the Filer (a program, started once the desktop is shown) and the !Boot files of /apps: long under a loaded Firefox.
  await expect(item(apps(page), "!Edit")).toBeVisible({ timeout: 20_000 });
}

test("the bundled applications' icons are in the Elementary set: its own drawings of them show from the start", async ({ page }) => {
  // (An application's icon as a viewer shows it, and as its set's file has it.)
  const itemSvg = () => item(apps(page), "!Edit").locator("img.sprite").evaluate(async (i: HTMLImageElement) => (await fetch(i.src)).text());
  const drawn = (dir: string) => readFileSync(new URL(`${dir}/!Sprites/!edit.svg`, new URL("../", import.meta.url)), "utf8");
  for (const [options, dir] of [
    [[["desktop.iconset", "/usr/iconsets/Elementary/!Sprites"]], "Elementary"],
  ] as const) {
    // (Init scripts run in the order added at every load: the last sets the options.)
    await page.addInitScript((o) => localStorage.setItem("ossys-options", JSON.stringify(o)), options);
    await boot(page);
    await openApps(page);
    // (The Filer's !Boot files have all been acted on once Apps shows: nothing of an application's own comes after.)
    await expect.poll(itemSvg, { message: dir }).toBe(drawn(dir));
  }
});
