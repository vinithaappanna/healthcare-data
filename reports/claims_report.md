# Healthcare Data - claims pipeline report

Generated 2026-12-10 07:35 UTC. All data is synthetic - no real member, patient or plan information.

**10820 claims** in store. Billed $26,537,085, paid $14,969,075, denied 1459 overall.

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
| 2026-09 | 3287 | $7,944,040 | $6,100,113 | $4,611,955 | 13.4% |
| 2026-10 | 3532 | $8,387,977 | $6,388,176 | $4,570,487 | 14.3% |
| 2026-11 | 2854 | $7,302,481 | $5,600,244 | $4,118,067 | 13.3% |
| 2026-12 | 147 | $337,266 | $258,522 | $149,021 | 16.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 6.0% |
| 2026-09 | 3287 | 30.4% |
| 2026-10 (largest) | 3532 | 32.6% |
| 2026-11 | 2854 | 26.4% |
| 2026-12 | 147 | 1.4% |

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
| 2026-09 | generated | 1689 | 52.1% | 12.8% |
| 2026-09 | regenerated | 1553 | 47.9% | 11.5% |
| 2026-10 | generated | 1927 | 55.1% | 14.6% |
| 2026-10 | regenerated | 1571 | 44.9% | 12.0% |
| 2026-11 | generated | 1813 | 63.9% | 13.9% |
| 2026-11 | regenerated | 1022 | 36.0% | 10.6% |
| 2026-12 | generated | 147 | 100.0% | 16.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1910 | $2,527 | $2,776,960 | 12.5% |
| M54.5 | Low back pain | 1912 | $2,228 | $2,490,677 | 13.0% |
| J06.9 | Acute upper respiratory infection | 1879 | $2,387 | $2,481,920 | 14.5% |
| R51 | Headache | 1890 | $2,414 | $2,480,750 | 14.0% |
| Z00.00 | General adult medical exam | 1417 | $3,023 | $2,452,506 | 13.7% |
| E11.9 | Type 2 diabetes without complications | 1812 | $2,274 | $2,286,261 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 228 | 12.7% | $10,502 |
| R51 | 93000 | 223 | 11.7% | $12,811 |
| R51 | 43239 | 216 | 16.7% | $249,373 |
| M54.5 | 85025 | 213 | 13.2% | $6,540 |
| M54.5 | 43239 | 210 | 14.8% | $235,248 |
| J06.9 | 99285 | 209 | 13.4% | $125,331 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8306 | 76.8% | $20,262,126 | $13,286,788 |
| adjusted | 1055 | 9.8% | $2,620,917 | $1,682,287 |
| denied | 1459 | 13.5% | $3,654,042 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 440 | missing prior authorization | 26.8% |
| 2026-10 | 504 | missing prior authorization | 26.4% |
| 2026-11 | 379 | out-of-network provider | 25.1% |
| 2026-12 | 24 | not medically necessary | 25.0% |

## Denial reasons

- out-of-network provider (345)
- missing prior authorization (334)
- not medically necessary (331)
- timely filing exceeded (318)
- duplicate claim (131)

## Plan mix

