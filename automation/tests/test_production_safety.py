import pytest

from config.production_safety import ProductionSafetyPolicy


def test_default_safety_policy_blocks_mutating_modes():
    policy = ProductionSafetyPolicy.from_environment()
    policy.validate()

    assert policy.allow_authentication is False
    assert policy.allow_account_mutation is False
    assert policy.allow_checkout is False
    assert policy.allow_payment is False
    assert policy.allow_mutating_methods is False


@pytest.mark.parametrize(
    ("url", "blocked"),
    [
        ("https://www.rokomari.com/", False),
        ("https://www.rokomari.com/search?term=Himu", False),
        ("https://www.rokomari.com/book", False),
        ("https://www.rokomari.com/login", True),
        ("https://www.rokomari.com/signup", True),
        ("https://www.rokomari.com/checkout", True),
        ("https://www.rokomari.com/checkout/address", True),
        ("https://www.rokomari.com/payment", True),
        ("https://www.rokomari.com/payment/verify", True),
        ("https://example.com/", True),
    ],
)
def test_navigation_safety(url, blocked):
    policy = ProductionSafetyPolicy()
    assert policy.is_blocked_navigation(url) is blocked
