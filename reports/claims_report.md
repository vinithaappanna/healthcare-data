# Healthcare Data - claims pipeline report

Generated 2026-12-14 01:56 UTC. All data is synthetic - no real member, patient or plan information.

**11900 claims** in store. Billed $29,595,146, paid $16,542,546, denied 1616 overall.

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
| 2026-09 | 3508 | $8,490,994 | $6,518,646 | $4,923,988 | 13.3% |
| 2026-10 | 3880 | $9,536,717 | $7,279,518 | $5,171,855 | 14.4% |
| 2026-11 | 3246 | $8,300,423 | $6,350,089 | $4,621,148 | 13.5% |
| 2026-12 | 266 | $701,691 | $517,728 | $306,008 | 15.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.4% |
| 2026-09 | 3508 | 29.5% |
| 2026-10 (largest) | 3880 | 32.6% |
| 2026-11 | 3246 | 27.3% |
| 2026-12 | 266 | 2.2% |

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
| 2026-09 | generated | 1910 | 55.1% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.9% | 11.5% |
| 2026-10 | generated | 2275 | 59.2% | 14.8% |
| 2026-10 | regenerated | 1571 | 40.8% | 12.0% |
| 2026-11 | generated | 2205 | 68.3% | 14.1% |
| 2026-11 | regenerated | 1022 | 31.7% | 10.6% |
| 2026-12 | generated | 266 | 100.0% | 15.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2091 | $2,478 | $2,967,246 | 12.6% |
| M54.5 | Low back pain | 2108 | $2,303 | $2,793,189 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2041 | $2,443 | $2,756,851 | 14.1% |
| Z00.00 | General adult medical exam | 1586 | $3,038 | $2,754,301 | 13.8% |
| R51 | Headache | 2086 | $2,410 | $2,677,975 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 1988 | $2,378 | $2,592,985 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2108 | 13.6% | 12.2% to 15.1% | no |
| I10 | 2091 | 12.6% | 11.2% to 14.1% | no |
| R51 | 2086 | 14.1% | 12.7% to 15.7% | no |
| J06.9 | 2041 | 14.1% | 12.7% to 15.7% | no |
| E11.9 | 1988 | 13.3% | 11.9% to 14.9% | no |
| Z00.00 | 1586 | 13.8% | 12.2% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 247 | 12.6% | $11,434 |
| R51 | 93000 | 240 | 11.7% | $13,856 |
| R51 | 43239 | 233 | 15.9% | $271,630 |
| M54.5 | 43239 | 232 | 14.2% | $262,734 |
| M54.5 | 85025 | 231 | 13.0% | $7,053 |
| E11.9 | 93000 | 227 | 13.2% | $12,773 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9128 | 76.7% | $22,452,247 | $14,691,292 |
| adjusted | 1156 | 9.7% | $2,871,571 | $1,851,254 |
| denied | 1616 | 13.6% | $4,271,328 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 468 | missing prior authorization | 26.5% |
| 2026-10 | 559 | missing prior authorization | 27.0% |
| 2026-11 | 437 | timely filing exceeded | 23.8% |
| 2026-12 | 40 | not medically necessary | 30.0% |

## Denial reasons

- not medically necessary (375)
- out-of-network provider (374)
- missing prior authorization (372)
- timely filing exceeded (343)
- duplicate claim (152)

## Plan mix

