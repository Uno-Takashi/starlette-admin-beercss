"""Dashboards: cards with figures, charts, and the colours that the documentation of starlette-admin names."""

import pytest
from playwright.sync_api import expect

TEXTS = "primary secondary success info warning danger"
TEXTS += " blue azure indigo purple pink red orange yellow lime green teal cyan"
BUTTONS = "primary secondary success info warning danger"
BUTTONS += " outline-primary outline-secondary outline-success outline-info outline-warning outline-danger"


def test_figures_share_a_row(goto):
    page = goto("widgets")
    cards = page.locator(".row-cards > .col:has(.stat-chart)")
    expect(cards.locator(".apexcharts-canvas")).to_have_count(4)
    # From wide to narrow: a chart keeps the width that it was drawn with until it learns of the new one.
    for width in (1440, 1280, 1024):
        page.set_viewport_size({"width": width, "height": 800})
        assert len({card.bounding_box()["y"] for card in cards.all()}) == 1, width


@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_every_named_colour_can_be_read(goto, contrast, scheme):
    page = goto("widgets", scheme)
    page.locator(".card-body").first.evaluate(
        """(card, [texts, buttons]) => {
            card.innerHTML = `<p id="plain">Text</p><button class="btn">Button</button>`
                + texts.map((name) => `<p class="text-${name}">Text</p>`).join('')
                + buttons.map((name) => `<button class="btn btn-${name}">Button</button>`).join('');
        }""",
        [TEXTS.split(), BUTTONS.split()],
    )
    look = """element => {
        const { color, backgroundColor, borderColor } = getComputedStyle(element);
        return [color, backgroundColor, borderColor].join();
    }"""
    plain = page.locator("#plain").evaluate(look)
    for name in TEXTS.split():
        text = page.locator(f"p.text-{name}")
        assert contrast(text) >= 4.5, name
        # Oat's own primary colour is the one of its text.
        assert name == "primary" or text.evaluate(look) != plain, name
    plain = page.locator("button.btn").first.evaluate(look)
    for name in BUTTONS.split():
        button = page.locator(f"button.btn-{name}")
        assert contrast(button) >= 4.5, name
        assert "primary" in name or button.evaluate(look) != plain, name


def test_a_small_chart_has_the_colour_of_its_text(goto):
    page = goto("widgets")
    card = page.locator(".card:has(.stat-chart)", has_text="Visitors")
    line = card.locator(".apexcharts-area[stroke]:not([stroke=none])")
    area = card.locator(".apexcharts-area[fill]:not([fill=none])")
    for scheme in ("Light", "Dark"):
        page.get_by_role("button", name="Colour scheme").click()
        page.get_by_role("button", name=scheme).click()
        expect(page.locator("html")).to_have_attribute("data-bs-theme", scheme.lower())
        # The colour of a text can fade from one scheme to the other.
        page.wait_for_function(
            "([line, text]) => getComputedStyle(line).stroke === getComputedStyle(text).color",
            arg=[line.element_handle(), card.locator(".text-azure").element_handle()],
        )
        # `color(srgb 0 0.4 0.6 / 0.16)`
        assert area.evaluate("path => getComputedStyle(path).fill").endswith("/ 0.16)")


def test_the_titles_of_a_dark_chart(goto):
    page = goto("widgets", "dark")
    title, label = page.locator(".apexcharts-xaxis-title-text"), page.locator(".apexcharts-xaxis-label").first
    fill = "text => getComputedStyle(text).fill"
    assert title.evaluate(fill) == label.evaluate(fill)


def test_nothing_lies_over_the_top_bar(goto):
    page = goto("widgets")
    page.set_viewport_size({"width": 1280, "height": 400})
    # A chart is drawn again when the window gets another size.
    page.reload()
    expect(page.locator(".apexcharts-toolbar").first).to_be_visible()
    behind = """() => {
        const tool = document.querySelector('.apexcharts-toolbar');
        scrollBy({ top: tool.getBoundingClientRect().y - 20, behavior: 'instant' });
        const { right, top } = tool.getBoundingClientRect();
        const seen = document.elementFromPoint(right - 5, top + 5);
        return [top > 0 && top < 40, seen.closest('.apexcharts-canvas') === null];
    }"""
    assert page.evaluate(behind) == [True, True]
