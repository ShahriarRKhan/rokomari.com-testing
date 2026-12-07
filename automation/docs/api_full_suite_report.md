# Rokomari API Full Suite Report

## Consolidated HTML report

- [rokomari_api_test_suite.html](../reports/rokomari_api_test_suite.html)

## Summary

| Metric | Count |
| --- | ---: |
| Designed scenarios | 6 |
| Passed | 4 |
| Failed | 1 |
| Blocked | 1 |
| Skipped | 0 |

Note: API-BS-01, API-BS-02, and API-BS-03 are passed at the public HTML level. API-BS-06 is passed at the browser-rendered HTML/DOM level.

## JSON scenarios

The real JSON search-autocomplete endpoint was identified:

`https://next.rokomari.com/ecom/api/searchautocomplete/v2`

The endpoint requires browser-provided application authentication. Direct replay returned `401 Invalid API Key`, and no API key was copied into source or evidence.

The browser-observed valid Himu payload showed `modelSearches[].label`. A repeat browser test did not consistently capture the endpoint and recorded a failed assertion plus third-party 503 resources.

No JSON pass is claimed for API-BS-04 or API-BS-05 until a completed browser-captured payload is persisted and rerun successfully.
