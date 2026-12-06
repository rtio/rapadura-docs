"""Exercise the built documentation in Chromium using only the local artifact."""
import mimetypes
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import expect, sync_playwright

expect.set_options(timeout=3000)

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

    def test_intro_prompts_without_unavailable_media(self):
        self.page.goto(ORIGIN + "/docs/")
        for lang in ("en", "pt"):
            with self.subTest(lang=lang):
                self.page.locator(f'[data-set-lang="{lang}"]').click()
                intro = self.page.locator(f".l-{lang} .hero-prompt")
                button = intro.get_by_role("button")
                expect(button).to_have_count(1, timeout=1000)
                disclosure = intro.locator("details")
                expect(disclosure).to_have_count(1)
                expect(disclosure.locator("pre")).to_be_hidden()
                button.click()
                expect(disclosure.locator("pre")).to_be_hidden()
                self.assertEqual(self.page.evaluate("navigator.clipboard.readText()"),
                                 intro.locator("pre code").text_content().rstrip("\n"))
                disclosure.locator("summary").press("Enter")
                expect(disclosure.locator("pre")).to_be_visible()
                expect(button).to_be_visible()
                expect(self.page.locator(f".l-{lang} video")).to_have_count(0)

    def test_member_landing_setup_layout_and_links(self):
        self.page.goto(ORIGIN + "/docs/")
        for lang, label, destinations in (
            ("en", "Getting started guides", ["agents-setup.html#manual-setup", "getting-started.html", "search.html"]),
            ("pt", "Guias para começar", ["agentes.html#configuracao-manual", "comecando.html", "busca.html"]),
        ):
            self.page.locator(f'[data-set-lang="{lang}"]').click()
            home = self.page.locator(f".l-{lang}").filter(has=self.page.locator(".hero-prompt"))
            guides = self.page.get_by_role("navigation", name=label)
            links = guides.get_by_role("link")
            self.assertEqual(links.count(), len(destinations))
            for link, destination in zip(links.all(), destinations):
                expect(link).to_have_attribute("href", f"{lang}/{destination}")

            for width in (320, 820, 1280):
                with self.subTest(lang=lang, width=width):
                    self.page.set_viewport_size({"width": width, "height": 900})
                    title = home.get_by_role("heading", level=1).bounding_box()
                    prompt = home.locator(".hero-prompt").bounding_box()
                    if width == 1280:
                        self.assertGreaterEqual(prompt["x"], title["x"] + title["width"])
                    else:
                        self.assertGreaterEqual(prompt["y"], title["y"] + title["height"])
                    self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"), width)
                    for link in links.all():
                        self.assertGreaterEqual(link.bounding_box()["height"], 44)
                        self.assertLessEqual(link.bounding_box()["y"] + 44, 900)

    def test_member_landing_without_scripts(self):
        context = self.browser.new_context(java_script_enabled=False)
        self.addCleanup(context.close)
        context.route("**/*", serve)
        page = context.new_page()
        page.goto(ORIGIN + "/docs/")
        for label, lang in (("EN", "en"), ("PT", "pt")):
            page.get_by_role("link", name=label, exact=True).click()
            expect(page.locator("html")).to_have_attribute("data-lang", lang)
            expect(page.get_by_role("link", name=label, exact=True)).to_have_attribute("aria-current", "page")
            prompt = page.locator(f".l-{lang} .hero-prompt")
            expect(prompt.locator("pre")).to_be_hidden()
            manual = "Copy manually" if lang == "en" else "Copiar manualmente"
            prompt.get_by_role("link", name=manual).click()
            expect(prompt.locator("pre")).to_be_visible()

    def test_member_landing_denied_clipboard(self):
        self.page.add_init_script("Object.defineProperty(navigator, 'clipboard', {value: undefined})")
        self.page.goto(ORIGIN + "/docs/?lang=en")
        prompt = self.page.locator(".l-en .hero-prompt")
        expect(prompt.locator("pre")).to_be_hidden()
        prompt.get_by_role("button").click()
        expect(prompt.locator("pre")).to_be_visible()
        expect(prompt.get_by_role("status")).to_contain_text("copy it manually")

    def test_terminal_steps_can_be_copied_separately(self):
        self.page.goto(ORIGIN + "/docs/")
        for lang in ("en", "pt"):
            self.page.locator(f'[data-set-lang="{lang}"]').click()
            blocks = self.page.locator(f".l-{lang} .terminal .codeblock")
            self.assertEqual(blocks.count(), 3)
            for block, command in zip(blocks.all(), ("curl ", "rapadura login", "rapadura publish ")):
                block.get_by_role("button").click()
                copied = self.page.evaluate("navigator.clipboard.readText()")
                self.assertTrue(copied.startswith(command))
                self.assertEqual(len(copied.splitlines()), 1)

    def test_agent_icons_load_without_legacy_media(self):
        # Production serves /docs/media/ from the legacy gateway, outside
        # this artifact. Bundled agent icons must load without that backend.
        self.page.route("**/docs/media/**", lambda route: route.fulfill(status=404))
        self.page.goto(ORIGIN + "/docs/")
        for lang in ("en", "pt"):
            with self.subTest(lang=lang):
                self.page.locator(f'[data-set-lang="{lang}"]').click()
                icons = self.page.locator(f".l-{lang} .agents img")
                expect(icons).to_have_count(10)
                for icon in icons.all():
                    expect(icon).to_be_visible()
                    self.assertTrue(icon.evaluate("img => img.complete && img.naturalWidth > 0"),
                                    icon.get_attribute("src"))

    def test_agent_shortcuts_open_localized_instructions(self):
        self.page.set_viewport_size({"width": 390, "height": 844})
        for lang in ("en", "pt"):
            self.page.goto(ORIGIN + "/docs/?lang=" + lang)
            home = self.page.locator(f".member-home.l-{lang}")
            dock = home.locator(".agents")
            self.assertLess(home.locator(".lanes").bounding_box()["y"], dock.bounding_box()["y"])
            links = dock.get_by_role("link")
            self.assertEqual(links.count(), 10)
            for link in links.all():
                label = link.inner_text()
                with self.subTest(lang=lang, label=label):
                    self.assertGreaterEqual(link.bounding_box()["height"], 44)
                    link.focus()
                    link.press("Enter")
                    target = self.page.locator(":target")
                    expect(target).to_be_visible()
                    self.assertIn(label.casefold(), target.inner_text().casefold())
                    self.assertIn(f"/docs/{lang}/", self.page.url)
                    self.assertGreaterEqual(target.bounding_box()["y"], self.page.locator(".top").bounding_box()["height"])
                    self.page.go_back()

    def test_link_previews_alternates_and_language_switch(self):
        self.page.goto(ORIGIN + "/docs/en/profiles.html")
        expect(self.page.locator('meta[property="og:locale"]')).to_have_attribute("content", "en_US", timeout=1000)
        expect(self.page.locator('head link[hreflang="pt-BR"]')).to_have_attribute("href", "https://agents.rapadura.net/docs/pt/perfil.html")
        expect(self.page.locator('head link[hreflang="x-default"]')).to_have_attribute("href", "https://agents.rapadura.net/docs/en/profiles.html")
        expect(self.page.locator('nav.side section').first.locator('a.active')).to_have_attribute('href', '/docs/en/profiles.html')
        self.page.goto(ORIGIN + "/docs/")
        for lang, contact in (("pt", "Contato de suporte (EN)"), ("en", "Contact support")):
            self.page.locator(f'[data-set-lang="{lang}"]').click()
            expect(self.page.locator('.foot').get_by_role('link', name=contact)).to_have_attribute(
                'href', '/docs/en/assistant-pages.html#availability-and-help')

    def test_footer_alignment(self):
        for lang, contact in (("pt", "Contato de suporte (EN)"), ("en", "Contact support")):
            self.page.goto(ORIGIN + "/docs/?lang=" + lang)
            self.page.evaluate("document.fonts.ready")
            footer = self.page.locator(".foot")
            brand = footer.get_by_text("rapadura", exact=True)
            address = footer.get_by_role("link", name="https://agents.rapadura.net")
            help_link = footer.get_by_role("link", name=contact)
            for width in (320, 390, 820, 1280):
                with self.subTest(lang=lang, width=width):
                    self.page.set_viewport_size({"width": width, "height": 900})
                    label, url, help_box = (item.bounding_box() for item in (brand, address, help_link))
                    text_top = """element => {
                        const range = document.createRange();
                        range.selectNodeContents(element);
                        return range.getBoundingClientRect().top;
                    }"""
                    self.assertAlmostEqual(brand.evaluate(text_top), address.evaluate(text_top), delta=1)
                    self.assertGreaterEqual(url["height"], 44)
                    self.assertGreaterEqual(help_box["height"], 44)
                    if width <= 390:
                        self.assertAlmostEqual(help_box["x"], url["x"], delta=1)
                        self.assertGreaterEqual(help_box["y"] - (url["y"] + url["height"]), 8)
                        self.assertAlmostEqual(help_link.locator("..").bounding_box()["x"], label["x"], delta=1)
                    else:
                        self.assertAlmostEqual(help_box["y"], url["y"], delta=1)

    def test_sidebar_and_footer(self):
        self.page.goto(ORIGIN + "/docs/en/getting-started.html")
        expect(self.page.locator(".menu")).to_be_hidden(timeout=1000)
        section = self.page.locator("nav.side section").first
        expect(section.locator("h2")).to_have_css("margin-bottom", "16px")
        expect(section.locator("li a").first).to_have_css("height", "44px")
        links = self.page.locator(".side .small a, .foot a")
        self.assertGreaterEqual(links.count(), 4)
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

    def test_portuguese_api_fallback(self):
        self.page.goto(ORIGIN + '/docs/pt/index.html')
        self.page.locator('nav.side').get_by_role('link', name='Exemplos de API (EN)', exact=True).click()
        expect(self.page.locator('.only-en')).to_be_visible()
        expect(self.page.get_by_role('navigation', name='Documentação', exact=True)).to_be_visible()
        expect(self.page.locator('[data-set-lang="pt"]')).to_have_attribute('aria-pressed', 'true')
        expect(self.page.locator('.docs-body')).to_have_attribute('lang', 'en')
        self.page.locator('[data-set-lang="en"]').click()
        self.page.reload()
        expect(self.page.locator('html')).to_have_attribute('data-lang', 'en')
        self.page.locator('[data-set-lang="pt"]').click()
        self.page.reload()
        expect(self.page.locator('.only-en')).to_be_visible()

    def test_search_finds_error_without_staff_results(self):
        self.page.goto(ORIGIN + '/docs/en/search.html?q=grant_denied')
        links = self.page.locator('.search-results a')
        expect(links.first).to_be_visible()
        self.assertTrue(all('/staff/' not in href for href in links.evaluate_all('(links)=>links.map(a=>a.getAttribute("href"))')))

    def test_portuguese_search_normalizes_accents(self):
        self.page.goto(ORIGIN + '/docs/pt/busca.html?q=permissoes')
        expect(self.page.locator('.search-results a[href="/docs/pt/agentes.html"]')).to_be_visible()

    def test_search_empty_state_renders_query_as_text(self):
        self.page.goto(ORIGIN + '/docs/en/search.html')
        self.page.get_by_role('searchbox').fill('<img src=x onerror=alert(1)>')
        self.page.get_by_role('button', name='Search', exact=True).click()
        expect(self.page.locator('.search-status')).to_contain_text('No results')
        expect(self.page.locator('.search-results img')).to_have_count(0)
        expect(self.page.get_by_role('button', name='Clear search', exact=True)).to_be_visible()

    def test_search_failure_can_retry(self):
        attempts = []
        def index(route):
            attempts.append(1)
            if len(attempts) == 1:
                return route.fulfill(status=503, body='unavailable')
            return route.fulfill(path=SITE / 'search/en.json', content_type='application/json')
        self.page.route('**/docs/search/en.json', index)
        self.page.goto(ORIGIN + '/docs/en/search.html?q=grant_denied')
        expect(self.page.locator('.search-status')).to_contain_text('Could not load')
        self.page.get_by_role('button', name='Try again', exact=True).click()
        expect(self.page.locator('.search-results a').first).to_be_visible()
        expect(self.page.get_by_role('searchbox')).to_have_value('grant_denied')

    def test_clearing_search_ignores_pending_results(self):
        pending = []
        self.page.route('**/docs/search/en.json', lambda route: pending.append(route))
        self.page.goto(ORIGIN + '/docs/en/search.html?q=grant_denied')
        expect(self.page.locator('.search-status')).to_contain_text('Searching')
        self.page.get_by_role('button', name='Clear search', exact=True).click()
        self.assertEqual(len(pending), 1)
        pending[0].fulfill(path=SITE / 'search/en.json', content_type='application/json')
        self.page.evaluate('async()=>{await new Promise(requestAnimationFrame);await new Promise(requestAnimationFrame)}')
        expect(self.page.get_by_role('searchbox')).to_have_value('')
        expect(self.page.locator('.search-results a')).to_have_count(0)
        expect(self.page.locator('.search-status')).to_contain_text('Enter a task')

    def test_search_shortcut_preserves_typing(self):
        self.page.goto(ORIGIN + '/docs/en/getting-started.html')
        self.page.keyboard.press('/')
        expect(self.page.get_by_role('searchbox')).to_be_focused()
        self.page.keyboard.type('publish/')
        expect(self.page.get_by_role('searchbox')).to_have_value('publish/')

    def test_typography_weight_landmarks_and_lists(self):
        self.page.goto(ORIGIN + '/docs/en/')
        weights = self.page.locator('.docs-body strong').evaluate_all(
            'els => els.map(el => Number(getComputedStyle(el).fontWeight))'
        )
        self.assertTrue(weights)
        self.assertTrue(all(w <= 600 for w in weights), f'unexpected strong weight: {weights}')
        expect(self.page.locator('.docs-body ol').first.locator('li')).to_have_count(3)

        self.page.goto(ORIGIN + '/docs/cli/rapadura.html')
        expect(self.page.locator('.docs-body h1')).to_have_count(1)

        self.page.goto(ORIGIN + '/docs/en/getting-started.html')
        expect(self.page.locator('nav.toc-nav details.toc')).to_have_count(1)
        self.assertTrue(self.page.locator('footer.foot').evaluate('el => el.closest("main") === null'))

    def test_mobile_drawer_containment_staff_badge_and_reflow(self):
        self.page.set_viewport_size({'width': 390, 'height': 844})
        self.page.goto(ORIGIN + '/docs/en/getting-started.html')
        en_details = self.page.locator('.docs-body details').first
        en_details.locator('summary').click()
        expect(en_details.locator('a[href="https://agents.rapadura.net/dl/"]')).to_be_visible()
        self.assertNotIn('[', en_details.inner_text())

        self.page.goto(ORIGIN + '/docs/pt/comecando.html')
        pt_details = self.page.locator('.docs-body details').first
        pt_details.locator('summary').click()
        expect(pt_details.locator('a[href="https://agents.rapadura.net/dl/"]')).to_be_visible()
        self.assertNotIn('[', pt_details.inner_text())

        self.page.goto(ORIGIN + '/docs/staff/en/')
        expect(self.page.locator('.tag-staff')).to_be_visible()
        self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'), 390)

        self.page.goto(ORIGIN + '/docs/en/getting-started.html')
        menu = self.page.get_by_role('button', name='Menu')
        menu.click()
        expect(self.page.locator('html')).to_have_class('nav-open')
        self.assertTrue(self.page.locator('main.content').evaluate('el => el.inert === true'))
        self.page.keyboard.press('Escape')
        expect(menu).to_be_focused()
        self.assertTrue(self.page.locator('main.content').evaluate('el => el.inert === false'))

        menu.click()
        self.page.evaluate('document.body.click()')
        expect(self.page.locator('html')).not_to_have_class('nav-open')
        expect(menu).to_be_focused()

        menu.click()
        self.page.set_viewport_size({'width': 1280, 'height': 900})
        expect(self.page.locator('body')).not_to_have_class('nav-open')

        target_id = self.page.evaluate('''async () => {
            const links = Array.from(document.querySelectorAll('.toc a[href^="#"]'));
            const pairs = links
                .map(a => [a.getAttribute('href').slice(1), document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))])
                .filter(([, el]) => Boolean(el));
            let prev = pairs[0], next = pairs[pairs.length - 1];
            for (let i = 0; i < pairs.length - 1; i++) {
                if (pairs[i + 1][1].offsetTop - pairs[i][1].offsetTop > 350) {
                    prev = pairs[i];
                    next = pairs[i + 1];
                    break;
                }
            }
            window.scrollTo(0, next[1].offsetTop - 20);
            await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
            window.scrollTo(0, Math.max(0, prev[1].offsetTop + 20));
            await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
            return decodeURIComponent(prev[0]);
        }''')
        expect(self.page.locator(f'.toc a[href="#{target_id}"]')).to_have_attribute('aria-current', 'location')

        self.page.set_viewport_size({'width': 320, 'height': 568})
        self.page.goto(ORIGIN + '/docs/en/rules.html')
        self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'), 320)

        self.page.set_viewport_size({'width': 390, 'height': 844})
        for lang in ('en', 'pt'):
            with self.subTest(shared_drawer_lang=lang):
                self.page.goto(f'{ORIGIN}/docs/cli/rapadura.html?lang={lang}')
                shared_menu = self.page.get_by_role('button', name='Menu')
                shared_menu.click()
                expect(self.page.locator(f'.side.l-{lang} a').first).to_be_focused()
                self.page.keyboard.press('Escape')
                expect(shared_menu).to_be_focused()

    def test_ask_quote_copy_and_search_highlights(self):
        self.page.goto(ORIGIN + '/docs/?lang=en')
        self.page.locator('.l-en .ask-copy').first.click()
        copied = self.page.evaluate('navigator.clipboard.readText()')
        self.assertIn('Draft the PHP Sobral meetup site', copied)

        self.page.goto(ORIGIN + '/docs/en/search.html?q=grant_denied')
        marks = self.page.locator('.search-results mark')
        expect(marks.first).to_be_visible()
        excerpts = self.page.locator('.search-results p').evaluate_all('els => els.map(el => el.textContent)')
        self.assertTrue(any(text.startswith('…') for text in excerpts))
        texts = marks.evaluate_all('els => els.map(el => el.textContent.toLowerCase())')
        self.assertTrue(all(t == 'grant_denied' for t in texts), f'misaligned search marks: {texts}')

        self.page.goto(ORIGIN + '/docs/pt/busca.html?q=permissoes')
        expect(self.page.locator('.search-results mark').first).to_be_visible()
        pt_marks = self.page.locator('.search-results mark').evaluate_all('els => els.map(el => el.textContent.toLowerCase())')
        self.assertTrue(pt_marks and all(t in ('permissões', 'permissoes') for t in pt_marks), f'misaligned pt search marks: {pt_marks}')

        synthetic_ctx = self.browser.new_context(viewport={'width': 1440, 'height': 900})
        self.addCleanup(synthetic_ctx.close)
        def serve_ellipsis(route):
            if route.request.url.endswith('/docs/search/en.json'):
                payload = {
                    'schemaVersion': 1,
                    'entries': [
                        {
                            'title': 'Ellipsis offset fixture',
                            'text': ('…' * 50) + ' check grant_denied details',
                            'url': '/docs/en/errors.html',
                            'language': 'en',
                        },
                        {
                            'title': 'Long ellipsis offset fixture',
                            'text': 'intro ' + ('…' * 80) + ' check grant_denied details',
                            'url': '/docs/en/getting-started.html',
                            'language': 'en',
                        },
                    ],
                }
                return route.fulfill(status=200, content_type='application/json', body=__import__('json').dumps(payload))
            return serve(route)
        synthetic_ctx.route('**/*', serve_ellipsis)
        syn_page = synthetic_ctx.new_page()
        syn_page.goto(ORIGIN + '/docs/en/search.html?q=grant_denied')
        syn_marks = syn_page.locator('.search-results mark')
        expect(syn_marks).to_have_count(2)
        self.assertEqual(
            syn_marks.evaluate_all('els => els.map(el => el.textContent)'),
            ['grant_denied', 'grant_denied'],
        )


if __name__ == "__main__":
    unittest.main()
