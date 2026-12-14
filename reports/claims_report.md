# Healthcare Data - claims pipeline report

Generated 2026-12-14 17:02 UTC. All data is synthetic - no real member, patient or plan information.

**12080 claims** in store. Billed $30,202,202, paid $16,879,396, denied 1637 overall.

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
| 2026-09 | 3538 | $8,589,940 | $6,594,343 | $4,991,080 | 13.3% |
| 2026-10 | 3941 | $9,795,545 | $7,469,438 | $5,298,328 | 14.4% |
| 2026-11 | 3302 | $8,470,670 | $6,481,226 | $4,729,624 | 13.5% |
| 2026-12 | 299 | $780,726 | $576,277 | $340,819 | 14.4% |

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
| 2026-08 | 646 | 5.3% |
| 2026-09 | 3538 | 29.3% |
| 2026-10 (largest) | 3941 | 32.6% |
| 2026-11 | 3302 | 27.3% |
| 2026-12 | 299 | 2.5% |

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
| 2026-09 | generated | 1940 | 55.5% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.5% | 11.5% |
| 2026-10 | generated | 2336 | 59.8% | 14.8% |
| 2026-10 | regenerated | 1571 | 40.2% | 12.0% |
| 2026-11 | generated | 2261 | 68.9% | 14.0% |
| 2026-11 | regenerated | 1022 | 31.1% | 10.6% |
| 2026-12 | generated | 299 | 100.0% | 14.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2120 | $2,526 | $3,086,650 | 12.6% |
| M54.5 | Low back pain | 2138 | $2,354 | $2,903,663 | 13.5% |
| J06.9 | Acute upper respiratory infection | 2069 | $2,438 | $2,787,722 | 14.0% |
| Z00.00 | General adult medical exam | 1608 | $3,031 | $2,775,420 | 13.8% |
| R51 | Headache | 2117 | $2,409 | $2,710,367 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2028 | $2,365 | $2,615,574 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2138 | 13.5% | 12.1% to 15.0% | no |
| I10 | 2120 | 12.6% | 11.2% to 14.0% | no |
| R51 | 2117 | 14.1% | 12.7% to 15.7% | no |
| J06.9 | 2069 | 14.0% | 12.6% to 15.6% | no |
| E11.9 | 2028 | 13.4% | 11.9% to 14.9% | no |
| Z00.00 | 1608 | 13.8% | 12.2% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 250 | 12.4% | $11,616 |
| R51 | 93000 | 243 | 12.3% | $13,909 |
| M54.5 | 43239 | 236 | 14.8% | $267,193 |
| R51 | 43239 | 235 | 15.7% | $273,187 |
| M54.5 | 85025 | 232 | 12.9% | $7,079 |
| M54.5 | 93000 | 230 | 12.6% | $13,114 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9269 | 76.7% | $22,911,741 | $14,994,035 |
| adjusted | 1174 | 9.7% | $2,923,505 | $1,885,361 |
| denied | 1637 | 13.6% | $4,366,956 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 471 | missing prior authorization | 26.3% |
| 2026-10 | 567 | missing prior authorization | 27.0% |
| 2026-11 | 444 | timely filing exceeded | 23.9% |
| 2026-12 | 43 | not medically necessary | 27.9% |

## Denial reasons

- not medically necessary (380)
- out-of-network provider (378)
- missing prior authorization (376)
- timely filing exceeded (347)
- duplicate claim (156)

## Plan mix

