from pytest_bdd import given, then, when, parsers

from pages.filter_page import FilterPage
from pages.search_page import SearchPage


@given("the public Rokomari book catalogue", target_fixture="public_book_catalogue")
def public_book_catalogue(page):
    catalogue = FilterPage(page)
    catalogue.open_catalogue()
    page.locator("body").wait_for(state="visible", timeout=30_000)
    return catalogue


@given(
    parsers.parse('public search results for "{query}"'),
    target_fixture="public_search_page",
)
def public_search_results(page, query):
    search = SearchPage(page)
    search.open_search(query)
    page.locator("body").wait_for(state="visible", timeout=30_000)
    return search


@given(
    parsers.parse('the author "{author}" is selected'),
    target_fixture="public_book_catalogue",
)
def selected_author(page, author):
    catalogue = FilterPage(page)
    catalogue.open_catalogue()
    catalogue.apply_author(author)
    page.locator("body").wait_for(state="visible", timeout=30_000)
    return catalogue


@then("author filter controls should be visible")
def author_filters_visible(public_book_catalogue):
    assert public_book_catalogue.author_filter_count() > 0


@then("publisher filter controls should be visible")
def publisher_filters_visible(public_book_catalogue):
    assert public_book_catalogue.publisher_filter_count() > 0


@when(parsers.parse('I apply the author "{author}"'))
def apply_author(request, author):
    if "public_book_catalogue" in request.fixturenames:
        catalogue = request.getfixturevalue("public_book_catalogue")
        catalogue.apply_author(author)
        catalogue.page.locator("body").wait_for(state="visible", timeout=30_000)
        return

    search = request.getfixturevalue("public_search_page")
    author_ids = {
        "আগাথা ক্রিস্টি": "14131",
        "হুমায়ূন আহমেদ": "1",
    }
    author_id = author_ids[author]
    separator = "&" if "?" in search.page.url else "?"
    search.page.goto(
        f"{search.page.url}{separator}authorIds={author_id}",
        wait_until="domcontentloaded",
        timeout=60_000,
    )
    search.page.locator("body").wait_for(state="visible", timeout=30_000)


@then("the author filter should remain selected")
def author_filter_selected(public_book_catalogue):
    assert public_book_catalogue.selected_author_ids()


@then("the result set should update")
def filtered_results_updated(public_book_catalogue):
    assert public_book_catalogue.result_card_count() > 0
    assert "/book/author/" in public_book_catalogue.page.url


@then("the search and author filter should remain active")
def search_filter_active(public_search_page):
    assert "authorIds" in public_search_page.page.url
    assert "term=" in public_search_page.page.url


@when("I navigate to the next result page")
def navigate_next(public_book_catalogue):
    public_book_catalogue.next_page()
    public_book_catalogue.page.locator("body").wait_for(
        state="visible",
        timeout=30_000,
    )


@then("the selected filters should remain applied")
def selected_filters_remain(public_book_catalogue):
    assert (
        "authorIds" in public_book_catalogue.page.url
        or "/book/author/" in public_book_catalogue.page.url
    )


@then("the filtered results should be displayed")
def filtered_results_displayed(public_book_catalogue):
    assert public_book_catalogue.result_card_count() > 0
