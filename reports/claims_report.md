# Healthcare Data - claims pipeline report

Generated 2026-12-15 13:04 UTC. All data is synthetic - no real member, patient or plan information.

**12320 claims** in store. Billed $30,661,417, paid $17,160,532, denied 1666 overall.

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
| 2026-09 | 3587 | $8,629,062 | $6,622,356 | $5,014,154 | 13.3% |
| 2026-10 | 4025 | $9,998,618 | $7,628,159 | $5,425,217 | 14.4% |
| 2026-11 | 3378 | $8,603,462 | $6,584,141 | $4,816,339 | 13.5% |
| 2026-12 | 330 | $864,953 | $640,094 | $385,277 | 13.6% |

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
| 2026-08 | 646 | 5.2% |
| 2026-09 | 3587 | 29.1% |
| 2026-10 (largest) | 4025 | 32.7% |
| 2026-11 | 3378 | 27.4% |
| 2026-12 | 330 | 2.7% |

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
| 2026-09 | generated | 1989 | 56.1% | 12.7% |
| 2026-09 | regenerated | 1553 | 43.9% | 11.5% |
| 2026-10 | generated | 2420 | 60.6% | 14.7% |
| 2026-10 | regenerated | 1571 | 39.4% | 12.0% |
| 2026-11 | generated | 2337 | 69.6% | 14.0% |
| 2026-11 | regenerated | 1022 | 30.4% | 10.6% |
| 2026-12 | generated | 330 | 100.0% | 13.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2152 | $2,515 | $3,124,761 | 12.6% |
| M54.5 | Low back pain | 2181 | $2,338 | $2,945,354 | 13.5% |
| Z00.00 | General adult medical exam | 1639 | $3,037 | $2,855,370 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2118 | $2,419 | $2,833,229 | 14.0% |
| R51 | Headache | 2158 | $2,380 | $2,717,316 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2072 | $2,371 | $2,684,502 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2181 | 13.5% | 12.1% to 15.0% | no |
| R51 | 2158 | 14.2% | 12.8% to 15.7% | no |
| I10 | 2152 | 12.6% | 11.2% to 14.0% | no |
| J06.9 | 2118 | 14.0% | 12.6% to 15.5% | no |
| E11.9 | 2072 | 13.4% | 12.0% to 14.9% | no |
| Z00.00 | 1639 | 13.6% | 12.0% to 15.3% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 253 | 12.7% | $11,744 |
| R51 | 93000 | 251 | 12.3% | $14,369 |
| R51 | 43239 | 240 | 16.7% | $276,148 |
| M54.5 | 43239 | 239 | 14.6% | $271,368 |
| J06.9 | 93000 | 236 | 11.9% | $13,695 |
| M54.5 | 93000 | 236 | 12.3% | $13,587 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9454 | 76.7% | $23,279,404 | $15,235,795 |
| adjusted | 1200 | 9.7% | $2,979,659 | $1,924,737 |
| denied | 1666 | 13.5% | $4,402,353 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 476 | missing prior authorization | 26.3% |
| 2026-10 | 578 | missing prior authorization | 26.5% |
| 2026-11 | 455 | timely filing exceeded | 24.2% |
| 2026-12 | 45 | not medically necessary | 26.7% |

## Denial reasons

- out-of-network provider (387)
- not medically necessary (385)
- missing prior authorization (378)
- timely filing exceeded (354)
- duplicate claim (162)

## Plan mix

