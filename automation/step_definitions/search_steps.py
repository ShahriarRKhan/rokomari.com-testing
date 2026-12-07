from pytest_bdd import given, then, when, parsers

from pages.search_page import SearchPage


@given("the public Rokomari search page", target_fixture="public_search_page")
def public_search_page(page):
    return SearchPage(page)


@when(parsers.parse('I search for "{query}"'))
def search_for_query(public_search_page, query):
    public_search_page.open_search(query)


@when(parsers.parse('I search for the exact title "{query}"'))
def search_for_exact_title(public_search_page, query):
    public_search_page.open_search(query)


@then(parsers.parse('relevant results matching "{query}" should be displayed'))
def exact_title_results(public_search_page, query):
    body = public_search_page.page.locator("body").inner_text()
    assert query in body
    assert public_search_page.result_card_count() > 0


@then("an appropriate no-results or empty state should be displayed")
def no_results_state(public_search_page):
    body = public_search_page.page.locator("body").inner_text()
    assert "Internal Server Error" not in body
    assert "Application Error" not in body
    assert public_search_page.result_card_count() == 0