- EPO: 2771
- HMO: 2752
- PPO: 2680
- HDHP: 2617

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2771 | 13.9% | 54.6% |
| HMO | 2752 | 13.6% | 56.2% |
| PPO | 2680 | 12.9% | 55.4% |
| HDHP | 2617 | 13.6% | 59.2% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2335 | 22.6% | 16.2% |
| HMO | 2379 | 22.5% | 15.6% |
| EPO | 2387 | 23.6% | 15.2% |
| HDHP | 2260 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,654,042.18 | 13.8% |
| Network discount | $5,199,917.75 | 19.6% |
| Member share | $2,714,050.38 | 10.2% |
| Plan paid | $14,969,075.15 | 56.4% |
| Total billed | $26,537,085.46 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2617 | $151.22 | $2,682.22 | $32,419.95 |
| HMO | 2752 | $149.38 | $2,641.68 | $32,381.99 |
| PPO | 2680 | $149.14 | $2,539.00 | $32,232.49 |
| EPO | 2771 | $145.81 | $2,533.31 | $31,401.52 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10820 claims: chi2 = 1.256, df = 3, p = 0.7395. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10820 claims: chi2 = 12.959, df = 5, p = 0.0238. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1992 members with claims: mean 5.432, variance 5.622, variance-to-mean ratio 1.035. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.45 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.45 | 1.53x |
| CLM-61203-B07-000026 | 80053 | 119.68 | 78.45 | 1.53x |
| CLM-61205-B03-000009 | 80053 | 119.73 | 78.45 | 1.53x |
| CLM-00007-000110 | 80053 | 119.06 | 78.45 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2771 | 13.9% | 1,002,399.88 | 15.7% |
| HMO | 2752 | 13.6% | 951,940.32 | 14.1% |
| PPO | 2680 | 12.9% | 939,044.56 | 14.5% |
| HDHP | 2617 | 13.6% | 760,657.42 | 11.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 652 | 44.7% | 1,846,316.07 |
| network / coverage | 345 | 23.6% | 815,324.16 |
| clinical review | 331 | 22.7% | 774,304.65 |
| billing error | 131 | 9.0% | 218,097.30 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8306 | 8306 | 84.9% | 77.5% |
| adjusted | 1055 | 1055 | 84.7% | 78.0% |
| denied | 1459 | 1329 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 318 | $941,431 | 25.8% | $2,960 |
| missing prior authorization | 334 | $904,885 | 24.8% | $2,709 |
| out-of-network provider | 345 | $815,324 | 22.3% | $2,363 |
| not medically necessary | 331 | $774,305 | 21.2% | $2,339 |
| duplicate claim | 131 | $218,097 | 6.0% | $1,665 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 288 (309 later claims)
- Later claims denied as duplicate: 131
- Later claims still paid: 163 ($307,354 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 52 | 2.6% | $84,677 | 0.6% |
| 2 claims | 145 | 7.3% | $403,983 | 2.7% |
| 3 claims | 244 | 12.2% | $872,372 | 5.8% |
| 4+ claims | 1551 | 77.9% | $13,608,043 | 90.9% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3160 | 29.2% | $123,038 | 0.8% | 13.3% |
| $100-$999 | 5032 | 46.5% | $917,559 | 6.1% | 13.6% |
| $1,000-$9,999 | 1761 | 16.3% | $1,776,845 | 11.9% | 13.6% |
| $10,000+ | 867 | 8.0% | $12,151,633 | 81.2% | 13.7% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,820 | 10,820 | yes |
| claims: plan mix | 10,820 | 10,820 | yes |
| claims: plan performance | 10,820 | 10,820 | yes |
| claims: age bands | 10,820 | 10,820 | yes |
| claims: cost per member | 10,820 | 10,820 | yes |
| paid $: monthly view | 14,969,075.15 | 14,969,075.15 | yes |
| paid $: age bands | 14,969,076.11 | 14,969,075.15 | yes |
| denied claims: reasons | 1,459 | 1,459 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5683 |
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
| HDHP | 470 | 2617 | 5.57 | $8,747 |
| HMO | 506 | 2752 | 5.44 | $7,503 |
| PPO | 503 | 2680 | 5.33 | $7,118 |
| EPO | 513 | 2771 | 5.40 | $6,786 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0827 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 748 | $18,588,773 | $14,355,677 | 77.2% |
| 99214 | 932 | $156,501 | $121,008 | 77.3% |
| 43239 | 980 | $2,029,099 | $1,569,895 | 77.4% |
| 70450 | 935 | $614,975 | $476,187 | 77.4% |
| 93000 | 1009 | $100,649 | $78,020 | 77.5% |
| 99213 | 952 | $114,264 | $88,583 | 77.5% |

## Paid-amount concentration

Share of total paid (10820 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 109 | 17.5% |
| top 5% | 541 | 65.9% |
| top 10% | 1082 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 345 | 99285 (13%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 334 | 70450 (12%), 85025 (12%), 97110 (11%) |
| not medically necessary | 331 | 43239 (14%), 99285 (11%), 99213 (11%) |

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
| 27447 | 867 | $24,884 | $12,151,633 | 13.7% |
| 43239 | 1145 | $2,064 | $1,325,886 | 14.4% |
| 99285 | 1133 | $1,055 | $687,485 | 13.4% |
| 70450 | 1071 | $654 | $403,735 | 12.7% |
| 99214 | 1080 | $168 | $102,798 | 13.7% |

## Member utilization

1795 of 1992 synthetic members have 3+ claims and account for 96.7% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 14 | $4,998 |
| MBR-0963 | 13 | $48,128 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |
| MBR-1200 | 13 | $20,128 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 384 | not medically necessary | 93 |
| HDHP | 357 | missing prior authorization | 88 |
| HMO | 373 | timely filing exceeded | 89 |
| PPO | 345 | out-of-network provider | 83 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2771 | 13.9% | 12.6% to 15.2% | no |
| HMO | 2752 | 13.6% | 12.3% to 14.9% | no |
| PPO | 2680 | 12.9% | 11.7% to 14.2% | no |
| HDHP | 2617 | 13.6% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $242 | $1,464 | $1,333 | $1,593 | $1,428 | $1,574 |
| HDHP | $320 | $1,930 | $1,867 | $1,631 | $1,722 | $2,011 |
| HMO | $264 | $1,908 | $1,781 | $1,527 | $1,551 | $1,490 |
| PPO | $255 | $1,370 | $1,688 | $1,282 | $1,685 | $1,653 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1795). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 824 | 45.9% |
| 1 denial | 627 | 34.9% |
| 2+ denials | 344 | 19.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1895 | 234 | 12.3% | out-of-network provider |
| 18-29 | 1692 | 207 | 12.2% | out-of-network provider |
| 30-44 | 1774 | 231 | 13.0% | out-of-network provider |
| 45-59 | 1774 | 243 | 13.7% | out-of-network provider |
| 60-74 | 1843 | 254 | 13.8% | not medically necessary |
| 75+ | 1842 | 290 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +408.8% | +390.0% | +1.47 pp |
| 2026-10 | +7.4% | -0.9% | +0.88 pp |
| 2026-11 | -19.2% | -9.9% | -0.99 pp |

## Potential duplicate services

288 groups share a member, procedure and service date (review queue, not a quality failure).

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
