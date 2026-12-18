# Healthcare Data - claims pipeline report

Generated 2026-12-18 06:12 UTC. All data is synthetic - no real member, patient or plan information.

**13100 claims** in store. Billed $32,995,385, paid $18,429,819, denied 1789 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-18). Do not compare that total with a full month.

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
| 2026-09 | 3720 | $9,011,189 | $6,919,414 | $5,219,163 | 13.2% |
| 2026-10 | 4291 | $10,676,356 | $8,113,642 | $5,751,442 | 14.7% |
| 2026-11 | 3622 | $9,468,617 | $7,238,896 | $5,314,050 | 13.5% |
| 2026-12 | 467 | $1,273,901 | $950,053 | $625,619 | 14.6% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.4% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.4% | 22 / 30 |
| 2026-07 | 47 | 0.4% | 24 / 31 |
| 2026-08 | 646 | 4.9% | 29 / 31 |
| 2026-09 | 3720 | 28.4% | 30 / 30 |
| 2026-10 (largest) | 4291 | 32.8% | 31 / 31 |
| 2026-11 | 3622 | 27.7% | 30 / 30 |
| 2026-12 | 467 | 3.6% | 18 / 31 |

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
| 2026-09 | generated | 2122 | 57.7% | 12.7% |
| 2026-09 | regenerated | 1553 | 42.3% | 11.5% |
| 2026-10 | generated | 2686 | 63.1% | 15.2% |
| 2026-10 | regenerated | 1571 | 36.9% | 12.0% |
| 2026-11 | generated | 2581 | 71.6% | 14.0% |
| 2026-11 | regenerated | 1022 | 28.4% | 10.6% |
| 2026-12 | generated | 467 | 100.0% | 14.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2306 | $2,641 | $3,486,347 | 12.8% |
| M54.5 | Low back pain | 2315 | $2,345 | $3,125,488 | 13.4% |
| Z00.00 | General adult medical exam | 1765 | $3,034 | $3,072,388 | 13.7% |
| J06.9 | Acute upper respiratory infection | 2244 | $2,439 | $3,005,472 | 14.2% |
| R51 | Headache | 2270 | $2,395 | $2,890,443 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 2200 | $2,368 | $2,849,681 | 13.6% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2315 | 13.4% | 12.1% to 14.8% | no |
| I10 | 2306 | 12.8% | 11.5% to 14.3% | no |
| R51 | 2270 | 14.3% | 12.9% to 15.8% | no |
| J06.9 | 2244 | 14.2% | 12.8% to 15.7% | no |
| E11.9 | 2200 | 13.6% | 12.2% to 15.0% | no |
| Z00.00 | 1765 | 13.7% | 12.2% to 15.4% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 261 | 12.3% | $12,245 |
| R51 | 43239 | 260 | 16.5% | $299,884 |
| R51 | 93000 | 256 | 13.3% | $14,551 |
| M54.5 | 43239 | 252 | 14.7% | $284,207 |
| M54.5 | 85025 | 251 | 13.9% | $7,541 |
| J06.9 | 70450 | 248 | 14.5% | $89,340 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10052 | 76.7% | $24,981,657 | $16,359,161 |
| adjusted | 1259 | 9.6% | $3,201,826 | $2,070,658 |
| denied | 1789 | 13.7% | $4,811,902 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 492 | missing prior authorization | 25.8% |
| 2026-10 | 630 | missing prior authorization | 25.4% |
| 2026-11 | 487 | timely filing exceeded | 23.6% |
| 2026-12 | 68 | not medically necessary | 32.4% |

## Denial reasons

- not medically necessary (419)
- out-of-network provider (412)
- missing prior authorization (398)
- timely filing exceeded (379)
- duplicate claim (181)

## Plan mix

