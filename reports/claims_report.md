# Healthcare Data - claims pipeline report

Generated 2026-12-15 08:04 UTC. All data is synthetic - no real member, patient or plan information.

**12260 claims** in store. Billed $30,526,146, paid $17,072,128, denied 1659 overall.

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
| 2026-09 | 3572 | $8,598,396 | $6,601,013 | $4,996,125 | 13.3% |
| 2026-10 | 4006 | $9,938,567 | $7,582,941 | $5,387,843 | 14.4% |
| 2026-11 | 3360 | $8,560,237 | $6,547,941 | $4,784,227 | 13.5% |
| 2026-12 | 322 | $863,625 | $639,048 | $384,387 | 14.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.2% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.3% |
| 2026-09 | 3572 | 29.1% |
| 2026-10 (largest) | 4006 | 32.7% |
| 2026-11 | 3360 | 27.4% |
| 2026-12 | 322 | 2.6% |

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
| 2026-09 | generated | 1974 | 56.0% | 12.7% |
| 2026-09 | regenerated | 1553 | 44.0% | 11.5% |
| 2026-10 | generated | 2401 | 60.5% | 14.7% |
| 2026-10 | regenerated | 1571 | 39.6% | 12.0% |
| 2026-11 | generated | 2319 | 69.4% | 14.0% |
| 2026-11 | regenerated | 1022 | 30.6% | 10.6% |
| 2026-12 | generated | 322 | 100.0% | 14.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2147 | $2,511 | $3,112,577 | 12.5% |
| M54.5 | Low back pain | 2174 | $2,345 | $2,944,524 | 13.5% |
| J06.9 | Acute upper respiratory infection | 2110 | $2,424 | $2,828,560 | 14.0% |
| Z00.00 | General adult medical exam | 1628 | $3,034 | $2,822,972 | 13.7% |
| R51 | Headache | 2145 | $2,391 | $2,716,150 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2056 | $2,361 | $2,647,344 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2174 | 13.5% | 12.1% to 15.0% | no |
| I10 | 2147 | 12.5% | 11.2% to 14.0% | no |
| R51 | 2145 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2110 | 14.0% | 12.6% to 15.6% | no |
| E11.9 | 2056 | 13.4% | 12.0% to 15.0% | no |
| Z00.00 | 1628 | 13.7% | 12.1% to 15.4% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 252 | 12.7% | $11,669 |
| R51 | 93000 | 248 | 12.1% | $14,222 |
| M54.5 | 43239 | 239 | 14.6% | $271,368 |
| R51 | 43239 | 237 | 15.6% | $276,148 |
| J06.9 | 93000 | 236 | 11.9% | $13,695 |
| M54.5 | 85025 | 234 | 13.2% | $7,110 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9411 | 76.8% | $23,155,428 | $15,151,558 |
| adjusted | 1190 | 9.7% | $2,974,435 | $1,920,570 |
| denied | 1659 | 13.5% | $4,396,283 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 474 | missing prior authorization | 26.2% |
| 2026-10 | 576 | missing prior authorization | 26.6% |
| 2026-11 | 452 | timely filing exceeded | 24.1% |
| 2026-12 | 45 | not medically necessary | 26.7% |

## Denial reasons

- out-of-network provider (386)
- not medically necessary (382)
- missing prior authorization (377)
- timely filing exceeded (353)
- duplicate claim (161)

## Plan mix

