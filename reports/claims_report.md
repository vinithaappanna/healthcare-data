# Healthcare Data - claims pipeline report

Generated 2026-12-16 14:07 UTC. All data is synthetic - no real member, patient or plan information.

**12620 claims** in store. Billed $31,507,219, paid $17,571,319, denied 1707 overall.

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
| 2026-09 | 3634 | $8,750,919 | $6,714,331 | $5,065,630 | 13.2% |
| 2026-10 | 4148 | $10,299,121 | $7,856,432 | $5,560,547 | 14.5% |
| 2026-11 | 3470 | $8,907,519 | $6,808,807 | $4,980,225 | 13.4% |
| 2026-12 | 368 | $984,339 | $710,512 | $445,372 | 13.9% |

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
| 2026-09 | 3634 | 28.8% |
| 2026-10 (largest) | 4148 | 32.9% |
| 2026-11 | 3470 | 27.5% |
| 2026-12 | 368 | 2.9% |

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
| 2026-09 | generated | 2036 | 56.7% | 12.5% |
| 2026-09 | regenerated | 1553 | 43.3% | 11.5% |
| 2026-10 | generated | 2543 | 61.8% | 14.9% |
| 2026-10 | regenerated | 1571 | 38.2% | 12.0% |
| 2026-11 | generated | 2429 | 70.4% | 14.0% |
| 2026-11 | regenerated | 1022 | 29.6% | 10.6% |
| 2026-12 | generated | 368 | 100.0% | 13.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2219 | $2,545 | $3,253,538 | 12.6% |
| M54.5 | Low back pain | 2227 | $2,328 | $2,985,260 | 13.4% |
| Z00.00 | General adult medical exam | 1684 | $3,049 | $2,924,094 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2173 | $2,422 | $2,899,084 | 13.9% |
| R51 | Headache | 2203 | $2,381 | $2,768,528 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2114 | $2,381 | $2,740,814 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2227 | 13.4% | 12.0% to 14.9% | no |
| I10 | 2219 | 12.6% | 11.3% to 14.1% | no |
| R51 | 2203 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2173 | 13.9% | 12.5% to 15.4% | no |
| E11.9 | 2114 | 13.5% | 12.1% to 15.0% | no |
| Z00.00 | 1684 | 13.8% | 12.2% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 255 | 12.6% | $11,831 |
| R51 | 93000 | 252 | 12.3% | $14,470 |
| R51 | 43239 | 245 | 16.3% | $283,549 |
| M54.5 | 43239 | 242 | 14.9% | $272,955 |
| J06.9 | 70450 | 241 | 14.9% | $86,284 |
| J06.9 | 93000 | 241 | 11.6% | $14,020 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9694 | 76.8% | $23,914,403 | $15,640,159 |
| adjusted | 1219 | 9.7% | $2,989,917 | $1,931,160 |
| denied | 1707 | 13.5% | $4,602,899 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 478 | missing prior authorization | 26.4% |
| 2026-10 | 600 | missing prior authorization | 26.3% |
| 2026-11 | 466 | timely filing exceeded | 23.8% |
| 2026-12 | 51 | not medically necessary | 27.5% |

## Denial reasons

- out-of-network provider (398)
- not medically necessary (395)
- missing prior authorization (387)
- timely filing exceeded (359)
- duplicate claim (168)

## Plan mix

