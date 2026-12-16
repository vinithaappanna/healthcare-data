# Healthcare Data - claims pipeline report

Generated 2026-12-16 19:08 UTC. All data is synthetic - no real member, patient or plan information.

**12680 claims** in store. Billed $31,748,933, paid $17,726,175, denied 1715 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-16). Do not compare that total with a full month.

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
| 2026-09 | 3649 | $8,788,954 | $6,740,778 | $5,088,793 | 13.2% |
| 2026-10 | 4164 | $10,314,688 | $7,868,484 | $5,570,125 | 14.5% |
| 2026-11 | 3485 | $9,049,741 | $6,920,296 | $5,067,753 | 13.4% |
| 2026-12 | 382 | $1,030,228 | $749,495 | $479,959 | 13.9% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.2% |
| 2026-02 | 32 | 0.2% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.3% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.1% |
| 2026-09 | 3649 | 28.8% |
| 2026-10 (largest) | 4164 | 32.8% |
| 2026-11 | 3485 | 27.5% |
| 2026-12 | 382 | 3.0% |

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
| 2026-09 | generated | 2051 | 56.9% | 12.5% |
| 2026-09 | regenerated | 1553 | 43.1% | 11.5% |
| 2026-10 | generated | 2559 | 62.0% | 14.9% |
| 2026-10 | regenerated | 1571 | 38.0% | 12.0% |
| 2026-11 | generated | 2444 | 70.5% | 13.9% |
| 2026-11 | regenerated | 1022 | 29.5% | 10.6% |
| 2026-12 | generated | 382 | 100.0% | 13.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2228 | $2,563 | $3,296,880 | 12.6% |
| M54.5 | Low back pain | 2242 | $2,325 | $3,000,948 | 13.4% |
| Z00.00 | General adult medical exam | 1691 | $3,073 | $2,963,077 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2183 | $2,413 | $2,901,888 | 13.9% |
| R51 | Headache | 2211 | $2,399 | $2,807,524 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2125 | $2,380 | $2,755,858 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2242 | 13.4% | 12.0% to 14.8% | no |
| I10 | 2228 | 12.6% | 11.2% to 14.0% | no |
| R51 | 2211 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2183 | 13.9% | 12.5% to 15.4% | no |
| E11.9 | 2125 | 13.5% | 12.1% to 15.0% | no |
| Z00.00 | 1691 | 13.8% | 12.2% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 255 | 12.6% | $11,831 |
| R51 | 93000 | 252 | 12.3% | $14,470 |
| R51 | 43239 | 247 | 16.2% | $286,121 |
| M54.5 | 43239 | 245 | 14.7% | $276,099 |
| J06.9 | 93000 | 243 | 11.9% | $14,062 |
| J06.9 | 70450 | 242 | 14.9% | $86,769 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9736 | 76.8% | $24,123,247 | $15,773,784 |
| adjusted | 1229 | 9.7% | $3,020,338 | $1,952,391 |
| denied | 1715 | 13.5% | $4,605,348 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 480 | missing prior authorization | 26.2% |
| 2026-10 | 603 | missing prior authorization | 26.2% |
| 2026-11 | 467 | out-of-network provider | 23.8% |
| 2026-12 | 53 | not medically necessary | 28.3% |

## Denial reasons

- out-of-network provider (401)
- not medically necessary (399)
- missing prior authorization (387)
- timely filing exceeded (359)
- duplicate claim (169)

## Plan mix

