# Healthcare Data - claims pipeline report

Generated 2026-12-02 09:10 UTC. All data is synthetic - no real member, patient or plan information.

**8420 claims** in store. Billed $20,671,687, paid $11,771,114, denied 1116 overall.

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
| 2026-09 | 2693 | $6,290,797 | $4,842,714 | $3,681,381 | 13.3% |
| 2026-10 | 2694 | $6,590,278 | $5,008,110 | $3,631,696 | 14.2% |
| 2026-11 | 2031 | $5,206,386 | $3,995,641 | $2,927,088 | 13.0% |
| 2026-12 | 2 | $18,904 | $15,131 | $11,403 | 0.0% |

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
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 7.7% |
| 2026-09 | 2693 | 32.0% |
| 2026-10 (largest) | 2694 | 32.0% |
| 2026-11 | 2031 | 24.1% |
| 2026-12 | 2 | 0.0% |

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
| 2026-09 | generated | 1095 | 40.7% | 12.4% |
| 2026-09 | regenerated | 1598 | 59.3% | 14.0% |
| 2026-10 | generated | 1089 | 40.4% | 14.7% |
| 2026-10 | regenerated | 1605 | 59.6% | 13.8% |
| 2026-11 | generated | 990 | 48.7% | 13.7% |
| 2026-11 | regenerated | 1041 | 51.3% | 12.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1489 | $2,617 | $2,248,315 | 12.2% |
| R51 | Headache | 1485 | $2,499 | $1,990,174 | 13.5% |
| J06.9 | Acute upper respiratory infection | 1471 | $2,345 | $1,944,759 | 13.9% |
| Z00.00 | General adult medical exam | 1092 | $2,994 | $1,935,816 | 13.7% |
| M54.5 | Low back pain | 1466 | $2,166 | $1,865,659 | 13.0% |
| E11.9 | Type 2 diabetes without complications | 1417 | $2,237 | $1,786,392 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 182 | 13.2% | $10,412 |
| R51 | 80053 | 178 | 12.4% | $8,242 |
| R51 | 93000 | 177 | 9.6% | $10,339 |
| M54.5 | 85025 | 168 | 13.7% | $5,221 |
| R51 | 43239 | 167 | 17.4% | $191,121 |
| J06.9 | 99285 | 166 | 12.0% | $97,697 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6484 | 77.0% | $15,707,236 | $10,335,955 |
| adjusted | 820 | 9.7% | $2,224,824 | $1,435,159 |
| denied | 1116 | 13.2% | $2,739,627 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 359 | missing prior authorization | 26.7% |
| 2026-10 | 382 | missing prior authorization | 28.0% |
| 2026-11 | 263 | out-of-network provider | 24.3% |

## Denial reasons

- missing prior authorization (268)
- not medically necessary (258)
- out-of-network provider (257)
- timely filing exceeded (254)
- duplicate claim (79)

## Plan mix