- EPO: 3243
- HMO: 3202
- PPO: 3133
- HDHP: 3042

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3243 | 13.8% | 54.1% |
| HMO | 3202 | 13.6% | 55.2% |
| PPO | 3133 | 13.1% | 54.9% |
| HDHP | 3042 | 13.7% | 58.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2724 | 22.7% | 16.4% |
| HMO | 2768 | 23.0% | 15.5% |
| EPO | 2796 | 23.1% | 15.2% |
| HDHP | 2625 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,602,898.88 | 14.6% |
| Network discount | $6,126,595.01 | 19.4% |
| Member share | $3,206,406.54 | 10.2% |
| Plan paid | $17,571,318.84 | 55.8% |
| Total billed | $31,507,219.27 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3202 | $148.52 | $2,669.56 | $32,520.79 |
| PPO | 3133 | $148.61 | $2,545.01 | $32,458.52 |
| HDHP | 3042 | $151.34 | $2,705.57 | $32,211.95 |
| EPO | 3243 | $147.04 | $2,549.63 | $31,545.34 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12620 claims: chi2 = 0.868, df = 3, p = 0.8333. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12620 claims: chi2 = 11.493, df = 5, p = 0.0424. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1996 members with claims: mean 6.323, variance 6.541, variance-to-mean ratio 1.035. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.36 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.36 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.36 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 79.00 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3243 | 13.8% | 1,290,492.19 | 17.0% |
| HMO | 3202 | 13.6% | 1,229,636.76 | 15.3% |
| PPO | 3133 | 13.1% | 1,174,654.17 | 15.0% |
| HDHP | 3042 | 13.7% | 908,115.76 | 11.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 746 | 43.7% | 2,249,617.63 |
| network / coverage | 398 | 23.3% | 1,083,087.95 |
| clinical review | 395 | 23.1% | 983,414.39 |
| billing error | 168 | 9.8% | 286,778.91 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9694 | 9694 | 84.8% | 77.5% |
| adjusted | 1219 | 1219 | 84.7% | 78.1% |
| denied | 1707 | 1540 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 359 | $1,159,532 | 25.2% | $3,230 |
| missing prior authorization | 387 | $1,090,085 | 23.7% | $2,817 |
| out-of-network provider | 398 | $1,083,088 | 23.5% | $2,721 |
| not medically necessary | 395 | $983,414 | 21.4% | $2,490 |
| duplicate claim | 168 | $286,779 | 6.2% | $1,707 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 349 (370 later claims)
- Later claims denied as duplicate: 168
- Later claims still paid: 186 ($376,823 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 20 | 1.0% | $20,929 | 0.1% |
| 2 claims | 74 | 3.7% | $309,863 | 1.8% |
| 3 claims | 162 | 8.1% | $545,127 | 3.1% |
| 4+ claims | 1740 | 87.2% | $16,695,400 | 95.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3680 | 29.2% | $143,293 | 0.8% | 13.2% |
| $100-$999 | 5860 | 46.4% | $1,067,173 | 6.1% | 13.5% |
| $1,000-$9,999 | 2047 | 16.2% | $2,065,770 | 11.8% | 13.6% |
| $10,000+ | 1033 | 8.2% | $14,295,084 | 81.3% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,620 | 12,620 | yes |
| claims: plan mix | 12,620 | 12,620 | yes |
| claims: plan performance | 12,620 | 12,620 | yes |
| claims: age bands | 12,620 | 12,620 | yes |
| claims: cost per member | 12,620 | 12,620 | yes |
| billed $: monthly view | 31,507,219.27 | 31,507,219.27 | yes |
| allowed $: monthly view | 24,067,863.13 | 24,067,863.13 | yes |
| paid $: monthly view | 17,571,318.84 | 17,571,318.84 | yes |
| paid $: age bands | 17,571,318.84 | 17,571,318.84 | yes |
| billed $: waterfall components | 31,507,219.27 | 31,507,219.27 | yes |
| paid $: waterfall | 17,571,318.84 | 17,571,318.84 | yes |
| denied claims: monthly view | 1,707 | 1,707 | yes |
| denied claims: reasons | 1,707 | 1,707 | yes |
| claims by status: adjusted | 1,219 | 1,219 | yes |
| claims by status: denied | 1,707 | 1,707 | yes |
| claims by status: paid | 9,694 | 9,694 | yes |
| paid $ by status: adjusted | 1,931,159.8 | 1,931,159.8 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,640,159.04 | 15,640,159.04 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7483 |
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
| HDHP | 470 | 3042 | 6.47 | $10,056 |
| HMO | 508 | 3202 | 6.30 | $8,739 |
| PPO | 504 | 3133 | 6.22 | $8,501 |
| EPO | 514 | 3243 | 6.31 | $8,018 |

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
| 27447 | 882 | $21,914,614 | $16,907,962 | 77.1% |
| 70450 | 1098 | $721,227 | $557,864 | 77.3% |
| 99213 | 1117 | $133,879 | $103,571 | 77.4% |
| 93000 | 1173 | $117,009 | $90,738 | 77.5% |
| 43239 | 1136 | $2,354,046 | $1,826,319 | 77.6% |
| 97110 | 1072 | $128,894 | $99,994 | 77.6% |

## Paid-amount concentration

Share of total paid (12620 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 127 | 17.4% |
| top 5% | 631 | 65.6% |
| top 10% | 1262 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 398 | 99285 (12%), 93000 (12%), 80053 (11%) |
| not medically necessary | 395 | 43239 (13%), 99285 (12%), 99213 (11%) |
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
| 27447 | 1033 | $24,915 | $14,295,084 | 14.6% |
| 43239 | 1326 | $2,068 | $1,543,105 | 14.3% |
| 99285 | 1316 | $1,054 | $793,020 | 13.6% |
| 70450 | 1257 | $655 | $473,687 | 12.7% |
| 99214 | 1257 | $168 | $120,285 | 13.6% |

## Member utilization

1902 of 1996 synthetic members have 3+ claims and account for 98.1% of paid dollars.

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
| HDHP | 417 | missing prior authorization | 100 |
| HMO | 434 | out-of-network provider | 103 |
| PPO | 409 | not medically necessary | 99 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3243 | 13.8% | 12.6% to 15.0% | no |
| HMO | 3202 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3133 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 3042 | 13.7% | 12.5% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,584 | $1,341 | $1,663 | $1,364 | $1,545 |
| HDHP | $321 | $1,985 | $1,857 | $1,719 | $1,667 | $1,909 |
| HMO | $276 | $1,786 | $1,723 | $1,575 | $1,591 | $1,592 |
| PPO | $244 | $1,423 | $1,618 | $1,251 | $1,733 | $1,852 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1350 | 13.1% | 11.4% to 15.0% | no |
| 43239 | 1326 | 14.3% | 12.6% to 16.3% | no |
| 99285 | 1316 | 13.6% | 11.9% to 15.6% | no |
| 99213 | 1289 | 13.3% | 11.6% to 15.3% | no |
| 80053 | 1274 | 13.0% | 11.3% to 15.0% | no |
| 85025 | 1274 | 13.3% | 11.6% to 15.3% | no |
| 70450 | 1257 | 12.7% | 10.9% to 14.6% | no |
| 99214 | 1257 | 13.6% | 11.8% to 15.6% | no |
| 97110 | 1244 | 13.8% | 12.0% to 15.9% | no |
| 27447 | 1033 | 14.6% | 12.6% to 16.9% | no |

## Denial-reason mix by procedure

Among 1707 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.818, df = 36, p = 0.5728, Cramer's V = 0.0704. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1136 | 22.4% | 15.5% | $1,608 |
| 27447 | 882 | 22.9% | 15.4% | $19,170 |
| 93000 | 1173 | 22.4% | 15.3% | $77 |
| 99213 | 1117 | 22.6% | 15.3% | $93 |
| 99285 | 1137 | 22.4% | 15.3% | $823 |
| 97110 | 1072 | 22.4% | 15.2% | $93 |
| 85025 | 1104 | 22.3% | 15.1% | $41 |
| 70450 | 1098 | 22.7% | 15.1% | $508 |
| 99214 | 1086 | 22.4% | 15.0% | $130 |
| 80053 | 1108 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1902). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 788 | 41.4% |
| 1 denial | 687 | 36.1% |
| 2+ denials | 427 | 22.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2255 | 284 | 12.6% | out-of-network provider |
| 18-29 | 1966 | 246 | 12.5% | not medically necessary |
| 30-44 | 2047 | 265 | 13.0% | out-of-network provider |
| 45-59 | 2062 | 284 | 13.8% | out-of-network provider |
| 60-74 | 2165 | 298 | 13.8% | not medically necessary |
| 75+ | 2125 | 330 | 15.5% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +462.5% | +438.2% | +1.23 pp |
| 2026-10 | +14.1% | +9.8% | +1.31 pp |
| 2026-11 | -16.4% | -10.4% | -1.04 pp |

## Potential duplicate services

349 groups share a member, procedure and service date (review queue, not a quality failure).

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
