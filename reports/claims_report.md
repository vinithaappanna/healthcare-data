# Healthcare Data - claims pipeline report

Generated 2026-11-30 22:05 UTC. All data is synthetic - no real member, patient or plan information.

**8000 claims** in store. Billed $19,486,544, paid $11,068,244, denied 1067 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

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
| 2026-09 | 2566 | $6,075,124 | $4,675,473 | $3,558,624 | 13.2% |
| 2026-10 | 2552 | $5,944,501 | $4,485,981 | $3,255,371 | 14.3% |
| 2026-11 | 1882 | $4,901,597 | $3,764,250 | $2,734,702 | 13.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.1% |
| 2026-09 (largest) | 2566 | 32.1% |
| 2026-10 | 2552 | 31.9% |
| 2026-11 | 1882 | 23.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1408 | $2,532 | $2,036,319 | 12.6% |
| R51 | Headache | 1423 | $2,448 | $1,862,258 | 13.2% |
| Z00.00 | General adult medical exam | 1028 | $3,018 | $1,851,764 | 13.6% |
| J06.9 | Acute upper respiratory infection | 1397 | $2,308 | $1,799,186 | 14.0% |
| M54.5 | Low back pain | 1382 | $2,169 | $1,766,936 | 13.2% |
| E11.9 | Type 2 diabetes without complications | 1362 | $2,286 | $1,751,780 | 13.5% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 172 | 11.6% | $7,978 |
| R51 | 93000 | 169 | 8.9% | $10,005 |
| J06.9 | 93000 | 168 | 13.1% | $9,723 |
| R51 | 43239 | 162 | 16.7% | $186,020 |
| M54.5 | 80053 | 160 | 11.9% | $7,119 |
| M54.5 | 85025 | 157 | 14.0% | $4,848 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6150 | 76.9% | $14,788,133 | $9,712,859 |
| adjusted | 782 | 9.8% | $2,115,005 | $1,355,385 |
| denied | 1068 | 13.4% | $2,583,406 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 339 | missing prior authorization | 26.6% |
| 2026-10 | 366 | missing prior authorization | 28.7% |
| 2026-11 | 251 | timely filing exceeded | 25.1% |

## Denial reasons

- missing prior authorization (257)
- timely filing exceeded (246)
- not medically necessary (246)
- out-of-network provider (245)
- duplicate claim (74)

## Plan mix