- EPO: 3256
- HMO: 3224
- PPO: 3146
- HDHP: 3054

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3256 | 13.7% | 54.2% |
| HMO | 3224 | 13.6% | 55.3% |
| PPO | 3146 | 13.1% | 54.9% |
| HDHP | 3054 | 13.7% | 58.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2734 | 22.7% | 16.4% |
| HMO | 2787 | 22.9% | 15.4% |
| EPO | 2809 | 23.1% | 15.3% |
| HDHP | 2635 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,605,347.77 | 14.5% |
| Network discount | $6,178,741.82 | 19.5% |
| Member share | $3,238,667.98 | 10.2% |
| Plan paid | $17,726,175.05 | 55.8% |
| Total billed | $31,748,932.62 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3224 | $148.52 | $2,675.22 | $32,498.92 |
| PPO | 3146 | $148.61 | $2,543.94 | $32,456.28 |
| HDHP | 3054 | $151.68 | $2,705.24 | $32,206.64 |
| EPO | 3256 | $147.08 | $2,568.68 | $31,858.45 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12680 claims: chi2 = 0.712, df = 3, p = 0.8704. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12680 claims: chi2 = 10.805, df = 5, p = 0.0554. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1996 members with claims: mean 6.353, variance 6.584, variance-to-mean ratio 1.036. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.36 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.36 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.36 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 79.03 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3256 | 13.7% | 1,290,492.19 | 16.7% |
| HMO | 3224 | 13.6% | 1,229,877.57 | 15.1% |
| PPO | 3146 | 13.1% | 1,175,798.40 | 15.0% |
| HDHP | 3054 | 13.7% | 909,179.61 | 11.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 746 | 43.5% | 2,249,617.63 |
| network / coverage | 401 | 23.4% | 1,083,365.97 |
| clinical review | 399 | 23.3% | 985,504.34 |
| billing error | 169 | 9.8% | 286,859.83 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9736 | 9736 | 84.9% | 77.5% |
| adjusted | 1229 | 1229 | 84.7% | 78.1% |
| denied | 1715 | 1547 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 359 | $1,159,532 | 25.2% | $3,230 |
| missing prior authorization | 387 | $1,090,085 | 23.7% | $2,817 |
| out-of-network provider | 401 | $1,083,366 | 23.5% | $2,702 |
| not medically necessary | 399 | $985,504 | 21.4% | $2,470 |
| duplicate claim | 169 | $286,860 | 6.2% | $1,697 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 350 (371 later claims)
- Later claims denied as duplicate: 169
- Later claims still paid: 186 ($376,823 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 19 | 0.9% | $20,869 | 0.1% |
| 2 claims | 73 | 3.7% | $299,679 | 1.7% |
| 3 claims | 159 | 8.0% | $517,864 | 2.9% |
| 4+ claims | 1745 | 87.4% | $16,887,763 | 95.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3694 | 29.1% | $143,898 | 0.8% | 13.2% |
| $100-$999 | 5886 | 46.4% | $1,071,331 | 6.0% | 13.5% |
| $1,000-$9,999 | 2059 | 16.2% | $2,079,784 | 11.7% | 13.6% |
| $10,000+ | 1041 | 8.2% | $14,431,162 | 81.4% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,680 | 12,680 | yes |
| claims: plan mix | 12,680 | 12,680 | yes |
| claims: plan performance | 12,680 | 12,680 | yes |
| claims: age bands | 12,680 | 12,680 | yes |
| claims: cost per member | 12,680 | 12,680 | yes |
| billed $: monthly view | 31,748,932.62 | 31,748,932.62 | yes |
| allowed $: monthly view | 24,256,833.54 | 24,256,833.54 | yes |
| paid $: monthly view | 17,726,175.05 | 17,726,175.05 | yes |
| paid $: age bands | 17,726,175.05 | 17,726,175.05 | yes |
| billed $: waterfall components | 31,748,932.62 | 31,748,932.62 | yes |
| paid $: waterfall | 17,726,175.05 | 17,726,175.05 | yes |
| denied claims: monthly view | 1,715 | 1,715 | yes |
| denied claims: reasons | 1,715 | 1,715 | yes |
| claims by status: adjusted | 1,229 | 1,229 | yes |
| claims by status: denied | 1,715 | 1,715 | yes |
| claims by status: paid | 9,736 | 9,736 | yes |
| paid $ by status: adjusted | 1,952,390.64 | 1,952,390.64 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,773,784.41 | 15,773,784.41 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7543 |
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
| HDHP | 470 | 3054 | 6.50 | $10,093 |
| HMO | 508 | 3224 | 6.35 | $8,861 |
| PPO | 504 | 3146 | 6.24 | $8,510 |
| EPO | 514 | 3256 | 6.33 | $8,156 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0150 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0203 | 9 | 4 | 44.4% |
| MBR-0296 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 890 | $22,125,783 | $17,073,725 | 77.2% |
| 70450 | 1101 | $722,951 | $558,971 | 77.3% |
| 99213 | 1123 | $134,605 | $104,141 | 77.4% |
| 93000 | 1179 | $117,641 | $91,231 | 77.5% |
| 43239 | 1146 | $2,372,112 | $1,839,910 | 77.6% |
| 97110 | 1075 | $129,237 | $100,266 | 77.6% |

## Paid-amount concentration

Share of total paid (12680 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 127 | 17.2% |
| top 5% | 634 | 65.5% |
| top 10% | 1268 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 401 | 99285 (12%), 93000 (12%), 80053 (11%) |
| not medically necessary | 399 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 387 | 70450 (12%), 85025 (11%), 43239 (10%) |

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
| 27447 | 1041 | $24,927 | $14,431,162 | 14.5% |
| 43239 | 1336 | $2,066 | $1,555,079 | 14.2% |
| 99285 | 1323 | $1,054 | $796,853 | 13.7% |
| 70450 | 1260 | $654 | $474,680 | 12.6% |
| 99214 | 1261 | $168 | $120,719 | 13.6% |

## Member utilization

1904 of 1996 synthetic members have 3+ claims and account for 98.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |
| MBR-0963 | 14 | $60,406 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 447 | not medically necessary | 109 |
| HDHP | 419 | missing prior authorization | 100 |
| HMO | 437 | out-of-network provider | 104 |
| PPO | 412 | not medically necessary | 101 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3256 | 13.7% | 12.6% to 14.9% | no |
| HMO | 3224 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3146 | 13.1% | 12.0% to 14.3% | no |
| HDHP | 3054 | 13.7% | 12.5% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $247 | $1,614 | $1,379 | $1,663 | $1,372 | $1,578 |
| HDHP | $320 | $1,976 | $1,854 | $1,716 | $1,667 | $1,919 |
| HMO | $278 | $1,775 | $1,744 | $1,602 | $1,614 | $1,586 |
| PPO | $243 | $1,417 | $1,611 | $1,244 | $1,731 | $1,846 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1359 | 13.2% | 11.6% to 15.2% | no |
| 43239 | 1336 | 14.2% | 12.4% to 16.2% | no |
| 99285 | 1323 | 13.7% | 11.9% to 15.6% | no |
| 99213 | 1295 | 13.3% | 11.5% to 15.2% | no |
| 80053 | 1281 | 13.0% | 11.3% to 15.0% | no |
| 85025 | 1276 | 13.4% | 11.6% to 15.4% | no |
| 99214 | 1261 | 13.6% | 11.8% to 15.6% | no |
| 70450 | 1260 | 12.6% | 10.9% to 14.6% | no |
| 97110 | 1248 | 13.9% | 12.1% to 15.9% | no |
| 27447 | 1041 | 14.5% | 12.5% to 16.8% | no |

## Denial-reason mix by procedure

Among 1715 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.899, df = 36, p = 0.5689, Cramer's V = 0.0703. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 890 | 22.8% | 15.5% | $19,184 |
| 43239 | 1146 | 22.4% | 15.5% | $1,606 |
| 93000 | 1179 | 22.4% | 15.3% | $77 |
| 99213 | 1123 | 22.6% | 15.3% | $93 |
| 99285 | 1142 | 22.4% | 15.2% | $823 |
| 97110 | 1075 | 22.4% | 15.2% | $93 |
| 85025 | 1105 | 22.3% | 15.1% | $41 |
| 70450 | 1101 | 22.7% | 15.1% | $508 |
| 99214 | 1090 | 22.4% | 15.0% | $130 |
| 80053 | 1114 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1904). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 786 | 41.3% |
| 1 denial | 688 | 36.1% |
| 2+ denials | 430 | 22.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2263 | 286 | 12.6% | out-of-network provider |
| 18-29 | 1978 | 248 | 12.5% | not medically necessary |
| 30-44 | 2054 | 267 | 13.0% | out-of-network provider |
| 45-59 | 2072 | 284 | 13.7% | out-of-network provider |
| 60-74 | 2175 | 299 | 13.8% | not medically necessary |
| 75+ | 2138 | 331 | 15.5% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +464.9% | +440.7% | +1.23 pp |
| 2026-10 | +14.1% | +9.5% | +1.33 pp |
| 2026-11 | -16.3% | -9.0% | -1.08 pp |

## Potential duplicate services

350 groups share a member, procedure and service date (review queue, not a quality failure).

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
