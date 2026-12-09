# Healthcare Data - claims pipeline report

Generated 2026-12-09 01:31 UTC. All data is synthetic - no real member, patient or plan information.

**10460 claims** in store. Billed $25,387,698, paid $14,318,515, denied 1405 overall.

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
| 2026-09 | 3221 | $7,702,959 | $5,904,713 | $4,444,171 | 13.4% |
| 2026-10 | 3387 | $7,842,260 | $5,975,300 | $4,260,620 | 14.2% |
| 2026-11 | 2728 | $7,063,879 | $5,422,605 | $3,983,227 | 13.3% |
| 2026-12 | 124 | $213,277 | $163,055 | $110,951 | 16.1% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 6.2% |
| 2026-09 | 3221 | 30.8% |
| 2026-10 (largest) | 3387 | 32.4% |
| 2026-11 | 2728 | 26.1% |
| 2026-12 | 124 | 1.2% |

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
| 2026-09 | generated | 1623 | 51.1% | 12.8% |
| 2026-09 | regenerated | 1553 | 48.9% | 11.5% |
| 2026-10 | generated | 1782 | 53.1% | 14.5% |
| 2026-10 | regenerated | 1571 | 46.9% | 12.0% |
| 2026-11 | generated | 1687 | 62.3% | 14.0% |
| 2026-11 | regenerated | 1022 | 37.7% | 10.6% |
| 2026-12 | generated | 124 | 100.0% | 16.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1846 | $2,478 | $2,611,555 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1829 | $2,384 | $2,444,292 | 14.4% |
| Z00.00 | General adult medical exam | 1367 | $3,032 | $2,388,953 | 13.8% |
| R51 | Headache | 1837 | $2,405 | $2,384,630 | 13.9% |
| M54.5 | Low back pain | 1831 | $2,138 | $2,267,975 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1750 | $2,273 | $2,221,110 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 221 | 12.2% | $10,245 |
| R51 | 93000 | 218 | 11.9% | $12,500 |
| R51 | 43239 | 208 | 16.4% | $242,321 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| M54.5 | 85025 | 205 | 13.7% | $6,210 |
| J06.9 | 99285 | 203 | 12.8% | $122,495 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8028 | 76.8% | $19,279,116 | $12,646,268 |
| adjusted | 1027 | 9.8% | $2,605,147 | $1,672,247 |
| denied | 1405 | 13.4% | $3,503,435 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 430 | missing prior authorization | 26.7% |
| 2026-10 | 480 | missing prior authorization | 26.7% |
| 2026-11 | 363 | out-of-network provider | 24.8% |
| 2026-12 | 20 | duplicate claim | 25.0% |

## Denial reasons

- out-of-network provider (330)
- missing prior authorization (323)
- not medically necessary (317)
- timely filing exceeded (309)
- duplicate claim (126)

## Plan mix

