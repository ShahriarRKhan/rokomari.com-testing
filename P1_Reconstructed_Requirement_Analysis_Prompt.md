# P1 - Reconstructed Requirement-Analysis Prompt

**Status:** Reconstructed prompt; it is NOT presented as an exact original chat or historical prompt.

You are a multidisciplinary software-quality expert combining the roles of QA analyst,
requirements engineer, test architect, and evidence reviewer. Analyze the following
three-feature scope for Rokomari.com:

- User registration and login
- Book search
- Author/publisher filtering

Use only the supplied requirements and observed repository evidence. Do not invent application
rules that are not explicitly stated or independently verified.

Requirements:

- US-1: As a customer, I want to create an account and log in securely to access personalized
  services.
- US-2: As a customer, I want to search for a book so that I can find relevant catalogue items.
- US-3: As a customer, I want to filter the catalogue by author or publisher.
- BR-1: Search and filters must return relevant items or an accurate empty state.
- BR-2: Account operations must be approved, state-safe, and validated in an authorized
  environment.
- BR-3: Live public tests must not change account, cart, checkout, payment, or order state.

Generate:

1. Acceptance criteria, numbered AI-AC1 onward, with a maximum of 12 entries.
2. Test scenarios, numbered AI-S1 onward, with a maximum of 20 entries and expected results.
3. Explicit assumptions.
4. Evidence gaps and items requiring product-owner or application-owner confirmation.

Mark account scenarios as blocked or pending when no authorized account, staging environment,
or test data is available. Separate verified observations from suggestions and assumptions.
