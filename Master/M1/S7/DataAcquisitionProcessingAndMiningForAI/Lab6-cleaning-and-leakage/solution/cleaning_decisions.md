# Cleaning decisions — NYC Yellow Taxi, January 2025

As acquired: 200000 rows. After cleaning: 191588 rows.

| what | why | rows |
| --- | --- | ---: |
| drop impossible | negative fare, duration <= 0 or over 100 miles: not a trip | 8412 |
| flag ambiguous, keep | zero distance or zero passengers: undecidable from the file | 5700 |
| add flex_fare, impute passenger_count | MAR on payment_type; median of metered trips = 1 | 26171 |
