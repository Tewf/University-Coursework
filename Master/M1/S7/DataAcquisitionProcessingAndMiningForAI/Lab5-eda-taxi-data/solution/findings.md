# EDA findings — NYC Yellow Taxi trips, January 2025

**Pair:** Mohamed Ali Tewfik Hamlil, — · **Dataset:** TLC yellow taxi trip records, the course's 200 000-trip sample of January 2025 · **Date:** 2026-10-06
**Rows × columns:** 200 000 × 20 · **File:** `data/raw/taxi_2025_01_sample.parquet`, Parquet


---

## 1. Missingness

**Which columns, and how much?**

| Column | Missing | % | Sentinel |
| --- | ---: | ---: | --- |
| `passenger_count` | 31 054 | 15.5% | 0, 1 423 more rows |
| `RatecodeID` | 31 054 | 15.5% | 99 = unknown, 2 418 more rows |
| `store_and_fwd_flag` | 31 054 | 15.5% | none |
| `congestion_surcharge` | 31 054 | 15.5% | none |
| `Airport_fee` | 31 054 | 15.5% | none |

**Do they go missing together?** All five are missing on the same 31 054 rows (15.5%); the five masks are equal, so this is one gap, not five.

**What is the mechanism?** `payment_type` predicts it exactly: every row with code 0 (Flex Fare, per the TLC data dictionary of 18 March 2025) lacks the five fields and no other row does. The likely cause: a Flex Fare trip is booked at an upfront price, so the fields a metered trip fills (rate code, surcharges, passenger count) are never entered.

**MCAR, MAR or MNAR, and how do you know?** MAR: the gap is explained by an observed column, so it is not MCAR (its share runs from 6.7% of trips at noon to 32.0% at 4 am). Whether the unrecorded values themselves differ (MNAR) cannot be told from this file; it would need the Flex Fare booking records.

**Decision.** Keep the rows, never `dropna()`: that removes 15.5% of trips and all of payment type 0, whose median fare is 14.11 $ against 12.10 $ for the rest. Flex Fare is analysed as its own category; nothing is imputed, since there is no rate code to recover for a trip that had none.

---

## 2. Distributions and outliers

**Per numeric column of interest:**

| Column | min | median | max | Impossible values | Ambiguous values |
| --- | ---: | ---: | ---: | ---: | ---: |
| `fare_amount` | -700 | 12.21 | 800 | 8 284 | — |
| `trip_distance` | 0 | 1.67 | 222167 | 8 | 5 231 (zero) |
| `duration_min` | -0.8 | 11.73 | 1439.45 | 121 | — |
| `passenger_count` | 0 | 1.00 | 8 | 0 | 1 423 (zero) |

**Impossible**.
8 412 rows (4.2%), dropped from every trip analysis and counted apart. The negative fares all come from Vendor 2 and read like reversal entries; the 100-mile rule also catches one plausible trip (126 miles, 360 $, 2 h 19), so it will become a speed rule.

**Extreme but plausible**. 64 fares above 200 $ and 25 trips over 50 miles once cleaned: airport and out-of-town runs, often at a negotiated rate. Kept: real trips, only rare. Not kept as durations: 59 cleaned trips last over 12 hours for a median 1.6 miles, a meter left running.

**Ambiguous**. 6 603 rows. Zero distance (5 231): a cancelled trip with a flat fee, a meter that recorded no distance, or a fixed price with no distance entered; 2 945 are Flex Fare and 458 billed over 50 $, which favours the last two. Zero passengers (1 423): 1 421 come from Vendor 1, a default rather than an empty cab. Both are kept as rows and read as missing in the column concerned.

**Shape.** All right-skewed. Once cleaned the median fare is 12.80 $ against a mean of 18.06 $, the median distance 1.67 miles against 3.09: the median is the typical trip, the mean is pulled up by airport runs.

---

## 3. Temporal patterns

**Range covered:** 2025-01-01 00:00:55 to 2025-01-31 23:59:40: exactly January, nothing from a neighbouring month.

**Gaps:** No empty day. The quietest are 5 January (4 400 trips, a Sunday), 6 January and the 1–2 January holidays, against 6 180 a day on average.

**Cycles:** Hour of day: a peak at 18 h (14 567) and a trough at 4 h (1 096). Day of week: Thursday busiest, Monday quietest, though January 2025 holds five Wednesdays, Thursdays and Fridays and four of the rest, so the totals need dividing by occurrences.

**Timezone:** Naive. The data dictionary defines the timestamps as the moment the meter is engaged and names no zone; New York local time is the reading the 18 h peak supports. January has no daylight-saving change, so no hour is doubled or skipped.

---

## 4. Representativeness

**Who or what is in this dataset?** Yellow-cab trips of January 2025 as recorded by the four meter providers, mostly in Manhattan and to the airports, a 200 000-row sample whose drawing is not documented.

**Who or what is missing?** Green cabs (the outer boroughs), app-based for-hire vehicles (Uber, Lyft), which carry most of the city's rides, every other month and season, and cash tips, which `tip_amount` leaves out by definition.

**One conclusion this data cannot support.** "Cash payers barely tip": the file records cash tips as zero because it does not record them at all.

**Does more data fix it?** No. More January yellow-cab rows sharpen the same population; the gaps are of coverage (no for-hire vehicles, no green cabs, no cash tips) and of recording (Flex Fare fields), and fixing them needs other sources.

---

## 5. What you need to do next


1. **15.5% of trips (Flex Fare) lack five fields** - keep them and analyse
   them as their own category, never `dropna()` - otherwise a payment type and a
   night-heavy slice of the month vanish, trips 2 $ dearer at the median than the rest.
2. **Seven distances of 44 730 to 222 167 miles** - replace the 100-mile cut by a
   speed rule - seven rows decide every distance statistic (r = 0.006 with them,
   0.78 without); the rule costs seven rows and keeps the one real 126-mile trip.
3. **8 284 negative fares, all Vendor 2** - keep
   them out of trip analyses, count them apart as reversals - 4.1%
   of rows; they barely move the correlation but would drag every mean fare down.
