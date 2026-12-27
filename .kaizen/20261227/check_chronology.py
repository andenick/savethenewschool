"""Keyboard checks for the two current editions. Requires Playwright and Chromium."""

import hashlib
import json
from pathlib import Path
import shutil
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = "https://chronology.invalid/"


def local(route):
    url = route.request.url
    path = (ROOT / unquote(urlsplit(url).path.lstrip("/"))).resolve()
    if url.startswith(ORIGIN) and path.is_relative_to(ROOT) and path.is_file():
        route.fulfill(path=str(path))
    else:
        route.abort()


def check(page, edition):
    page.goto(ORIGIN + edition + "chronology.html")
    links = page.locator(".year-nav a")
    buttons = page.locator("#chron-filter button")
    assert links.count() == 8 and buttons.count() == 10
    visible = hidden = 0
    for i in [*range(1, buttons.count()), 0]:
        button = buttons.nth(i)
        button.press("Space")
        assert button.get_attribute("aria-pressed") == "true"
        expected = page.evaluate("""() => {
            const topic = document.querySelector('#chron-filter [aria-pressed=true]').dataset.topic;
            return [...document.querySelectorAll('.year-group')].filter(group =>
                [...group.querySelectorAll('.entry')].some(e => topic==='all' || e.dataset.topic===topic)
            ).map(group => '#'+group.id)
        }""")
        shown = page.locator(".year-nav a:visible")
        assert shown.evaluate_all("links=>links.map(a=>a.hash)") == expected
        hidden += links.count() - len(expected)
        for target in expected:
            page.evaluate(
                "target => document.querySelector('.year-nav a[href=\"'+target+'\"]').focus()",
                target,
            )
            page.keyboard.press("Enter")
            assert page.evaluate(
                "target => document.querySelector(target).offsetHeight > 0", target
            )
            assert page.evaluate("location.hash") == target
            assert page.evaluate("document.activeElement.id") == target[1:], (
                f"Focus lost on {target}"
            )
            visible += 1
    assert (visible, hidden) == (53, 27)
    page.go_back()
    page.wait_for_function("document.activeElement.id === location.hash.slice(1)")
    page.go_forward()
    page.wait_for_function("document.activeElement.id === location.hash.slice(1)")
    print(
        edition or "current", visible, "keyboard destinations,", hidden, "hidden links, history OK"
    )


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        page = browser.new_page(viewport={"width": 390, "height": 844}, service_workers="block")
        page.route("**/*", local)
        page.set_default_timeout(15000)
        for edition in ("", "parsonsred/"):
            check(page, edition)
        browser.close()
    entries = json.loads((ROOT / "MANIFEST.json").read_text())["files"]
    for item in entries:
        payload = (ROOT / item["path"]).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == item["sha256"], item["path"]
        assert len(payload) == item["bytes"]
    print(len(entries), "manifest hashes verified")
