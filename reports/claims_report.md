# Healthcare Data - claims pipeline report

Generated 2026-12-05 17:19 UTC. All data is synthetic - no real member, patient or plan information.

**9500 claims** in store. Billed $22,922,464, paid $12,957,913, denied 1270 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Billed | Allowed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025-11 | 18 | $5,840 | $4,755 | $4,019 | 11.1% |
| 2025-12 | 44 | $45,779 | $36,033 | $31,423 | 9.1% |
| 2026-01 | 31 | $69,438 | $54,037 | $43,702 | 0.0% |
| 2026-02 | 32 | $69,848 | $53,159 | $26,265 | 12.5% |
| 2026-03 | 45 | $144,754 | $103,258 | $90,177 | 11.1% |
| 2026-04 | 48 | $109,782 | $90,132 | $76,083 | 8.3% |
| 2026-05 | 43 | $161,609 | $121,321 | $113,180 | 11.6% |
| 2026-06 | 46 | $186,994 | $150,110 | $122,054 | 15.2% |
| 2026-07 | 47 | $107,464 | $88,764 | $71,460 | 8.5% |
| 2026-08 | 646 | $1,663,812 | $1,276,210 | $941,182 | 11.9% |
| 2026-09 | 3010 | $7,075,258 | $5,425,290 | $4,119,560 | 13.2% |
| 2026-10 | 3053 | $7,149,843 | $5,438,112 | $3,891,426 | 14.3% |
| 2026-11 | 2390 | $6,075,023 | $4,667,113 | $3,402,379 | 13.1% |
| 2026-12 | 47 | $57,018 | $47,829 | $25,002 | 21.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.8% |
| 2026-09 | 3010 | 31.7% |
| 2026-10 (largest) | 3053 | 32.1% |
| 2026-11 | 2390 | 25.2% |
| 2026-12 | 47 | 0.5% |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

| Month | Origin family | Claims | Share of month | Denial rate |
| --- | --- | ---: | ---: | ---: |
| 2025-12 | generated | 1 | 2.4% | 0.0% |
| 2025-12 | regenerated | 41 | 97.6% | 4.9% |
| 2026-01 | regenerated | 31 | 100.0% | 0.0% |
| 2026-02 | regenerated | 32 | 100.0% | 12.5% |
| 2026-03 | generated | 1 | 2.3% | 0.0% |
| 2026-03 | regenerated | 43 | 97.7% | 9.3% |
| 2026-04 | generated | 2 | 4.3% | 0.0% |
| 2026-04 | regenerated | 45 | 95.7% | 6.7% |
| 2026-05 | generated | 2 | 4.8% | 50.0% |
| 2026-05 | regenerated | 40 | 95.2% | 7.5% |
| 2026-06 | regenerated | 45 | 100.0% | 13.3% |
| 2026-07 | generated | 1 | 2.2% | 100.0% |
| 2026-07 | regenerated | 45 | 97.8% | 4.4% |
| 2026-08 | generated | 100 | 15.8% | 10.0% |
| 2026-08 | regenerated | 535 | 84.2% | 10.5% |
| 2026-09 | generated | 1412 | 47.6% | 12.4% |
| 2026-09 | regenerated | 1553 | 52.4% | 11.5% |
| 2026-10 | generated | 1448 | 48.0% | 14.8% |
| 2026-10 | regenerated | 1571 | 52.0% | 12.0% |
| 2026-11 | generated | 1349 | 56.9% | 13.9% |
| 2026-11 | regenerated | 1022 | 43.1% | 10.6% |
| 2026-12 | generated | 47 | 100.0% | 21.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1653 | $2,492 | $2,357,777 | 12.3% |
| R51 | Headache | 1670 | $2,409 | $2,180,991 | 14.1% |
| J06.9 | Acute upper respiratory infection | 1671 | $2,329 | $2,171,621 | 14.3% |
| Z00.00 | General adult medical exam | 1242 | $3,024 | $2,155,310 | 13.9% |
| M54.5 | Low back pain | 1670 | $2,160 | $2,099,502 | 12.9% |
| E11.9 | Type 2 diabetes without complications | 1594 | $2,212 | $1,992,712 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 202 | 12.9% | $11,686 |
| R51 | 80053 | 199 | 12.1% | $9,280 |
| R51 | 93000 | 199 | 11.1% | $11,456 |
| M54.5 | 85025 | 191 | 14.1% | $5,794 |
| R51 | 43239 | 188 | 17.5% | $214,757 |
| J06.9 | 99285 | 187 | 12.8% | $110,711 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7302 | 76.9% | $17,372,635 | $11,393,572 |
| adjusted | 927 | 9.8% | $2,414,900 | $1,564,341 |
| denied | 1271 | 13.4% | $3,134,929 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 398 | missing prior authorization | 26.9% |
| 2026-10 | 437 | missing prior authorization | 27.5% |
| 2026-11 | 314 | out-of-network provider | 24.5% |
| 2026-12 | 10 | timely filing exceeded | 30.0% |