- EPO: 3173
- HMO: 3123
- PPO: 3058
- HDHP: 2966

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3173 | 13.8% | 54.9% |
| HMO | 3123 | 13.5% | 55.1% |
| PPO | 3058 | 13.1% | 55.0% |
| HDHP | 2966 | 13.7% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2658 | 22.6% | 16.4% |
| HMO | 2701 | 22.9% | 15.5% |
| EPO | 2736 | 23.1% | 15.3% |
| HDHP | 2559 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,402,352.80 | 14.4% |
| Network discount | $5,967,998.40 | 19.5% |
| Member share | $3,130,533.57 | 10.2% |
| Plan paid | $17,160,531.82 | 56.0% |
| Total billed | $30,661,416.59 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3058 | $148.69 | $2,541.66 | $32,536.18 |
| HMO | 3123 | $148.32 | $2,645.20 | $32,499.92 |
| HDHP | 2966 | $151.50 | $2,721.22 | $32,309.20 |
| EPO | 3173 | $146.94 | $2,532.41 | $31,514.70 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12320 claims: chi2 = 0.782, df = 3, p = 0.8538. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12320 claims: chi2 = 12.151, df = 5, p = 0.0328. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1996 members with claims: mean 6.172, variance 6.381, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.45 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.45 | 1.52x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.45 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.97 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.45 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3123 | 13.5% | 1,203,550.54 | 15.5% |
| EPO | 3173 | 13.8% | 1,152,665.69 | 15.7% |
| PPO | 3058 | 13.1% | 1,140,589.96 | 14.9% |
| HDHP | 2966 | 13.7% | 905,546.61 | 11.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 732 | 43.9% | 2,195,433.89 |
| network / coverage | 387 | 23.2% | 990,021.25 |
| clinical review | 385 | 23.1% | 956,235.34 |
| billing error | 162 | 9.7% | 260,662.32 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9454 | 9454 | 84.9% | 77.5% |
| adjusted | 1200 | 1200 | 84.7% | 78.1% |
| denied | 1666 | 1505 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 354 | $1,129,187 | 25.7% | $3,190 |
| missing prior authorization | 378 | $1,066,246 | 24.2% | $2,821 |
| out-of-network provider | 387 | $990,021 | 22.5% | $2,558 |
| not medically necessary | 385 | $956,235 | 21.7% | $2,484 |
| duplicate claim | 162 | $260,662 | 5.9% | $1,609 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 340 (361 later claims)
- Later claims denied as duplicate: 162
- Later claims still paid: 183 ($359,132 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 26 | 1.3% | $23,514 | 0.1% |
| 2 claims | 82 | 4.1% | $318,766 | 1.9% |
| 3 claims | 173 | 8.7% | $565,562 | 3.3% |
| 4+ claims | 1715 | 85.9% | $16,252,689 | 94.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3595 | 29.2% | $140,071 | 0.8% | 13.2% |
| $100-$999 | 5719 | 46.4% | $1,041,530 | 6.1% | 13.5% |
| $1,000-$9,999 | 2003 | 16.3% | $2,017,845 | 11.8% | 13.7% |
| $10,000+ | 1003 | 8.1% | $13,961,085 | 81.4% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,320 | 12,320 | yes |
| claims: plan mix | 12,320 | 12,320 | yes |
| claims: plan performance | 12,320 | 12,320 | yes |
| claims: age bands | 12,320 | 12,320 | yes |
| claims: cost per member | 12,320 | 12,320 | yes |
| billed $: monthly view | 30,661,416.59 | 30,661,416.59 | yes |
| allowed $: monthly view | 23,452,531.0 | 23,452,531.0 | yes |
| paid $: monthly view | 17,160,531.82 | 17,160,531.82 | yes |
| paid $: age bands | 17,160,531.82 | 17,160,531.82 | yes |
| billed $: waterfall components | 30,661,416.59 | 30,661,416.59 | yes |
| paid $: waterfall | 17,160,531.82 | 17,160,531.82 | yes |
| denied claims: monthly view | 1,666 | 1,666 | yes |
| denied claims: reasons | 1,666 | 1,666 | yes |
| claims by status: adjusted | 1,200 | 1,200 | yes |
| claims by status: denied | 1,666 | 1,666 | yes |
| claims by status: paid | 9,454 | 9,454 | yes |
| paid $ by status: adjusted | 1,924,737.15 | 1,924,737.15 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,235,794.67 | 15,235,794.67 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7183 |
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
| HDHP | 470 | 2966 | 6.31 | $9,867 |
| HMO | 508 | 3123 | 6.15 | $8,424 |
| PPO | 504 | 3058 | 6.07 | $8,333 |
| EPO | 514 | 3173 | 6.17 | $7,868 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0786 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 859 | $21,387,628 | $16,512,219 | 77.2% |
| 99213 | 1087 | $130,422 | $100,934 | 77.4% |
| 70450 | 1068 | $702,408 | $543,912 | 77.4% |
| 93000 | 1153 | $115,011 | $89,189 | 77.5% |
| 99214 | 1062 | $178,234 | $138,261 | 77.6% |
| 43239 | 1110 | $2,298,004 | $1,782,786 | 77.6% |

## Paid-amount concentration

Share of total paid (12320 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 124 | 17.4% |
| top 5% | 616 | 65.7% |
| top 10% | 1232 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 387 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 385 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 378 | 70450 (12%), 85025 (11%), 43239 (11%) |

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
| 27447 | 1003 | $24,951 | $13,961,085 | 14.4% |
| 43239 | 1296 | $2,065 | $1,506,252 | 14.3% |
| 99285 | 1289 | $1,054 | $775,730 | 13.7% |
| 70450 | 1223 | $655 | $461,755 | 12.7% |
| 99214 | 1228 | $168 | $117,460 | 13.5% |

## Member utilization

1888 of 1996 synthetic members have 3+ claims and account for 98.0% of paid dollars.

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
| EPO | 437 | not medically necessary | 108 |
| HDHP | 407 | missing prior authorization | 96 |
| HMO | 422 | out-of-network provider | 99 |
| PPO | 400 | not medically necessary | 97 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3173 | 13.8% | 12.6% to 15.0% | no |
| HMO | 3123 | 13.5% | 12.4% to 14.8% | no |
| PPO | 3058 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 2966 | 13.7% | 12.5% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,543 | $1,346 | $1,702 | $1,375 | $1,556 |
| HDHP | $324 | $2,020 | $1,856 | $1,697 | $1,656 | $1,966 |
| HMO | $272 | $1,748 | $1,727 | $1,564 | $1,628 | $1,498 |
| PPO | $243 | $1,442 | $1,611 | $1,260 | $1,748 | $1,840 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1327 | 13.1% | 11.4% to 15.0% | no |
| 43239 | 1296 | 14.3% | 12.6% to 16.4% | no |
| 99285 | 1289 | 13.7% | 12.0% to 15.7% | no |
| 99213 | 1257 | 13.5% | 11.7% to 15.5% | no |
| 80053 | 1247 | 13.2% | 11.4% to 15.1% | no |
| 85025 | 1238 | 13.5% | 11.7% to 15.5% | no |
| 99214 | 1228 | 13.5% | 11.7% to 15.5% | no |
| 70450 | 1223 | 12.7% | 10.9% to 14.7% | no |
| 97110 | 1212 | 13.5% | 11.6% to 15.5% | no |
| 27447 | 1003 | 14.4% | 12.3% to 16.7% | no |

## Denial-reason mix by procedure

Among 1666 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.264, df = 36, p = 0.5994, Cramer's V = 0.0707. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1110 | 22.4% | 15.5% | $1,606 |
| 27447 | 859 | 22.8% | 15.4% | $19,223 |
| 93000 | 1153 | 22.4% | 15.4% | $77 |
| 99213 | 1087 | 22.6% | 15.3% | $93 |
| 99285 | 1112 | 22.4% | 15.2% | $823 |
| 97110 | 1049 | 22.4% | 15.1% | $93 |
| 70450 | 1068 | 22.6% | 15.1% | $509 |
| 85025 | 1071 | 22.3% | 15.1% | $41 |
| 99214 | 1062 | 22.4% | 15.0% | $130 |
| 80053 | 1083 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1888). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 798 | 42.3% |
| 1 denial | 673 | 35.6% |
| 2+ denials | 417 | 22.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2196 | 276 | 12.6% | out-of-network provider |
| 18-29 | 1925 | 239 | 12.4% | not medically necessary |
| 30-44 | 1994 | 257 | 12.9% | out-of-network provider |
| 45-59 | 2013 | 276 | 13.7% | out-of-network provider |
| 60-74 | 2116 | 295 | 13.9% | not medically necessary |
| 75+ | 2076 | 323 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +455.3% | +432.7% | +1.35 pp |
| 2026-10 | +12.2% | +8.2% | +1.09 pp |
| 2026-11 | -16.1% | -11.2% | -0.89 pp |

## Potential duplicate services

340 groups share a member, procedure and service date (review queue, not a quality failure).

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