- EPO: 2152
- HMO: 2104
- HDHP: 2088
- PPO: 2076

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2152 | 13.7% | 54.8% |
| HMO | 2104 | 13.4% | 57.3% |
| HDHP | 2088 | 13.1% | 59.8% |
| PPO | 2076 | 12.8% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1810 | 22.7% | 16.0% |
| EPO | 1857 | 23.7% | 15.2% |
| HMO | 1823 | 22.5% | 15.1% |
| HDHP | 1814 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,739,627.40 | 13.2% |
| Network discount | $4,058,125.05 | 19.6% |
| Member share | $2,102,820.35 | 10.2% |
| Plan paid | $11,771,113.91 | 56.9% |
| Total billed | $20,671,686.71 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2088 | $148.75 | $2,786.34 | $32,715.60 |
| PPO | 2076 | $151.05 | $2,543.94 | $32,660.07 |
| HMO | 2104 | $148.76 | $2,592.99 | $31,774.46 |
| EPO | 2152 | $145.83 | $2,525.98 | $31,302.21 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8420 claims: chi2 = 0.787, df = 3, p = 0.8525. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8420 claims: chi2 = 9.332, df = 5, p = 0.0965. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1966 members with claims: mean 4.283, variance 4.105, variance-to-mean ratio 0.959. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| PPO | 2076 | 12.8% | 756,569.18 | 14.6% |
| EPO | 2152 | 13.7% | 753,657.17 | 15.3% |
| HMO | 2104 | 13.4% | 624,449.56 | 12.8% |
| HDHP | 2088 | 13.1% | 604,951.49 | 10.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 522 | 46.8% | 1,351,231.85 |
| clinical review | 258 | 23.1% | 620,108.20 |
| network / coverage | 257 | 23.0% | 596,348.59 |
| billing error | 79 | 7.1% | 171,938.76 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6484 | 6484 | 85.0% | 77.5% |
| adjusted | 820 | 820 | 84.6% | 78.0% |
| denied | 1116 | 1038 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 268 | $699,703 | 25.5% | $2,611 |
| timely filing exceeded | 254 | $651,529 | 23.8% | $2,565 |
| not medically necessary | 258 | $620,108 | 22.6% | $2,404 |
| out-of-network provider | 257 | $596,349 | 21.8% | $2,320 |
| duplicate claim | 79 | $171,939 | 6.3% | $2,176 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 204 (215 later claims)
- Later claims denied as duplicate: 79
- Later claims still paid: 124 ($222,939 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 136 | 6.9% | $184,400 | 1.6% |
| 2 claims | 268 | 13.6% | $621,600 | 5.3% |
| 3 claims | 344 | 17.5% | $1,304,453 | 11.1% |
| 4+ claims | 1218 | 62.0% | $9,660,662 | 82.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2469 | 29.3% | $96,330 | 0.8% | 12.9% |
| $100-$999 | 3916 | 46.5% | $715,662 | 6.1% | 13.4% |
| $1,000-$9,999 | 1356 | 16.1% | $1,362,297 | 11.6% | 13.6% |
| $10,000+ | 679 | 8.1% | $9,596,825 | 81.5% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,420 | 8,420 | yes |
| claims: plan mix | 8,420 | 8,420 | yes |
| claims: plan performance | 8,420 | 8,420 | yes |
| claims: age bands | 8,420 | 8,420 | yes |
| claims: cost per member | 8,420 | 8,420 | yes |
| paid $: monthly view | 11,771,113.91 | 11,771,113.91 | yes |
| paid $: age bands | 11,771,117.31 | 11,771,113.91 | yes |
| denied claims: reasons | 1,116 | 1,116 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3283 |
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
| HDHP | 467 | 2088 | 4.47 | $7,315 |
| PPO | 496 | 2076 | 4.19 | $5,772 |
| HMO | 500 | 2104 | 4.21 | $5,577 |
| EPO | 503 | 2152 | 4.28 | $5,375 |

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
| 43239 | 754 | $1,558,921 | $1,204,818 | 77.3% |
| 27447 | 589 | $14,613,266 | $11,304,391 | 77.4% |
| 99285 | 760 | $806,669 | $624,389 | 77.4% |
| 85025 | 735 | $38,983 | $30,188 | 77.4% |
| 93000 | 801 | $79,566 | $61,621 | 77.5% |
| 99213 | 739 | $88,804 | $68,794 | 77.5% |

## Paid-amount concentration

Share of total paid (8420 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 85 | 17.7% |
| top 5% | 421 | 65.8% |
| top 10% | 842 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 268 | 70450 (13%), 97110 (12%), 85025 (12%) |
| not medically necessary | 258 | 43239 (16%), 99285 (12%), 93000 (12%) |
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
| 27447 | 679 | $24,808 | $9,596,825 | 13.2% |
| 43239 | 880 | $2,057 | $1,017,474 | 14.3% |
| 99285 | 878 | $1,055 | $528,619 | 13.4% |
| 70450 | 835 | $651 | $315,375 | 12.6% |
| 99214 | 844 | $169 | $81,445 | 12.9% |

## Member utilization

1562 of 1966 synthetic members have 3+ claims and account for 93.2% of paid dollars.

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
| EPO | 295 | not medically necessary | 74 |
| HDHP | 274 | missing prior authorization | 71 |
| HMO | 281 | not medically necessary | 68 |
| PPO | 266 | missing prior authorization | 67 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2152 | 13.7% | 12.3% to 15.2% | no |
| HMO | 2104 | 13.4% | 12.0% to 14.9% | no |
| HDHP | 2088 | 13.1% | 11.7% to 14.6% | no |
| PPO | 2076 | 12.8% | 11.4% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $232 | $1,345 | $1,277 | $1,651 | $1,491 | $1,626 |
| HDHP | $346 | $1,982 | $1,811 | $1,533 | $1,864 | $2,334 |
| HMO | $265 | $1,849 | $1,537 | $1,673 | $1,458 | $1,417 |
| PPO | $258 | $1,315 | $1,749 | $1,503 | $1,657 | $1,686 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.2%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1562). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 811 | 51.9% |
| 1 denial | 527 | 33.7% |
| 2+ denials | 224 | 14.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1465 | 170 | 11.6% | missing prior authorization |
| 18-29 | 1298 | 167 | 12.9% | out-of-network provider |
| 30-44 | 1398 | 187 | 13.4% | not medically necessary |
| 45-59 | 1388 | 183 | 13.2% | out-of-network provider |
| 60-74 | 1448 | 190 | 13.1% | not medically necessary |
| 75+ | 1423 | 219 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +316.9% | +291.1% | +1.41 pp |
| 2026-10 | +0.0% | -1.4% | +0.85 pp |
| 2026-11 | -24.6% | -19.4% | -1.23 pp |

## Potential duplicate services

204 groups share a member, procedure and service date (review queue, not a quality failure).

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
