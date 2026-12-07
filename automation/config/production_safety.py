import os
from dataclasses import dataclass
from urllib.parse import urlparse


BLOCKED_PATHS = (
    "/login",
    "/signup",
    "/register",
    "/checkout",
    "/payment",
    "/cart",
)


@dataclass(frozen=True)
class ProductionSafetyPolicy:
    base_url: str = "https://www.rokomari.com"
    allow_authentication: bool = False
    allow_account_mutation: bool = False
    allow_checkout: bool = False
    allow_payment: bool = False
    allow_mutating_methods: bool = False

    @classmethod
    def from_environment(cls):
        return cls(
            base_url=os.getenv("ROKOMARI_BASE_URL", "https://www.rokomari.com").rstrip(
                "/"
            ),
            allow_authentication=os.getenv("ALLOW_AUTHENTICATION", "false").lower()
            == "true",
            allow_account_mutation=os.getenv("ALLOW_ACCOUNT_MUTATION", "false").lower()
            == "true",
            allow_checkout=os.getenv("ALLOW_CHECKOUT", "false").lower() == "true",
            allow_payment=os.getenv("ALLOW_PAYMENT", "false").lower() == "true",
            allow_mutating_methods=os.getenv(
                "ALLOW_MUTATING_METHODS", "false"
            ).lower()
            == "true",
        )

    def validate(self):
        if urlparse(self.base_url).hostname not in (
            "www.rokomari.com",
            "rokomari.com",
        ):
            raise RuntimeError(
                "Live-production safety mode requires the Rokomari base URL."
            )
        if any(
            (
                self.allow_authentication,
                self.allow_account_mutation,
                self.allow_checkout,
                self.allow_payment,
                self.allow_mutating_methods,
            )
        ):
            raise RuntimeError(
                "Mutating, authenticated, checkout, and payment actions are disabled."
            )

    def is_blocked_navigation(self, url):
        parsed = urlparse(url)
        path = parsed.path.rstrip("/") or "/"
        if parsed.hostname not in ("www.rokomari.com", "rokomari.com"):
            return True
        return any(
            path == blocked_path or path.startswith(f"{blocked_path}/")
            for blocked_path in BLOCKED_PATHS
        )
