Job Feed – Code Changes and Notes

Changes Made

1. city name normalization (normalize city)

initial code --> return CITY_ALIASES.get(c, c.title())
modified code --> return CITY_ALIASES.get(c.lower(), c.title())

Reason:

Added .lower() to make city alias matching case-insensitive.
Handles different capitalization formats.

Examples:

bangalore → Bengaluru
Bangalore → Bengaluru
PUNE → Pune


2. Minimum Experience Calculation (min_years)

initial code --> return int(nums[-1]) if nums else None
modified code -->  return int(nums[0]) if nums else None

Reason:

Changed from the last number to the first number.
Selects the minimum experience requirement from a range.

Examples:

0-2 yrs → 0
1-3 years → 1
5+ years → 5

3. Duplicate Job Removal (dedupe)

initial code --> k = (j["company"], j["title"], j["city"])
modified code --> k = (j["company"].lower(), j["title"].lower(), j["city"].lower())

Reason:

Added .lower() to all three fields.
Makes duplicate detection case-insensitive.
Prevents duplicate job postings caused by differences in capitalization.

Example:

Two records with:

Company: Acme Labs and Acme Labs
Title: Data Analyst and DATA ANALYST
City: Pune and pune

Are treated as the same job