- EPO: 3060
- HMO: 3027
- PPO: 2954
- HDHP: 2859

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3060 | 14.0% | 54.6% |
| HMO | 3027 | 13.7% | 55.3% |
| PPO | 2954 | 13.1% | 54.6% |
| HDHP | 2859 | 13.5% | 58.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2567 | 22.6% | 16.5% |
| HMO | 2613 | 22.7% | 15.6% |
| EPO | 2632 | 23.3% | 15.2% |
| HDHP | 2472 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,271,327.65 | 14.4% |
| Network discount | $5,758,729.99 | 19.5% |
| Member share | $3,022,542.41 | 10.2% |
| Plan paid | $16,542,545.63 | 55.9% |
| Total billed | $29,595,145.68 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2859 | $151.74 | $2,765.55 | $32,505.25 |
| HMO | 3027 | $148.67 | $2,626.09 | $32,495.94 |
| PPO | 2954 | $148.93 | $2,541.28 | $32,495.93 |
| EPO | 3060 | $146.92 | $2,542.30 | $31,527.98 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11900 claims: chi2 = 1.038, df = 3, p = 0.7919. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11900 claims: chi2 = 12.666, df = 5, p = 0.0267. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.965, variance 6.152, variance-to-mean ratio 1.031. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.34 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.34 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.34 | 1.52x |
| CLM-61117-B05-000050 | 85025 | 79.30 | 52.34 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3060 | 14.0% | 1,147,782.19 | 16.1% |
| HMO | 3027 | 13.7% | 1,133,073.63 | 15.2% |
| PPO | 2954 | 13.1% | 1,129,107.35 | 15.5% |
| HDHP | 2859 | 13.5% | 861,364.48 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 715 | 44.2% | 2,118,719.00 |
| clinical review | 375 | 23.2% | 918,737.75 |
| network / coverage | 374 | 23.1% | 982,189.41 |
| billing error | 152 | 9.4% | 251,681.49 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9128 | 9128 | 84.9% | 77.5% |
| adjusted | 1156 | 1156 | 84.6% | 78.1% |
| denied | 1616 | 1465 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 343 | $1,081,719 | 25.3% | $3,154 |
| missing prior authorization | 372 | $1,037,000 | 24.3% | $2,788 |
| out-of-network provider | 374 | $982,189 | 23.0% | $2,626 |
| not medically necessary | 375 | $918,738 | 21.5% | $2,450 |
| duplicate claim | 152 | $251,681 | 5.9% | $1,656 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 325 (346 later claims)
- Later claims denied as duplicate: 152
- Later claims still paid: 178 ($346,541 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 32 | 1.6% | $68,009 | 0.4% |
| 2 claims | 94 | 4.7% | $308,182 | 1.9% |
| 3 claims | 187 | 9.4% | $641,623 | 3.9% |
| 4+ claims | 1682 | 84.3% | $15,524,731 | 93.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3468 | 29.1% | $134,895 | 0.8% | 13.3% |
| $100-$999 | 5520 | 46.4% | $1,005,750 | 6.1% | 13.6% |
| $1,000-$9,999 | 1945 | 16.3% | $1,962,616 | 11.9% | 13.5% |
| $10,000+ | 967 | 8.1% | $13,439,285 | 81.2% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,900 | 11,900 | yes |
| claims: plan mix | 11,900 | 11,900 | yes |
| claims: plan performance | 11,900 | 11,900 | yes |
| claims: age bands | 11,900 | 11,900 | yes |
| claims: cost per member | 11,900 | 11,900 | yes |
| paid $: monthly view | 16,542,545.63 | 16,542,545.63 | yes |
| paid $: age bands | 16,542,528.65 | 16,542,545.63 | yes |
| denied claims: monthly view | 1,616 | 1,616 | yes |
| denied claims: reasons | 1,616 | 1,616 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6763 |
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
| HDHP | 470 | 2859 | 6.08 | $9,669 |
| HMO | 508 | 3027 | 5.96 | $8,095 |
| PPO | 504 | 2954 | 5.86 | $7,906 |
| EPO | 513 | 3060 | 5.96 | $7,605 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 827 | $20,597,310 | $15,899,755 | 77.2% |
| 70450 | 1030 | $677,687 | $524,488 | 77.4% |
| 93000 | 1106 | $110,231 | $85,347 | 77.4% |
| 99213 | 1043 | $124,888 | $96,756 | 77.5% |
| 99214 | 1025 | $171,865 | $133,162 | 77.5% |
| 43239 | 1078 | $2,230,936 | $1,730,374 | 77.6% |

## Paid-amount concentration

Share of total paid (11900 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 119 | 17.3% |
| top 5% | 595 | 65.8% |
| top 10% | 1190 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 375 | 43239 (13%), 99285 (11%), 99213 (11%) |
| out-of-network provider | 374 | 99285 (13%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 372 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 967 | $24,958 | $13,439,285 | 14.5% |
| 43239 | 1257 | $2,065 | $1,461,387 | 14.2% |
| 99285 | 1251 | $1,056 | $757,990 | 13.4% |
| 70450 | 1180 | $655 | $445,350 | 12.7% |
| 99214 | 1185 | $168 | $113,132 | 13.5% |

## Member utilization

1869 of 1995 synthetic members have 3+ claims and account for 97.7% of paid dollars.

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
| EPO | 428 | not medically necessary | 106 |
| HDHP | 387 | missing prior authorization | 95 |
| HMO | 414 | not medically necessary | 98 |
| PPO | 387 | not medically necessary | 92 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3060 | 14.0% | 12.8% to 15.3% | no |
| HMO | 3027 | 13.7% | 12.5% to 14.9% | no |
| PPO | 2954 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2859 | 13.5% | 12.3% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $247 | $1,587 | $1,356 | $1,663 | $1,353 | $1,554 |
| HDHP | $336 | $1,946 | $1,884 | $1,761 | $1,703 | $2,018 |
| HMO | $269 | $1,800 | $1,762 | $1,487 | $1,637 | $1,434 |
| PPO | $247 | $1,384 | $1,667 | $1,289 | $1,751 | $1,701 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1273 | 13.1% | 11.4% to 15.1% | no |
| 43239 | 1257 | 14.2% | 12.4% to 16.3% | no |
| 99285 | 1251 | 13.4% | 11.6% to 15.3% | no |
| 99213 | 1211 | 13.9% | 12.0% to 15.9% | no |
| 80053 | 1208 | 13.4% | 11.6% to 15.4% | no |
| 85025 | 1198 | 13.6% | 11.8% to 15.7% | no |
| 99214 | 1185 | 13.5% | 11.7% to 15.6% | no |
| 70450 | 1180 | 12.7% | 10.9% to 14.7% | no |
| 97110 | 1170 | 13.7% | 11.8% to 15.8% | no |
| 27447 | 967 | 14.5% | 12.4% to 16.8% | no |

## Denial-reason mix by procedure

Among 1616 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.42, df = 36, p = 0.5919, Cramer's V = 0.0719. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1078 | 22.4% | 15.6% | $1,605 |
| 27447 | 827 | 22.8% | 15.5% | $19,226 |
| 99213 | 1043 | 22.5% | 15.4% | $93 |
| 93000 | 1106 | 22.6% | 15.3% | $77 |
| 97110 | 1010 | 22.4% | 15.2% | $93 |
| 99285 | 1084 | 22.4% | 15.2% | $824 |
| 70450 | 1030 | 22.6% | 15.1% | $509 |
| 85025 | 1035 | 22.2% | 15.1% | $41 |
| 99214 | 1025 | 22.5% | 15.0% | $130 |
| 80053 | 1046 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1869). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 809 | 43.3% |
| 1 denial | 656 | 35.1% |
| 2+ denials | 404 | 21.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2120 | 267 | 12.6% | out-of-network provider |
| 18-29 | 1858 | 230 | 12.4% | not medically necessary |
| 30-44 | 1932 | 251 | 13.0% | out-of-network provider |
| 45-59 | 1943 | 270 | 13.9% | out-of-network provider |
| 60-74 | 2042 | 283 | 13.9% | not medically necessary |
| 75+ | 2005 | 315 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +443.0% | +423.2% | +1.42 pp |
| 2026-10 | +10.6% | +5.0% | +1.07 pp |
| 2026-11 | -16.3% | -10.7% | -0.94 pp |

## Potential duplicate services

325 groups share a member, procedure and service date (review queue, not a quality failure).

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
