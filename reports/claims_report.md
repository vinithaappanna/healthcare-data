# Healthcare Data - claims pipeline report

Generated 2026-12-02 19:11 UTC. All data is synthetic - no real member, patient or plan information.

**8540 claims** in store. Billed $20,901,120, paid $11,907,983, denied 1130 overall.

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
| 2026-09 | 2726 | $6,363,133 | $4,896,853 | $3,722,558 | 13.3% |
| 2026-10 | 2737 | $6,620,151 | $5,031,451 | $3,646,933 | 14.2% |
| 2026-11 | 2074 | $5,332,918 | $4,092,414 | $3,006,897 | 12.9% |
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
| 2026-09 | 2726 | 31.9% |
| 2026-10 (largest) | 2737 | 32.0% |
| 2026-11 | 2074 | 24.3% |
| 2026-12 | 3 | 0.0% |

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
| 2026-09 | generated | 1128 | 42.1% | 12.3% |
| 2026-09 | regenerated | 1553 | 57.9% | 11.5% |
| 2026-10 | generated | 1132 | 41.9% | 14.8% |
| 2026-10 | regenerated | 1571 | 58.1% | 12.0% |
| 2026-11 | generated | 1033 | 50.3% | 13.6% |
| 2026-11 | regenerated | 1022 | 49.7% | 10.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1510 | $2,590 | $2,256,859 | 12.1% |
| R51 | Headache | 1508 | $2,467 | $1,995,095 | 13.6% |
| Z00.00 | General adult medical exam | 1102 | $2,989 | $1,955,596 | 13.6% |
| J06.9 | Acute upper respiratory infection | 1495 | $2,316 | $1,951,629 | 14.1% |
| M54.5 | Low back pain | 1487 | $2,219 | $1,940,135 | 12.8% |
| E11.9 | Type 2 diabetes without complications | 1438 | $2,235 | $1,808,670 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 184 | 13.0% | $10,543 |
| R51 | 80053 | 182 | 12.1% | $8,405 |
| R51 | 93000 | 177 | 9.6% | $10,339 |
| J06.9 | 99285 | 169 | 11.8% | $99,817 |
| M54.5 | 85025 | 169 | 13.6% | $5,233 |
| R51 | 43239 | 168 | 17.3% | $192,595 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6576 | 77.0% | $15,921,948 | $10,468,897 |
| adjusted | 833 | 9.8% | $2,230,235 | $1,439,086 |
| denied | 1131 | 13.2% | $2,748,937 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 362 | missing prior authorization | 27.1% |
| 2026-10 | 390 | missing prior authorization | 27.7% |
| 2026-11 | 267 | out-of-network provider | 24.0% |

## Denial reasons

- missing prior authorization (272)
- not medically necessary (263)
- out-of-network provider (261)
- timely filing exceeded (254)
- duplicate claim (81)

## Plan mix

- EPO: 2180
- HMO: 2136
- HDHP: 2114
- PPO: 2110

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2180 | 13.7% | 54.8% |
| HMO | 2136 | 13.3% | 57.3% |
| HDHP | 2114 | 13.2% | 59.9% |
| PPO | 2110 | 12.8% | 55.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1841 | 22.8% | 16.0% |
| EPO | 1882 | 23.7% | 15.3% |
| HMO | 1851 | 22.5% | 15.1% |
| HDHP | 1835 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,748,937.11 | 13.2% |
| Network discount | $4,109,883.46 | 19.7% |
| Member share | $2,134,315.91 | 10.2% |
| Plan paid | $11,907,983.47 | 57.0% |
| Total billed | $20,901,119.95 | 100.0% |