- EPO: 3104
- HMO: 3069
- PPO: 3000
- HDHP: 2907

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3104 | 13.9% | 54.8% |
| HMO | 3069 | 13.6% | 55.1% |
| PPO | 3000 | 13.1% | 55.0% |
| HDHP | 2907 | 13.6% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2607 | 22.6% | 16.4% |
| HMO | 2652 | 22.8% | 15.5% |
| EPO | 2673 | 23.2% | 15.2% |
| HDHP | 2511 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,366,955.92 | 14.5% |
| Network discount | $5,874,501.66 | 19.4% |
| Member share | $3,081,348.44 | 10.2% |
| Plan paid | $16,879,396.40 | 55.9% |
| Total billed | $30,202,202.42 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3000 | $149.03 | $2,548.32 | $32,632.03 |
| HMO | 3069 | $148.67 | $2,644.82 | $32,535.66 |
| HDHP | 2907 | $152.42 | $2,759.10 | $32,442.55 |
| EPO | 3104 | $146.90 | $2,543.61 | $31,485.56 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12080 claims: chi2 = 0.833, df = 3, p = 0.8415. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12080 claims: chi2 = 12.929, df = 5, p = 0.0241. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 6.055, variance 6.28, variance-to-mean ratio 1.037. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| HMO | 3069 | 13.6% | 1,183,709.23 | 15.6% |
| EPO | 3104 | 13.9% | 1,149,455.12 | 15.8% |
| PPO | 3000 | 13.1% | 1,133,587.35 | 15.0% |
| HDHP | 2907 | 13.6% | 900,204.22 | 11.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 723 | 44.2% | 2,173,351.48 |
| clinical review | 380 | 23.2% | 952,489.05 |
| network / coverage | 378 | 23.1% | 983,970.59 |
| billing error | 156 | 9.5% | 257,144.80 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9269 | 9269 | 84.9% | 77.5% |
| adjusted | 1174 | 1174 | 84.6% | 78.1% |
| denied | 1637 | 1482 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 347 | $1,109,254 | 25.4% | $3,197 |
| missing prior authorization | 376 | $1,064,098 | 24.4% | $2,830 |
| out-of-network provider | 378 | $983,971 | 22.5% | $2,603 |
| not medically necessary | 380 | $952,489 | 21.8% | $2,507 |
| duplicate claim | 156 | $257,145 | 5.9% | $1,648 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 333 (354 later claims)
- Later claims denied as duplicate: 156
- Later claims still paid: 182 ($359,083 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 29 | 1.5% | $46,722 | 0.3% |
| 2 claims | 90 | 4.5% | $311,444 | 1.8% |
| 3 claims | 180 | 9.0% | $594,467 | 3.5% |
| 4+ claims | 1696 | 85.0% | $15,926,763 | 94.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3516 | 29.1% | $136,891 | 0.8% | 13.2% |
| $100-$999 | 5610 | 46.4% | $1,023,534 | 6.1% | 13.6% |
| $1,000-$9,999 | 1965 | 16.3% | $1,981,134 | 11.7% | 13.6% |
| $10,000+ | 989 | 8.2% | $13,737,838 | 81.4% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,080 | 12,080 | yes |
| claims: plan mix | 12,080 | 12,080 | yes |
| claims: plan performance | 12,080 | 12,080 | yes |
| claims: age bands | 12,080 | 12,080 | yes |
| claims: cost per member | 12,080 | 12,080 | yes |
| billed $: monthly view | 30,202,202.42 | 30,202,202.42 | yes |
| allowed $: monthly view | 23,099,064.62 | 23,099,064.62 | yes |
| paid $: monthly view | 16,879,396.4 | 16,879,396.4 | yes |
| paid $: age bands | 16,879,415.37 | 16,879,396.4 | yes |
| denied claims: monthly view | 1,637 | 1,637 | yes |
| denied claims: reasons | 1,637 | 1,637 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6943 |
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
| HDHP | 470 | 2907 | 6.19 | $9,714 |
| HMO | 508 | 3069 | 6.04 | $8,248 |
| PPO | 504 | 3000 | 5.95 | $8,221 |
| EPO | 513 | 3104 | 6.05 | $7,759 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0752 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 846 | $21,051,043 | $16,250,213 | 77.2% |
| 70450 | 1050 | $691,840 | $535,572 | 77.4% |
| 93000 | 1120 | $111,720 | $86,516 | 77.4% |
| 99213 | 1060 | $127,119 | $98,442 | 77.4% |
| 99214 | 1039 | $174,414 | $135,249 | 77.5% |
| 43239 | 1088 | $2,253,145 | $1,747,479 | 77.6% |

## Paid-amount concentration

Share of total paid (12080 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 121 | 17.3% |
| top 5% | 604 | 65.5% |
| top 10% | 1208 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 380 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 378 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 376 | 70450 (11%), 85025 (11%), 43239 (10%) |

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
| 27447 | 989 | $24,945 | $13,737,838 | 14.5% |
| 43239 | 1270 | $2,066 | $1,475,969 | 14.3% |
| 99285 | 1266 | $1,055 | $765,054 | 13.5% |
| 70450 | 1203 | $656 | $454,856 | 12.7% |
| 99214 | 1201 | $168 | $114,827 | 13.5% |

## Member utilization

1876 of 1995 synthetic members have 3+ claims and account for 97.9% of paid dollars.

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
| EPO | 431 | not medically necessary | 107 |
| HDHP | 396 | missing prior authorization | 96 |
| HMO | 417 | not medically necessary | 98 |
| PPO | 393 | not medically necessary | 94 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3104 | 13.9% | 12.7% to 15.2% | no |
| HMO | 3069 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3000 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 2907 | 13.6% | 12.4% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $247 | $1,571 | $1,365 | $1,699 | $1,364 | $1,570 |
| HDHP | $332 | $1,926 | $1,878 | $1,731 | $1,680 | $1,995 |
| HMO | $270 | $1,759 | $1,747 | $1,523 | $1,652 | $1,463 |
| PPO | $246 | $1,458 | $1,640 | $1,273 | $1,790 | $1,807 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1290 | 13.2% | 11.4% to 15.1% | no |
| 43239 | 1270 | 14.3% | 12.5% to 16.4% | no |
| 99285 | 1266 | 13.5% | 11.7% to 15.5% | no |
| 99213 | 1229 | 13.8% | 11.9% to 15.8% | no |
| 80053 | 1227 | 13.3% | 11.5% to 15.3% | no |
| 85025 | 1212 | 13.5% | 11.7% to 15.6% | no |
| 70450 | 1203 | 12.7% | 10.9% to 14.7% | no |
| 99214 | 1201 | 13.5% | 11.7% to 15.5% | no |
| 97110 | 1193 | 13.4% | 11.6% to 15.5% | no |
| 27447 | 989 | 14.5% | 12.4% to 16.8% | no |

## Denial-reason mix by procedure

Among 1637 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.388, df = 36, p = 0.6876, Cramer's V = 0.0692. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1088 | 22.4% | 15.5% | $1,606 |
| 27447 | 846 | 22.8% | 15.5% | $19,208 |
| 99213 | 1060 | 22.6% | 15.4% | $93 |
| 93000 | 1120 | 22.6% | 15.3% | $77 |
| 99285 | 1095 | 22.4% | 15.2% | $824 |
| 97110 | 1033 | 22.4% | 15.1% | $93 |
| 99214 | 1039 | 22.5% | 15.1% | $130 |
| 70450 | 1050 | 22.6% | 15.1% | $510 |
| 85025 | 1048 | 22.2% | 15.0% | $41 |
| 80053 | 1064 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1876). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 801 | 42.7% |
| 1 denial | 668 | 35.6% |
| 2+ denials | 407 | 21.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2152 | 269 | 12.5% | out-of-network provider |
| 18-29 | 1887 | 234 | 12.4% | not medically necessary |
| 30-44 | 1962 | 255 | 13.0% | out-of-network provider |
| 45-59 | 1975 | 272 | 13.8% | out-of-network provider |
| 60-74 | 2071 | 288 | 13.9% | not medically necessary |
| 75+ | 2033 | 319 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +447.7% | +430.3% | +1.39 pp |
| 2026-10 | +11.4% | +6.2% | +1.07 pp |
| 2026-11 | -16.2% | -10.7% | -0.94 pp |

## Potential duplicate services

333 groups share a member, procedure and service date (review queue, not a quality failure).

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