- EPO: 2675
- HMO: 2659
- PPO: 2580
- HDHP: 2546

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2675 | 14.1% | 54.5% |
| HMO | 2659 | 13.6% | 56.2% |
| PPO | 2580 | 12.6% | 55.2% |
| HDHP | 2546 | 13.4% | 59.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2254 | 22.6% | 16.2% |
| HMO | 2298 | 22.6% | 15.6% |
| EPO | 2299 | 23.4% | 15.3% |
| HDHP | 2204 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,503,434.71 | 13.8% |
| Network discount | $4,968,281.47 | 19.6% |
| Member share | $2,597,467.03 | 10.2% |
| Plan paid | $14,318,514.63 | 56.4% |
| Total billed | $25,387,697.84 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2546 | $150.28 | $2,674.33 | $32,520.45 |
| PPO | 2580 | $149.12 | $2,520.45 | $32,417.74 |
| HMO | 2659 | $149.06 | $2,620.94 | $32,100.20 |
| EPO | 2675 | $145.56 | $2,524.21 | $31,232.91 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10460 claims: chi2 = 2.351, df = 3, p = 0.5029. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10460 claims: chi2 = 11.863, df = 5, p = 0.0367. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1989 members with claims: mean 5.259, variance 5.417, variance-to-mean ratio 1.03. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.33 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.33 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.33 | 1.53x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 78.33 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2675 | 14.1% | 964,338.45 | 15.9% |
| PPO | 2580 | 12.6% | 926,728.45 | 15.0% |
| HMO | 2659 | 13.6% | 893,135.04 | 14.0% |
| HDHP | 2546 | 13.4% | 719,232.77 | 10.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 632 | 45.0% | 1,811,390.51 |
| network / coverage | 330 | 23.5% | 805,506.03 |
| clinical review | 317 | 22.6% | 674,786.99 |
| billing error | 126 | 9.0% | 211,751.18 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8028 | 8028 | 84.9% | 77.5% |
| adjusted | 1027 | 1027 | 84.7% | 78.0% |
| denied | 1405 | 1280 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 309 | $932,723 | 26.6% | $3,019 |
| missing prior authorization | 323 | $878,668 | 25.1% | $2,720 |
| out-of-network provider | 330 | $805,506 | 23.0% | $2,441 |
| not medically necessary | 317 | $674,787 | 19.3% | $2,129 |
| duplicate claim | 126 | $211,751 | 6.0% | $1,681 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 278 (297 later claims)
- Later claims denied as duplicate: 126
- Later claims still paid: 157 ($291,404 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 61 | 3.1% | $88,656 | 0.6% |
| 2 claims | 166 | 8.3% | $444,190 | 3.1% |
| 3 claims | 254 | 12.8% | $980,617 | 6.9% |
| 4+ claims | 1508 | 75.8% | $12,805,052 | 89.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3074 | 29.4% | $119,557 | 0.8% | 13.4% |
| $100-$999 | 4856 | 46.4% | $889,805 | 6.2% | 13.5% |
| $1,000-$9,999 | 1701 | 16.3% | $1,725,217 | 12.0% | 13.3% |
| $10,000+ | 829 | 7.9% | $11,583,936 | 80.9% | 13.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,460 | 10,460 | yes |
| claims: plan mix | 10,460 | 10,460 | yes |
| claims: plan performance | 10,460 | 10,460 | yes |
| claims: age bands | 10,460 | 10,460 | yes |
| claims: cost per member | 10,460 | 10,460 | yes |
| paid $: monthly view | 14,318,514.63 | 14,318,514.63 | yes |
| paid $: age bands | 14,318,514.01 | 14,318,514.63 | yes |
| denied claims: reasons | 1,405 | 1,405 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5323 |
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
| HDHP | 469 | 2546 | 5.43 | $8,501 |
| HMO | 506 | 2659 | 5.25 | $7,108 |
| PPO | 502 | 2580 | 5.14 | $6,809 |
| EPO | 512 | 2675 | 5.22 | $6,478 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0827 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 714 | $17,717,677 | $13,685,447 | 77.2% |
| 43239 | 953 | $1,974,893 | $1,528,572 | 77.4% |
| 99214 | 897 | $150,866 | $116,776 | 77.4% |
| 99213 | 923 | $110,810 | $85,880 | 77.5% |
| 70450 | 901 | $593,293 | $459,841 | 77.5% |
| 93000 | 981 | $97,748 | $75,843 | 77.6% |

## Paid-amount concentration

Share of total paid (10460 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 105 | 17.7% |
| top 5% | 523 | 66.4% |
| top 10% | 1046 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 330 | 93000 (13%), 99285 (13%), 80053 (12%) |
| missing prior authorization | 323 | 85025 (12%), 70450 (12%), 43239 (11%) |
| not medically necessary | 317 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 829 | $24,837 | $11,583,936 | 13.9% |
| 43239 | 1110 | $2,063 | $1,289,722 | 14.1% |
| 99285 | 1094 | $1,055 | $667,539 | 13.1% |
| 70450 | 1029 | $654 | $389,787 | 12.4% |
| 99214 | 1039 | $168 | $99,269 | 13.7% |

## Member utilization

1762 of 1989 synthetic members have 3+ claims and account for 96.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 14 | $4,998 |
| MBR-1200 | 13 | $20,128 |
| MBR-0407 | 13 | $3,540 |
| MBR-1276 | 13 | $2,601 |
| MBR-1693 | 12 | $42,186 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 376 | out-of-network provider | 92 |
| HDHP | 342 | missing prior authorization | 85 |
| HMO | 361 | timely filing exceeded | 87 |
| PPO | 326 | missing prior authorization | 78 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2675 | 14.1% | 12.8% to 15.4% | no |
| HMO | 2659 | 13.6% | 12.3% to 14.9% | no |
| PPO | 2580 | 12.6% | 11.4% to 14.0% | no |
| HDHP | 2546 | 13.4% | 12.2% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $236 | $1,394 | $1,208 | $1,641 | $1,460 | $1,601 |
| HDHP | $314 | $1,868 | $1,894 | $1,624 | $1,747 | $2,005 |
| HMO | $268 | $1,865 | $1,716 | $1,570 | $1,489 | $1,452 |
| PPO | $255 | $1,300 | $1,647 | $1,315 | $1,705 | $1,632 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1762). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 828 | 47.0% |
| 1 denial | 610 | 34.6% |
| 2+ denials | 324 | 18.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1833 | 225 | 12.3% | missing prior authorization |
| 18-29 | 1631 | 202 | 12.4% | out-of-network provider |
| 30-44 | 1715 | 223 | 13.0% | out-of-network provider |
| 45-59 | 1721 | 230 | 13.4% | out-of-network provider |
| 60-74 | 1787 | 247 | 13.8% | not medically necessary |
| 75+ | 1773 | 278 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +398.6% | +372.2% | +1.43 pp |
| 2026-10 | +5.1% | -4.1% | +0.82 pp |
| 2026-11 | -19.5% | -6.5% | -0.86 pp |

## Potential duplicate services

278 groups share a member, procedure and service date (review queue, not a quality failure).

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