## Denial reasons

- missing prior authorization (301)
- out-of-network provider (295)
- not medically necessary (294)
- timely filing exceeded (277)
- duplicate claim (104)

## Plan mix

- EPO: 2431
- HMO: 2389
- PPO: 2341
- HDHP: 2339

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2431 | 13.8% | 54.6% |
| HMO | 2389 | 13.6% | 56.2% |
| PPO | 2341 | 12.8% | 55.1% |
| HDHP | 2339 | 13.3% | 59.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2042 | 22.7% | 16.3% |
| EPO | 2096 | 23.5% | 15.4% |
| HMO | 2064 | 22.7% | 15.2% |
| HDHP | 2027 | 22.1% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,134,929.44 | 13.7% |
| Network discount | $4,491,465.58 | 19.6% |
| Member share | $2,338,155.48 | 10.2% |
| Plan paid | $12,957,913.22 | 56.5% |
| Total billed | $22,922,463.72 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2339 | $149.61 | $2,673.04 | $32,653.53 |
| PPO | 2341 | $149.45 | $2,545.72 | $32,535.02 |
| HMO | 2389 | $148.37 | $2,566.35 | $31,993.47 |
| EPO | 2431 | $144.92 | $2,500.17 | $31,233.57 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9500 claims: chi2 = 1.189, df = 3, p = 0.7557. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9500 claims: chi2 = 10.224, df = 5, p = 0.0691. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1982 members with claims: mean 4.793, variance 4.81, variance-to-mean ratio 1.004. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.97 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.97 | 1.54x |
| CLM-61205-B03-000009 | 80053 | 119.73 | 77.97 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.97 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.97 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2431 | 13.8% | 867,890.03 | 15.7% |
| PPO | 2341 | 12.8% | 857,263.90 | 14.9% |
| HMO | 2389 | 13.6% | 768,987.34 | 14.2% |
| HDHP | 2339 | 13.3% | 640,788.17 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 578 | 45.5% | 1,547,202.53 |
| network / coverage | 295 | 23.2% | 755,016.73 |
| clinical review | 294 | 23.1% | 650,060.56 |
| billing error | 104 | 8.2% | 182,649.62 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7302 | 7302 | 84.9% | 77.5% |
| adjusted | 927 | 927 | 84.5% | 78.1% |
| denied | 1271 | 1168 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 277 | $785,662 | 25.1% | $2,836 |
| missing prior authorization | 301 | $761,540 | 24.3% | $2,530 |
| out-of-network provider | 295 | $755,017 | 24.1% | $2,559 |
| not medically necessary | 294 | $650,061 | 20.7% | $2,211 |
| duplicate claim | 104 | $182,650 | 5.8% | $1,756 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 242 (255 later claims)
- Later claims denied as duplicate: 104
- Later claims still paid: 139 ($249,928 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 93 | 4.7% | $94,192 | 0.7% |
| 2 claims | 209 | 10.5% | $515,621 | 4.0% |
| 3 claims | 291 | 14.7% | $1,166,896 | 9.0% |
| 4+ claims | 1389 | 70.1% | $11,181,204 | 86.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2801 | 29.5% | $109,082 | 0.8% | 13.1% |
| $100-$999 | 4414 | 46.5% | $805,331 | 6.2% | 13.5% |
| $1,000-$9,999 | 1537 | 16.2% | $1,554,491 | 12.0% | 13.3% |
| $10,000+ | 748 | 7.9% | $10,489,009 | 81.0% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,500 | 9,500 | yes |
| claims: plan mix | 9,500 | 9,500 | yes |
| claims: plan performance | 9,500 | 9,500 | yes |
| claims: age bands | 9,500 | 9,500 | yes |
| claims: cost per member | 9,500 | 9,500 | yes |
| paid $: monthly view | 12,957,913.22 | 12,957,913.22 | yes |
| paid $: age bands | 12,957,900.1 | 12,957,913.22 | yes |
| denied claims: reasons | 1,271 | 1,271 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4363 |
| regenerated-2026-11-21 | 553 |
| regenerated-2026-11-21+2026-11-22 | 12 |
| regenerated-2026-11-21+2026-11-22+2026-11-23 | 71 |
| regenerated-2026-11-21+2026-11-23 | 2667 |
| regenerated-2026-11-22 | 1 |
| regenerated-2026-11-22+2026-11-23 | 33 |
| regenerated-2026-11-23 | 1800 |

## Cost per member by plan

Distinct synthetic members, claims and paid dollars per member in the store. Not a true PMPM: there is no enrollment data. Illustrative only.

| Plan | Members | Claims | Claims / member | Paid / member |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 468 | 2339 | 5.00 | $7,947 |
| PPO | 502 | 2341 | 4.66 | $6,309 |
| HMO | 505 | 2389 | 4.73 | $6,032 |
| EPO | 507 | 2431 | 4.79 | $5,968 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 99214 | 829 | $139,323 | $107,595 | 77.2% |
| 27447 | 645 | $16,021,045 | $12,377,873 | 77.3% |
| 99213 | 835 | $100,309 | $77,583 | 77.3% |
| 43239 | 860 | $1,781,290 | $1,378,283 | 77.4% |
| 93000 | 905 | $89,835 | $69,625 | 77.5% |
| 99285 | 861 | $914,533 | $708,982 | 77.5% |

## Paid-amount concentration

Share of total paid (9500 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 95 | 17.8% |
| top 5% | 475 | 66.7% |
| top 10% | 950 | 85.2% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 301 | 85025 (13%), 70450 (12%), 97110 (12%) |
| out-of-network provider | 295 | 99285 (13%), 93000 (13%), 80053 (12%) |
| not medically necessary | 294 | 43239 (14%), 99285 (12%), 93000 (11%) |

## Data quality gates

14 of 14 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| one member per claim | 0 | pass |
| billed within procedure range | 0 | pass |
| known diagnosis codes | 0 | pass |
| service dates | 0 | pass |
| member consistency | 0 | pass |
| age plausibility | 0 | pass |
| duplicate denials supported | 0 | pass |
| service month concentration | 0 | pass |
| status vocabulary and ids | 0 | pass |
| plan and age vocabulary | 0 | pass |
| data origin tags | 0 | pass |
| repair tag provenance | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 748 | $24,848 | $10,489,009 | 13.8% |
| 43239 | 1000 | $2,061 | $1,162,707 | 14.0% |
| 99285 | 992 | $1,056 | $601,372 | 13.2% |
| 70450 | 929 | $654 | $351,600 | 12.8% |
| 99214 | 956 | $168 | $91,497 | 13.3% |

## Member utilization

1680 of 1982 synthetic members have 3+ claims and account for 95.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-0220 | 12 | $26,131 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 335 | not medically necessary | 82 |
| HDHP | 312 | missing prior authorization | 79 |
| HMO | 325 | not medically necessary | 81 |
| PPO | 299 | missing prior authorization | 73 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2431 | 13.8% | 12.5% to 15.2% | no |
| HMO | 2389 | 13.6% | 12.3% to 15.0% | no |
| PPO | 2341 | 12.8% | 11.5% to 14.2% | no |
| HDHP | 2339 | 13.3% | 12.0% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $234 | $1,346 | $1,172 | $1,643 | $1,535 | $1,631 |
| HDHP | $322 | $1,932 | $1,855 | $1,538 | $1,855 | $2,094 |
| HMO | $272 | $1,735 | $1,481 | $1,583 | $1,482 | $1,340 |
| PPO | $250 | $1,375 | $1,656 | $1,401 | $1,635 | $1,684 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1680). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 830 | 49.4% |
| 1 denial | 569 | 33.9% |
| 2+ denials | 281 | 16.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1664 | 199 | 12.0% | missing prior authorization |
| 18-29 | 1462 | 182 | 12.4% | out-of-network provider |
| 30-44 | 1568 | 208 | 13.3% | missing prior authorization |
| 45-59 | 1557 | 207 | 13.3% | out-of-network provider |
| 60-74 | 1644 | 227 | 13.8% | not medically necessary |
| 75+ | 1605 | 248 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +365.9% | +337.7% | +1.30 pp |
| 2026-10 | +1.4% | -5.5% | +1.09 pp |
| 2026-11 | -21.7% | -12.6% | -1.17 pp |

## Potential duplicate services

242 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