- EPO: 3149
- HMO: 3114
- PPO: 3041
- HDHP: 2956

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3149 | 13.8% | 54.9% |
| HMO | 3114 | 13.6% | 55.1% |
| PPO | 3041 | 13.0% | 55.0% |
| HDHP | 2956 | 13.8% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2645 | 22.6% | 16.5% |
| HMO | 2692 | 22.9% | 15.5% |
| EPO | 2715 | 23.1% | 15.2% |
| HDHP | 2549 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,396,282.97 | 14.4% |
| Network discount | $5,939,713.90 | 19.5% |
| Member share | $3,118,021.60 | 10.2% |
| Plan paid | $17,072,127.67 | 55.9% |
| Total billed | $30,526,146.14 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3041 | $148.85 | $2,542.16 | $32,564.70 |
| HMO | 3114 | $148.38 | $2,645.13 | $32,508.86 |
| HDHP | 2956 | $151.37 | $2,721.22 | $32,331.80 |
| EPO | 3149 | $146.94 | $2,529.73 | $31,477.24 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12260 claims: chi2 = 0.987, df = 3, p = 0.8044. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12260 claims: chi2 = 12.464, df = 5, p = 0.0289. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 6.145, variance 6.335, variance-to-mean ratio 1.031. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.38 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.38 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.95 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.38 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3114 | 13.6% | 1,203,550.54 | 15.5% |
| EPO | 3149 | 13.8% | 1,152,444.29 | 15.8% |
| PPO | 3041 | 13.0% | 1,134,741.53 | 14.9% |
| HDHP | 2956 | 13.8% | 905,546.61 | 11.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 730 | 44.0% | 2,193,707.42 |
| network / coverage | 386 | 23.3% | 989,947.59 |
| clinical review | 382 | 23.0% | 954,025.23 |
| billing error | 161 | 9.7% | 258,602.73 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9411 | 9411 | 84.9% | 77.5% |
| adjusted | 1190 | 1190 | 84.6% | 78.1% |
| denied | 1659 | 1499 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 353 | $1,129,100 | 25.7% | $3,199 |
| missing prior authorization | 377 | $1,064,607 | 24.2% | $2,824 |
| out-of-network provider | 386 | $989,948 | 22.5% | $2,565 |
| not medically necessary | 382 | $954,025 | 21.7% | $2,497 |
| duplicate claim | 161 | $258,603 | 5.9% | $1,606 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 339 (360 later claims)
- Later claims denied as duplicate: 161
- Later claims still paid: 183 ($359,132 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 25 | 1.2% | $23,443 | 0.1% |
| 2 claims | 87 | 4.4% | $322,065 | 1.9% |
| 3 claims | 171 | 8.6% | $562,930 | 3.3% |
| 4+ claims | 1712 | 85.8% | $16,163,690 | 94.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3576 | 29.2% | $139,330 | 0.8% | 13.2% |
| $100-$999 | 5694 | 46.4% | $1,037,591 | 6.1% | 13.6% |
| $1,000-$9,999 | 1991 | 16.2% | $2,005,634 | 11.8% | 13.7% |
| $10,000+ | 999 | 8.2% | $13,889,572 | 81.4% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,260 | 12,260 | yes |
| claims: plan mix | 12,260 | 12,260 | yes |
| claims: plan performance | 12,260 | 12,260 | yes |
| claims: age bands | 12,260 | 12,260 | yes |
| claims: cost per member | 12,260 | 12,260 | yes |
| billed $: monthly view | 30,526,146.14 | 30,526,146.14 | yes |
| allowed $: monthly view | 23,348,724.37 | 23,348,724.37 | yes |
| paid $: monthly view | 17,072,127.67 | 17,072,127.67 | yes |
| paid $: age bands | 17,072,127.67 | 17,072,127.67 | yes |
| billed $: waterfall components | 30,526,146.14 | 30,526,146.14 | yes |
| paid $: waterfall | 17,072,127.67 | 17,072,127.67 | yes |
| denied claims: monthly view | 1,659 | 1,659 | yes |
| denied claims: reasons | 1,659 | 1,659 | yes |
| claims by status: adjusted | 1,190 | 1,190 | yes |
| claims by status: denied | 1,659 | 1,659 | yes |
| claims by status: paid | 9,411 | 9,411 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7123 |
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
| HDHP | 470 | 2956 | 6.29 | $9,805 |
| HMO | 508 | 3114 | 6.13 | $8,399 |
| PPO | 504 | 3041 | 6.03 | $8,299 |
| EPO | 513 | 3149 | 6.14 | $7,825 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0786 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 855 | $21,284,246 | $16,431,544 | 77.2% |
| 70450 | 1063 | $699,325 | $541,434 | 77.4% |
| 99213 | 1079 | $129,409 | $100,200 | 77.4% |
| 93000 | 1148 | $114,400 | $88,653 | 77.5% |
| 43239 | 1102 | $2,280,526 | $1,769,002 | 77.6% |
| 99214 | 1055 | $177,006 | $137,299 | 77.6% |

## Paid-amount concentration

Share of total paid (12260 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 123 | 17.3% |
| top 5% | 613 | 65.7% |
| top 10% | 1226 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 386 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 382 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 377 | 70450 (12%), 85025 (11%), 43239 (10%) |

## Data quality gates

15 of 15 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| status and payment consistency | 0 | pass |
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
| 27447 | 999 | $24,948 | $13,889,572 | 14.4% |
| 43239 | 1285 | $2,065 | $1,494,680 | 14.2% |
| 99285 | 1288 | $1,054 | $775,092 | 13.7% |
| 70450 | 1218 | $655 | $459,820 | 12.7% |
| 99214 | 1221 | $168 | $116,593 | 13.6% |

## Member utilization

1883 of 1995 synthetic members have 3+ claims and account for 98.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 15 | $33,894 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-0675 | 14 | $37,792 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 434 | not medically necessary | 107 |
| HDHP | 407 | missing prior authorization | 96 |
| HMO | 422 | out-of-network provider | 99 |
| PPO | 396 | not medically necessary | 95 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3149 | 13.8% | 12.6% to 15.0% | no |
| HMO | 3114 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3041 | 13.0% | 11.9% to 14.3% | no |
| HDHP | 2956 | 13.8% | 12.6% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,553 | $1,351 | $1,714 | $1,347 | $1,563 |
| HDHP | $325 | $1,968 | $1,856 | $1,703 | $1,659 | $1,979 |
| HMO | $270 | $1,755 | $1,733 | $1,545 | $1,631 | $1,501 |
| PPO | $245 | $1,442 | $1,611 | $1,270 | $1,761 | $1,829 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1321 | 13.1% | 11.4% to 15.0% | no |
| 99285 | 1288 | 13.7% | 12.0% to 15.7% | no |
| 43239 | 1285 | 14.2% | 12.4% to 16.3% | no |
| 99213 | 1248 | 13.5% | 11.8% to 15.6% | no |
| 80053 | 1242 | 13.2% | 11.4% to 15.2% | no |
| 85025 | 1233 | 13.5% | 11.8% to 15.6% | no |
| 99214 | 1221 | 13.6% | 11.8% to 15.6% | no |
| 70450 | 1218 | 12.7% | 11.0% to 14.7% | no |
| 97110 | 1205 | 13.4% | 11.6% to 15.4% | no |
| 27447 | 999 | 14.4% | 12.4% to 16.7% | no |

## Denial-reason mix by procedure

Among 1659 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.387, df = 36, p = 0.5935, Cramer's V = 0.0709. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1102 | 22.4% | 15.5% | $1,605 |
| 27447 | 855 | 22.8% | 15.5% | $19,218 |
| 93000 | 1148 | 22.5% | 15.3% | $77 |
| 99213 | 1079 | 22.6% | 15.3% | $93 |
| 99285 | 1111 | 22.4% | 15.2% | $823 |
| 97110 | 1044 | 22.4% | 15.1% | $93 |
| 99214 | 1055 | 22.4% | 15.1% | $130 |
| 70450 | 1063 | 22.6% | 15.1% | $509 |
| 85025 | 1066 | 22.3% | 15.0% | $41 |
| 80053 | 1078 | 22.0% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1883). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 796 | 42.3% |
| 1 denial | 674 | 35.8% |
| 2+ denials | 413 | 21.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2185 | 273 | 12.5% | out-of-network provider |
| 18-29 | 1917 | 238 | 12.4% | not medically necessary |
| 30-44 | 1990 | 257 | 12.9% | out-of-network provider |
| 45-59 | 2002 | 276 | 13.8% | out-of-network provider |
| 60-74 | 2104 | 294 | 14.0% | not medically necessary |
| 75+ | 2062 | 321 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +452.9% | +430.8% | +1.35 pp |
| 2026-10 | +12.2% | +7.8% | +1.11 pp |
| 2026-11 | -16.1% | -11.2% | -0.93 pp |

## Potential duplicate services

339 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0257 | 27447 | 2026-11-30 | 2 | $40,181 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
