# Healthcare Data - claims pipeline report

Generated 2026-12-02 14:10 UTC. All data is synthetic - no real member, patient or plan information.

**8480 claims** in store. Billed $20,811,007, paid $11,854,389, denied 1122 overall.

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
| 2026-09 | 2712 | $6,326,029 | $4,866,051 | $3,699,618 | 13.3% |
| 2026-10 | 2711 | $6,604,199 | $5,018,663 | $3,639,357 | 14.2% |
| 2026-11 | 2054 | $5,295,860 | $4,064,974 | $2,983,817 | 13.0% |
| 2026-12 | 3 | $19,596 | $15,785 | $12,051 | 0.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 7.6% |
| 2026-09 (largest) | 2712 | 32.0% |
| 2026-10 | 2711 | 32.0% |
| 2026-11 | 2054 | 24.2% |
| 2026-12 | 3 | 0.0% |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. Historical rows are preserved as ingested.

| Month | Origin family | Claims | Share of month | Denial rate |
| --- | --- | ---: | ---: | ---: |
| 2025-12 | generated | 1 | 2.3% | 0.0% |
| 2025-12 | regenerated | 43 | 97.7% | 9.3% |
| 2026-01 | regenerated | 31 | 100.0% | 0.0% |
| 2026-02 | regenerated | 32 | 100.0% | 12.5% |
| 2026-03 | generated | 1 | 2.2% | 0.0% |
| 2026-03 | regenerated | 44 | 97.8% | 11.4% |
| 2026-04 | generated | 2 | 4.2% | 0.0% |
| 2026-04 | regenerated | 46 | 95.8% | 8.7% |
| 2026-05 | generated | 2 | 4.7% | 50.0% |
| 2026-05 | regenerated | 41 | 95.3% | 9.8% |
| 2026-06 | regenerated | 46 | 100.0% | 15.2% |
| 2026-07 | generated | 1 | 2.1% | 100.0% |
| 2026-07 | regenerated | 46 | 97.9% | 6.5% |
| 2026-08 | generated | 100 | 15.5% | 10.0% |
| 2026-08 | regenerated | 546 | 84.5% | 12.3% |
| 2026-09 | generated | 1114 | 41.1% | 12.3% |
| 2026-09 | regenerated | 1598 | 58.9% | 14.0% |
| 2026-10 | generated | 1106 | 40.8% | 14.7% |
| 2026-10 | regenerated | 1605 | 59.2% | 13.8% |
| 2026-11 | generated | 1013 | 49.3% | 13.7% |
| 2026-11 | regenerated | 1041 | 50.7% | 12.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1499 | $2,605 | $2,253,111 | 12.1% |
| R51 | Headache | 1497 | $2,483 | $1,993,625 | 13.6% |
| Z00.00 | General adult medical exam | 1099 | $2,995 | $1,954,279 | 13.7% |
| J06.9 | Acute upper respiratory infection | 1482 | $2,333 | $1,948,858 | 14.0% |
| M54.5 | Low back pain | 1472 | $2,194 | $1,896,684 | 12.9% |
| E11.9 | Type 2 diabetes without complications | 1431 | $2,243 | $1,807,833 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 183 | 13.1% | $10,471 |
| R51 | 80053 | 180 | 12.2% | $8,310 |
| R51 | 93000 | 177 | 9.6% | $10,339 |
| M54.5 | 85025 | 169 | 13.6% | $5,233 |
| J06.9 | 99285 | 168 | 11.9% | $99,285 |
| R51 | 43239 | 168 | 17.3% | $192,595 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6533 | 77.0% | $15,839,850 | $10,418,119 |
| adjusted | 824 | 9.7% | $2,226,643 | $1,436,270 |
| denied | 1123 | 13.2% | $2,744,514 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 360 | missing prior authorization | 26.9% |
| 2026-10 | 385 | missing prior authorization | 27.8% |
| 2026-11 | 266 | out-of-network provider | 24.1% |

## Denial reasons

- missing prior authorization (270)
- not medically necessary (262)
- out-of-network provider (257)
- timely filing exceeded (254)
- duplicate claim (80)

## Plan mix