Unreconciled difference: $-0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2114 | $148.75 | $2,774.43 | $32,694.72 |
| PPO | 2110 | $151.05 | $2,548.57 | $32,672.62 |
| HMO | 2136 | $149.05 | $2,573.12 | $31,757.37 |
| EPO | 2180 | $146.00 | $2,507.06 | $31,263.25 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8540 claims: chi2 = 0.816, df = 3, p = 0.8456. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8540 claims: chi2 = 10.122, df = 5, p = 0.0718. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1968 members with claims: mean 4.339, variance 4.211, variance-to-mean ratio 0.97. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.12 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.12 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.12 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.12 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.12 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2110 | 12.8% | 758,850.24 | 14.4% |
| EPO | 2180 | 13.7% | 754,884.09 | 15.2% |
| HMO | 2136 | 13.3% | 628,332.99 | 12.9% |
| HDHP | 2114 | 13.2% | 606,869.79 | 10.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 526 | 46.5% | 1,352,883.96 |
| clinical review | 263 | 23.2% | 623,305.08 |
| network / coverage | 261 | 23.1% | 599,854.05 |
| billing error | 81 | 7.2% | 172,894.02 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6576 | 6576 | 84.9% | 77.5% |
| adjusted | 833 | 833 | 84.6% | 78.0% |
| denied | 1131 | 1051 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 272 | $701,355 | 25.5% | $2,579 |
| timely filing exceeded | 254 | $651,529 | 23.7% | $2,565 |
| not medically necessary | 263 | $623,305 | 22.7% | $2,370 |
| out-of-network provider | 261 | $599,854 | 21.8% | $2,298 |
| duplicate claim | 81 | $172,894 | 6.3% | $2,134 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 206 (217 later claims)
- Later claims denied as duplicate: 81
- Later claims still paid: 124 ($222,939 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 130 | 6.6% | $154,025 | 1.3% |
| 2 claims | 262 | 13.3% | $591,566 | 5.0% |
| 3 claims | 339 | 17.2% | $1,265,675 | 10.6% |
| 4+ claims | 1237 | 62.9% | $9,896,717 | 83.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2498 | 29.2% | $97,537 | 0.8% | 12.8% |
| $100-$999 | 3980 | 46.6% | $727,494 | 6.1% | 13.4% |
| $1,000-$9,999 | 1377 | 16.1% | $1,384,749 | 11.6% | 13.7% |
| $10,000+ | 685 | 8.0% | $9,698,204 | 81.4% | 13.1% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,540 | 8,540 | yes |
| claims: plan mix | 8,540 | 8,540 | yes |
| claims: plan performance | 8,540 | 8,540 | yes |
| claims: age bands | 8,540 | 8,540 | yes |
| claims: cost per member | 8,540 | 8,540 | yes |
| paid $: monthly view | 11,907,983.47 | 11,907,983.47 | yes |
| paid $: age bands | 11,907,989.94 | 11,907,983.47 | yes |
| denied claims: reasons | 1,131 | 1,131 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3403 |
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
| HDHP | 467 | 2114 | 4.53 | $7,396 |
| PPO | 496 | 2110 | 4.25 | $5,902 |
| HMO | 501 | 2136 | 4.26 | $5,591 |
| EPO | 504 | 2180 | 4.33 | $5,408 |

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
| 43239 | 767 | $1,587,474 | $1,226,423 | 77.3% |
| 27447 | 595 | $14,778,749 | $11,430,556 | 77.3% |
| 93000 | 810 | $80,538 | $62,355 | 77.4% |
| 99285 | 773 | $819,377 | $634,627 | 77.5% |
| 85025 | 746 | $39,517 | $30,609 | 77.5% |
| 97110 | 708 | $85,082 | $65,908 | 77.5% |

## Paid-amount concentration

Share of total paid (8540 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 86 | 17.6% |
| top 5% | 427 | 65.9% |
| top 10% | 854 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 272 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 263 | 43239 (16%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 261 | 99285 (13%), 80053 (12%), 93000 (12%) |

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
| 27447 | 685 | $24,832 | $9,698,204 | 13.1% |
| 43239 | 895 | $2,059 | $1,035,391 | 14.3% |
| 99285 | 894 | $1,053 | $537,471 | 13.5% |
| 70450 | 846 | $652 | $319,600 | 12.7% |
| 99214 | 860 | $169 | $82,786 | 13.1% |

## Member utilization

1576 of 1968 synthetic members have 3+ claims and account for 93.7% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-1067 | 11 | $13,850 |
| MBR-0297 | 11 | $4,897 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 298 | not medically necessary | 75 |
| HDHP | 279 | missing prior authorization | 74 |
| HMO | 285 | not medically necessary | 70 |
| PPO | 269 | missing prior authorization | 67 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2180 | 13.7% | 12.3% to 15.2% | no |
| HMO | 2136 | 13.3% | 12.0% to 14.8% | no |
| HDHP | 2114 | 13.2% | 11.8% to 14.7% | no |
| PPO | 2110 | 12.8% | 11.4% to 14.2% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $233 | $1,327 | $1,275 | $1,623 | $1,522 | $1,605 |
| HDHP | $342 | $2,017 | $1,782 | $1,523 | $1,887 | $2,304 |
| HMO | $267 | $1,803 | $1,519 | $1,667 | $1,448 | $1,404 |
| PPO | $256 | $1,363 | $1,764 | $1,485 | $1,687 | $1,665 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.2%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1576). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 814 | 51.6% |
| 1 denial | 532 | 33.8% |
| 2+ denials | 230 | 14.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1487 | 172 | 11.6% | missing prior authorization |
| 18-29 | 1319 | 168 | 12.7% | not medically necessary |
| 30-44 | 1419 | 192 | 13.5% | missing prior authorization |
| 45-59 | 1405 | 185 | 13.2% | out-of-network provider |
| 60-74 | 1465 | 191 | 13.0% | not medically necessary |
| 75+ | 1445 | 223 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +322.0% | +295.5% | +1.36 pp |
| 2026-10 | +0.4% | -2.0% | +0.97 pp |
| 2026-11 | -24.2% | -17.5% | -1.38 pp |

## Potential duplicate services

206 groups share a member, procedure and service date (review queue, not a quality failure).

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
