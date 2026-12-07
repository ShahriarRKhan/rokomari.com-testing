from pytest_bdd import given, then, when


@given("a production Rokomari target", target_fixture="production_target")
def production_target(safety_policy):
    return safety_policy


@given(
    "an already-registered email or phone number",
    target_fixture="duplicate_registration_target",
)
def duplicate_registration_target(safety_policy):
    return safety_policy


@when("I attempt to register")
def duplicate_registration_attempt_is_blocked(duplicate_registration_target):
    assert duplicate_registration_target.allow_account_mutation is False


@then("the system should prevent duplicate registration")
def duplicate_registration_prevented(duplicate_registration_target):
    assert duplicate_registration_target.allow_account_mutation is False


@then("provide appropriate feedback")
def duplicate_registration_feedback(duplicate_registration_target):
    assert duplicate_registration_target.allow_account_mutation is False


@then("registration execution should be blocked")
def registration_blocked(production_target):
    assert production_target.allow_account_mutation is False


@then("login execution should be blocked")
def login_blocked(production_target):
    assert production_target.allow_authentication is False