- EPO: 2169
- HMO: 2118
- HDHP: 2100
- PPO: 2093

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2169 | 13.7% | 54.8% |
| HMO | 2118 | 13.4% | 57.3% |
| HDHP | 2100 | 13.1% | 59.9% |
| PPO | 2093 | 12.8% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1826 | 22.8% | 16.0% |
| EPO | 1872 | 23.7% | 15.3% |
| HMO | 1834 | 22.5% | 15.1% |
| HDHP | 1825 | 21.8% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,744,514.21 | 13.2% |
| Network discount | $4,091,642.72 | 19.7% |
| Member share | $2,120,460.84 | 10.2% |
| Plan paid | $11,854,388.89 | 57.0% |
| Total billed | $20,811,006.66 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2100 | $148.72 | $2,802.89 | $32,702.01 |
| PPO | 2093 | $151.21 | $2,545.01 | $32,656.84 |
| HMO | 2118 | $149.05 | $2,582.04 | $31,766.98 |
| EPO | 2169 | $145.95 | $2,528.45 | $31,278.56 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8480 claims: chi2 = 0.903, df = 3, p = 0.8246. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8480 claims: chi2 = 9.573, df = 5, p = 0.0883. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1967 members with claims: mean 4.311, variance 4.147, variance-to-mean ratio 0.962. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.25 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.25 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.25 | 1.53x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 78.25 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.25 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2093 | 12.8% | 758,556.86 | 14.6% |
| EPO | 2169 | 13.7% | 754,750.45 | 15.2% |
| HMO | 2118 | 13.4% | 626,178.38 | 12.8% |
| HDHP | 2100 | 13.1% | 605,028.52 | 10.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 524 | 46.7% | 1,352,261.55 |
| clinical review | 262 | 23.3% | 623,165.19 |
| network / coverage | 257 | 22.9% | 596,348.59 |
| billing error | 80 | 7.1% | 172,738.88 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6533 | 6533 | 84.9% | 77.5% |
| adjusted | 824 | 824 | 84.6% | 78.0% |
| denied | 1123 | 1044 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 270 | $700,732 | 25.5% | $2,595 |
| timely filing exceeded | 254 | $651,529 | 23.7% | $2,565 |
| not medically necessary | 262 | $623,165 | 22.7% | $2,378 |
| out-of-network provider | 257 | $596,349 | 21.7% | $2,320 |
| duplicate claim | 80 | $172,739 | 6.3% | $2,159 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 205 (216 later claims)
- Later claims denied as duplicate: 80
- Later claims still paid: 124 ($222,939 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 133 | 6.8% | $183,657 | 1.6% |
| 2 claims | 265 | 13.5% | $601,379 | 5.1% |
| 3 claims | 340 | 17.3% | $1,296,034 | 10.9% |
| 4+ claims | 1229 | 62.5% | $9,773,318 | 82.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2483 | 29.3% | $96,928 | 0.8% | 12.8% |
| $100-$999 | 3945 | 46.5% | $721,572 | 6.1% | 13.4% |
| $1,000-$9,999 | 1369 | 16.1% | $1,377,098 | 11.6% | 13.6% |
| $10,000+ | 683 | 8.1% | $9,658,791 | 81.5% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,480 | 8,480 | yes |
| claims: plan mix | 8,480 | 8,480 | yes |
| claims: plan performance | 8,480 | 8,480 | yes |
| claims: age bands | 8,480 | 8,480 | yes |
| claims: cost per member | 8,480 | 8,480 | yes |
| paid $: monthly view | 11,854,388.89 | 11,854,388.89 | yes |
| paid $: age bands | 11,854,384.51 | 11,854,388.89 | yes |
| denied claims: reasons | 1,123 | 1,123 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3343 |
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
| HDHP | 467 | 2100 | 4.50 | $7,391 |
| PPO | 496 | 2093 | 4.22 | $5,817 |
| HMO | 500 | 2118 | 4.24 | $5,590 |
| EPO | 504 | 2169 | 4.30 | $5,403 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0093 | 5 | 4 | 80.0% |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0961 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 762 | $1,576,683 | $1,217,721 | 77.2% |
| 27447 | 593 | $14,714,566 | $11,380,292 | 77.3% |
| 93000 | 805 | $79,989 | $61,945 | 77.4% |
| 99285 | 768 | $815,097 | $631,194 | 77.4% |
| 85025 | 739 | $39,148 | $30,330 | 77.5% |
| 97110 | 699 | $83,921 | $65,025 | 77.5% |

## Paid-amount concentration

Share of total paid (8480 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 85 | 17.5% |
| top 5% | 424 | 65.7% |
| top 10% | 848 | 85.4% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 270 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 262 | 43239 (16%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 257 | 99285 (13%), 80053 (12%), 93000 (12%) |

## Data quality gates

12 of 12 checks passed on this run.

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
| data origin tags | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 683 | $24,811 | $9,658,791 | 13.2% |
| 43239 | 889 | $2,058 | $1,028,508 | 14.3% |
| 99285 | 888 | $1,054 | $534,488 | 13.5% |
| 70450 | 841 | $652 | $317,764 | 12.6% |
| 99214 | 852 | $169 | $82,214 | 12.9% |

## Member utilization

1569 of 1967 synthetic members have 3+ claims and account for 93.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0187 | 12 | $38,857 |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-1067 | 11 | $13,850 |
| MBR-0297 | 11 | $4,897 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 297 | not medically necessary | 75 |
| HDHP | 275 | missing prior authorization | 72 |
| HMO | 284 | not medically necessary | 70 |
| PPO | 267 | missing prior authorization | 67 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2169 | 13.7% | 12.3% to 15.2% | no |
| HMO | 2118 | 13.4% | 12.0% to 14.9% | no |
| HDHP | 2100 | 13.1% | 11.7% to 14.6% | no |
| PPO | 2093 | 12.8% | 11.4% to 14.2% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $234 | $1,338 | $1,277 | $1,627 | $1,522 | $1,614 |
| HDHP | $346 | $2,017 | $1,801 | $1,527 | $1,891 | $2,318 |
| HMO | $265 | $1,832 | $1,533 | $1,672 | $1,454 | $1,407 |
| PPO | $257 | $1,308 | $1,782 | $1,493 | $1,640 | $1,686 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.2%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1569). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 813 | 51.8% |
| 1 denial | 530 | 33.8% |
| 2+ denials | 226 | 14.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1474 | 171 | 11.6% | missing prior authorization |
| 18-29 | 1308 | 168 | 12.8% | not medically necessary |
| 30-44 | 1405 | 188 | 13.4% | missing prior authorization |
| 45-59 | 1400 | 184 | 13.1% | out-of-network provider |
| 60-74 | 1459 | 191 | 13.1% | not medically necessary |
| 75+ | 1434 | 221 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +319.8% | +293.1% | +1.35 pp |
| 2026-10 | -0.0% | -1.6% | +0.93 pp |
| 2026-11 | -24.2% | -18.0% | -1.25 pp |

## Potential duplicate services

205 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |
| MBR-1150 | 27447 | 2026-08-30 | 2 | $33,395 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