- EPO: 3362
- HMO: 3344
- PPO: 3251
- HDHP: 3143

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3362 | 13.8% | 54.0% |
| HMO | 3344 | 13.8% | 55.7% |
| PPO | 3251 | 13.2% | 55.3% |
| HDHP | 3143 | 13.9% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2823 | 22.6% | 16.3% |
| HMO | 2884 | 23.0% | 15.3% |
| EPO | 2897 | 23.1% | 15.3% |
| HDHP | 2707 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,811,902.42 | 14.6% |
| Network discount | $6,406,384.42 | 19.4% |
| Member share | $3,347,278.80 | 10.1% |
| Plan paid | $18,429,819.32 | 55.9% |
| Total billed | $32,995,384.96 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3344 | $149.01 | $2,708.87 | $32,405.72 |
| PPO | 3251 | $149.13 | $2,545.72 | $32,400.67 |
| HDHP | 3143 | $151.61 | $2,712.05 | $32,361.19 |
| EPO | 3362 | $147.69 | $2,580.48 | $31,933.04 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13100 claims: chi2 = 0.904, df = 3, p = 0.8244. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13100 claims: chi2 = 11.627, df = 5, p = 0.0403. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.56, variance 6.804, variance-to-mean ratio 1.037. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.24 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.24 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.24 | 1.53x |
| CLM-61210-B03-000056 | 85025 | 79.78 | 52.24 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.24 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3362 | 13.8% | 1,383,369.34 | 17.1% |
| HMO | 3344 | 13.8% | 1,244,440.25 | 14.6% |
| PPO | 3251 | 13.2% | 1,184,335.20 | 14.7% |
| HDHP | 3143 | 13.9% | 999,757.63 | 12.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 777 | 43.4% | 2,320,126.13 |
| clinical review | 419 | 23.4% | 1,042,660.84 |
| network / coverage | 412 | 23.0% | 1,126,806.96 |
| billing error | 181 | 10.1% | 322,308.49 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10052 | 10052 | 84.9% | 77.5% |
| adjusted | 1259 | 1259 | 84.7% | 78.0% |
| denied | 1789 | 1609 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 379 | $1,197,502 | 24.9% | $3,160 |
| out-of-network provider | 412 | $1,126,807 | 23.4% | $2,735 |
| missing prior authorization | 398 | $1,122,624 | 23.3% | $2,821 |
| not medically necessary | 419 | $1,042,661 | 21.7% | $2,488 |
| duplicate claim | 181 | $322,308 | 6.7% | $1,781 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 367 (390 later claims)
- Later claims denied as duplicate: 181
- Later claims still paid: 193 ($386,910 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 16 | 0.8% | $21,104 | 0.1% |
| 2 claims | 64 | 3.2% | $273,769 | 1.5% |
| 3 claims | 146 | 7.3% | $478,582 | 2.6% |
| 4+ claims | 1771 | 88.7% | $17,656,364 | 95.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3798 | 29.0% | $147,352 | 0.8% | 13.4% |
| $100-$999 | 6084 | 46.4% | $1,107,000 | 6.0% | 13.6% |
| $1,000-$9,999 | 2133 | 16.3% | $2,151,334 | 11.7% | 13.7% |
| $10,000+ | 1085 | 8.3% | $15,024,133 | 81.5% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,100 | 13,100 | yes |
| claims: plan mix | 13,100 | 13,100 | yes |
| claims: plan performance | 13,100 | 13,100 | yes |
| claims: age bands | 13,100 | 13,100 | yes |
| claims: cost per member | 13,100 | 13,100 | yes |
| billed $: monthly view | 32,995,384.96 | 32,995,384.96 | yes |
| allowed $: monthly view | 25,199,785.52 | 25,199,785.52 | yes |
| paid $: monthly view | 18,429,819.32 | 18,429,819.32 | yes |
| paid $: age bands | 18,429,819.32 | 18,429,819.32 | yes |
| billed $: waterfall components | 32,995,384.96 | 32,995,384.96 | yes |
| paid $: waterfall | 18,429,819.32 | 18,429,819.32 | yes |
| denied claims: monthly view | 1,789 | 1,789 | yes |
| denied claims: reasons | 1,789 | 1,789 | yes |
| claims by status: adjusted | 1,259 | 1,259 | yes |
| claims by status: denied | 1,789 | 1,789 | yes |
| claims by status: paid | 10,052 | 10,052 | yes |
| paid $ by status: adjusted | 2,070,657.98 | 2,070,657.98 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 16,359,161.34 | 16,359,161.34 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7963 |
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
| HDHP | 470 | 3143 | 6.69 | $10,342 |
| HMO | 508 | 3344 | 6.58 | $9,352 |
| PPO | 504 | 3251 | 6.45 | $8,821 |
| EPO | 515 | 3362 | 6.53 | $8,490 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0232 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 928 | $22,998,092 | $17,755,614 | 77.2% |
| 70450 | 1143 | $751,270 | $580,465 | 77.3% |
| 99213 | 1161 | $139,454 | $107,783 | 77.3% |
| 99214 | 1120 | $188,278 | $145,920 | 77.5% |
| 43239 | 1186 | $2,455,706 | $1,904,669 | 77.6% |
| 93000 | 1204 | $120,109 | $93,197 | 77.6% |

## Paid-amount concentration

Share of total paid (13100 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 131 | 17.1% |
| top 5% | 655 | 65.2% |
| top 10% | 1310 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 419 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 412 | 99285 (12%), 93000 (12%), 43239 (11%) |
| missing prior authorization | 398 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 1085 | $24,871 | $15,024,133 | 14.5% |
| 43239 | 1389 | $2,067 | $1,610,314 | 14.6% |
| 99285 | 1361 | $1,053 | $820,341 | 13.7% |
| 70450 | 1312 | $655 | $493,117 | 12.9% |
| 99214 | 1299 | $168 | $123,975 | 13.8% |

## Member utilization

1917 of 1997 synthetic members have 3+ claims and account for 98.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-0963 | 15 | $60,406 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 465 | missing prior authorization | 112 |
| HDHP | 436 | missing prior authorization | 101 |
| HMO | 460 | not medically necessary | 110 |
| PPO | 428 | not medically necessary | 106 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3362 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3344 | 13.8% | 12.6% to 15.0% | no |
| PPO | 3251 | 13.2% | 12.0% to 14.4% | no |
| HDHP | 3143 | 13.9% | 12.7% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,594 | $1,408 | $1,665 | $1,396 | $1,633 |
| HDHP | $313 | $1,977 | $1,798 | $1,691 | $1,726 | $1,915 |
| HMO | $277 | $1,751 | $1,796 | $1,581 | $1,739 | $1,582 |
| PPO | $248 | $1,397 | $1,624 | $1,315 | $1,687 | $1,844 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1393 | 13.6% | 11.9% to 15.5% | no |
| 43239 | 1389 | 14.6% | 12.8% to 16.6% | no |
| 99285 | 1361 | 13.7% | 11.9% to 15.6% | no |
| 99213 | 1337 | 13.2% | 11.5% to 15.1% | no |
| 85025 | 1325 | 13.8% | 12.1% to 15.8% | no |
| 80053 | 1319 | 12.9% | 11.2% to 14.8% | no |
| 70450 | 1312 | 12.9% | 11.2% to 14.8% | no |
| 99214 | 1299 | 13.8% | 12.0% to 15.8% | no |
| 97110 | 1280 | 13.8% | 12.0% to 15.8% | no |
| 27447 | 1085 | 14.5% | 12.5% to 16.7% | no |

## Denial-reason mix by procedure

Among 1789 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.275, df = 36, p = 0.5989, Cramer's V = 0.0682. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1186 | 22.4% | 15.4% | $1,606 |
| 27447 | 928 | 22.8% | 15.4% | $19,133 |
| 99213 | 1161 | 22.7% | 15.3% | $93 |
| 93000 | 1204 | 22.4% | 15.3% | $77 |
| 99285 | 1175 | 22.3% | 15.3% | $824 |
| 97110 | 1103 | 22.4% | 15.2% | $93 |
| 85025 | 1142 | 22.3% | 15.1% | $41 |
| 70450 | 1143 | 22.7% | 15.0% | $508 |
| 99214 | 1120 | 22.5% | 15.0% | $130 |
| 80053 | 1149 | 22.0% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1917). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 762 | 39.8% |
| 1 denial | 701 | 36.6% |
| 2+ denials | 454 | 23.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2340 | 301 | 12.9% | out-of-network provider |
| 18-29 | 2035 | 254 | 12.5% | not medically necessary |
| 30-44 | 2126 | 282 | 13.3% | out-of-network provider |
| 45-59 | 2148 | 300 | 14.0% | out-of-network provider |
| 60-74 | 2242 | 306 | 13.7% | not medically necessary |
| 75+ | 2209 | 346 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +475.8% | +454.5% | +1.31 pp |
| 2026-10 | +15.3% | +10.2% | +1.46 pp |
| 2026-11 | -15.6% | -7.6% | -1.24 pp |

## Potential duplicate services

367 groups share a member, procedure and service date (review queue, not a quality failure).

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