- EPO: 2041
- HMO: 1999
- HDHP: 1989
- PPO: 1971

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2041 | 13.9% | 54.8% |
| HMO | 1999 | 13.4% | 56.8% |
| HDHP | 1989 | 13.2% | 60.1% |
| PPO | 1971 | 12.9% | 54.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1716 | 23.0% | 15.8% |
| EPO | 1758 | 23.9% | 15.3% |
| HMO | 1731 | 23.1% | 15.1% |
| HDHP | 1727 | 21.6% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,583,406.38 | 13.3% |
| Network discount | $3,858,773.76 | 19.8% |
| Member share | $1,976,120.76 | 10.1% |
| Plan paid | $11,068,243.51 | 56.8% |
| Total billed | $19,486,544.41 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1971 | $150.97 | $2,538.75 | $32,724.26 |
| HDHP | 1989 | $149.48 | $2,815.98 | $32,659.21 |
| HMO | 1999 | $148.07 | $2,556.84 | $31,780.38 |
| EPO | 2041 | $145.21 | $2,528.83 | $31,209.34 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8000 claims: chi2 = 0.819, df = 3, p = 0.8449. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8000 claims: chi2 = 9.429, df = 5, p = 0.0931. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1957 members with claims: mean 4.088, variance 3.933, variance-to-mean ratio 0.962. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.65 | 1.54x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 77.65 | 1.54x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.65 | 1.54x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 77.65 | 1.54x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 77.65 | 1.54x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1971 | 12.9% | 749,855.29 | 15.3% |
| EPO | 2041 | 13.9% | 693,462.23 | 14.9% |
| HMO | 1999 | 13.4% | 581,884.50 | 13.0% |
| HDHP | 1989 | 13.2% | 558,204.36 | 10.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 503 | 47.1% | 1,343,242.04 |
| clinical review | 246 | 23.0% | 562,926.43 |
| network / coverage | 245 | 22.9% | 525,775.04 |
| billing error | 74 | 6.9% | 151,462.87 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6150 | 6150 | 84.9% | 77.5% |
| adjusted | 782 | 782 | 84.7% | 77.9% |
| denied | 1068 | 995 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 257 | $696,158 | 27.0% | $2,709 |
| timely filing exceeded | 246 | $647,084 | 25.1% | $2,630 |
| not medically necessary | 246 | $562,926 | 21.8% | $2,288 |
| out-of-network provider | 245 | $525,775 | 20.3% | $2,146 |
| duplicate claim | 74 | $151,463 | 5.9% | $2,047 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 193 (203 later claims)
- Later claims denied as duplicate: 74
- Later claims still paid: 117 ($219,496 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 162 | 8.3% | $222,975 | 2.0% |
| 2 claims | 294 | 15.0% | $603,701 | 5.5% |
| 3 claims | 373 | 19.1% | $1,512,103 | 13.7% |
| 4+ claims | 1128 | 57.6% | $8,729,464 | 78.9% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2353 | 29.4% | $91,633 | 0.8% | 13.1% |
| $100-$999 | 3717 | 46.5% | $674,162 | 6.1% | 13.4% |
| $1,000-$9,999 | 1291 | 16.1% | $1,292,811 | 11.7% | 13.8% |
| $10,000+ | 639 | 8.0% | $9,009,637 | 81.4% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,000 | 8,000 | yes |
| claims: plan mix | 8,000 | 8,000 | yes |
| claims: plan performance | 8,000 | 8,000 | yes |
| claims: age bands | 8,000 | 8,000 | yes |
| claims: cost per member | 8,000 | 8,000 | yes |
| paid $: monthly view | 11,068,243.51 | 11,068,243.51 | yes |
| paid $: age bands | 11,068,253.58 | 11,068,243.51 | yes |
| denied claims: reasons | 1,068 | 1,068 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2863 |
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
| HDHP | 466 | 1989 | 4.27 | $7,036 |
| PPO | 493 | 1971 | 4.00 | $5,471 |
| EPO | 500 | 2041 | 4.08 | $5,106 |
| HMO | 498 | 1999 | 4.01 | $5,100 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0961 | 9 | 4 | 44.4% |
| MBR-1067 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 715 | $1,480,041 | $1,141,340 | 77.1% |
| 27447 | 555 | $13,757,335 | $10,611,689 | 77.1% |
| 85025 | 696 | $36,980 | $28,597 | 77.3% |
| 99285 | 718 | $763,145 | $590,381 | 77.4% |
| 99213 | 708 | $84,957 | $65,805 | 77.5% |
| 97110 | 658 | $79,168 | $61,370 | 77.5% |

## Paid-amount concentration

Share of total paid (8000 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 80 | 17.6% |
| top 5% | 400 | 66.1% |
| top 10% | 800 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 257 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 246 | 43239 (15%), 99285 (13%), 93000 (12%) |
| timely filing exceeded | 246 | 93000 (13%), 85025 (11%), 99213 (11%) |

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
| 27447 | 639 | $24,810 | $9,009,637 | 13.2% |
| 43239 | 835 | $2,060 | $963,875 | 14.4% |
| 99285 | 834 | $1,055 | $500,114 | 13.9% |
| 70450 | 788 | $649 | $297,001 | 12.4% |
| 99214 | 800 | $168 | $76,989 | 13.0% |

## Member utilization

1501 of 1957 synthetic members have 3+ claims and account for 92.5% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0187 | 12 | $38,857 |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0844 | 11 | $3,866 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 283 | not medically necessary | 72 |
| HDHP | 262 | missing prior authorization | 68 |
| HMO | 268 | timely filing exceeded | 65 |
| PPO | 255 | missing prior authorization | 65 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2041 | 13.9% | 12.4% to 15.4% | no |
| HMO | 1999 | 13.4% | 12.0% to 15.0% | no |
| HDHP | 1989 | 13.2% | 11.8% to 14.7% | no |
| PPO | 1971 | 12.9% | 11.5% to 14.5% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $222 | $1,293 | $1,329 | $1,615 | $1,474 | $1,619 |
| HDHP | $342 | $2,073 | $1,652 | $1,512 | $1,932 | $2,441 |
| HMO | $262 | $1,780 | $1,616 | $1,484 | $1,387 | $1,315 |
| PPO | $261 | $1,326 | $1,682 | $1,468 | $1,651 | $1,706 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1501). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 791 | 52.7% |
| 1 denial | 501 | 33.4% |
| 2+ denials | 209 | 13.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1374 | 159 | 11.6% | missing prior authorization |
| 18-29 | 1230 | 158 | 12.8% | timely filing exceeded |
| 30-44 | 1318 | 182 | 13.8% | not medically necessary |
| 45-59 | 1328 | 173 | 13.0% | out-of-network provider |
| 60-74 | 1395 | 187 | 13.4% | not medically necessary |
| 75+ | 1355 | 209 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +297.2% | +278.1% | +1.29 pp |
| 2026-10 | -0.5% | -8.5% | +1.13 pp |

## Potential duplicate services

193 groups share a member, procedure and service date (review queue, not a quality failure).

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
