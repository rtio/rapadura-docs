"""Exercise the built documentation in Chromium using only the local artifact."""
import mimetypes
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import expect, sync_playwright

SITE = Path("site").resolve()
ORIGIN = "https://docs.example.test"


def serve(route):
    url = urlsplit(route.request.url)
    if url.hostname != "docs.example.test" or not url.path.startswith("/docs/"):
        return route.abort()
    path = (SITE / unquote(url.path[6:])).resolve()
    if path.is_dir():
        path /= "index.html"
    if not path.is_relative_to(SITE) or not path.is_file():
        return route.fulfill(status=404)
    return route.fulfill(path=path, content_type=mimetypes.guess_type(path)[0] or "application/octet-stream")


class PresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        cls.browser = driver.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        context = self.browser.new_context(viewport={"width": 1440, "height": 900},
                                           permissions=["clipboard-read", "clipboard-write"])
        self.addCleanup(context.close)
        context.route("**/*", serve)
        self.page = context.new_page()

    def test_intro_prompts_and_posters(self):
        self.page.goto(ORIGIN + "/docs/")
        for lang in ("en", "pt"):
            with self.subTest(lang=lang):
                self.page.locator(f'[data-set-lang="{lang}"]').click()
                intro = self.page.locator(f".l-{lang} .hero-prompt")
                button = intro.get_by_role("button")
                expect(button).to_have_count(1, timeout=1000)
                button.click()
                self.assertEqual(self.page.evaluate("navigator.clipboard.readText()"),
                                 intro.locator("pre code").text_content().rstrip("\n"))
                video = self.page.locator(f".l-{lang} video")
                width = video.evaluate("""async video => {
                    const poster = new Image();
                    poster.src = video.poster;
                    await poster.decode();
                    return poster.naturalWidth;
                }""")
                self.assertEqual(width, 1920)

    def test_link_previews_alternates_and_language_switch(self):
        self.page.goto(ORIGIN + "/docs/en/profiles.html")
        expect(self.page.locator('meta[property="og:locale"]')).to_have_attribute("content", "en_US", timeout=1000)
        expect(self.page.locator('head link[hreflang="pt-BR"]')).to_have_attribute("href", "https://agents.rapadura.net/docs/pt/perfil.html")
        expect(self.page.locator('head link[hreflang="x-default"]')).to_have_attribute("href", "https://agents.rapadura.net/docs/en/profiles.html")
        expect(self.page.locator('nav.side section').first.locator('a.active')).to_have_attribute('href', '/docs/en/profiles.html')
        self.page.goto(ORIGIN + "/docs/")
        for lang, contact in (("pt", "Dúvidas? Fale com o administrador."), ("en", "Questions? Ask the administrator.")):
            self.page.locator(f'[data-set-lang="{lang}"]').click()
            expect(self.page.locator('.foot')).to_contain_text(contact, use_inner_text=True)

    def test_sidebar_and_footer(self):
        self.page.goto(ORIGIN + "/docs/en/getting-started.html")
        expect(self.page.locator(".menu")).to_be_hidden(timeout=1000)
        section = self.page.locator("nav.side section").first
        expect(section.locator("h2")).to_have_css("margin-bottom", "16px")
        expect(section.locator("li a").first).to_have_css("height", "44px")
        links = self.page.locator(".side .small a, .foot a")
        self.assertEqual(links.count(), 4)
        for theme in ("light", "dark"):
            self.page.emulate_media(color_scheme=theme)
            for link in links.all():
                expect(link).to_have_css("text-decoration-line", "underline")
                self.assertTrue(link.evaluate("""a => {
                    const probe = a.cloneNode(false);
                    a.after(probe);
                    probe.style.color = 'var(--rp-link-strong)';
                    const matches = getComputedStyle(a).color === getComputedStyle(probe).color;
                    probe.remove();
                    return matches;
                }"""))
        self.page.set_viewport_size({"width": 390, "height": 844})
        menu = self.page.get_by_role("button", name="Menu")
        expect(menu).to_be_visible()
        menu.click()
        expect(menu).to_have_attribute("aria-expanded", "true")
        expect(section).to_be_visible()


if __name__ == "__main__":
    unittest.main()
