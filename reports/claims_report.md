# Healthcare Data - claims pipeline report

Generated 2026-12-04 21:17 UTC. All data is synthetic - no real member, patient or plan information.

**9260 claims** in store. Billed $22,609,032, paid $12,782,876, denied 1237 overall.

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
| 2026-09 | 2945 | $6,959,931 | $5,331,547 | $4,046,513 | 13.3% |
| 2026-10 | 2967 | $7,080,970 | $5,382,501 | $3,847,400 | 14.3% |
| 2026-11 | 2317 | $5,969,287 | $4,586,156 | $3,347,675 | 13.0% |
| 2026-12 | 31 | $33,522 | $27,426 | $21,743 | 22.6% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 7.0% |
| 2026-09 | 2945 | 31.8% |
| 2026-10 (largest) | 2967 | 32.0% |
| 2026-11 | 2317 | 25.0% |
| 2026-12 | 31 | 0.3% |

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
| 2026-09 | generated | 1347 | 46.5% | 12.6% |
| 2026-09 | regenerated | 1553 | 53.5% | 11.5% |
| 2026-10 | generated | 1362 | 46.4% | 14.8% |
| 2026-10 | regenerated | 1571 | 53.6% | 12.0% |
| 2026-11 | generated | 1276 | 55.5% | 13.7% |
| 2026-11 | regenerated | 1022 | 44.5% | 10.6% |
| 2026-12 | generated | 31 | 100.0% | 22.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1623 | $2,530 | $2,348,618 | 12.5% |
| R51 | Headache | 1628 | $2,457 | $2,168,521 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1630 | $2,360 | $2,156,541 | 14.2% |
| Z00.00 | General adult medical exam | 1213 | $3,038 | $2,125,209 | 13.7% |
| M54.5 | Low back pain | 1620 | $2,179 | $2,050,682 | 13.0% |
| E11.9 | Type 2 diabetes without complications | 1546 | $2,225 | $1,933,305 | 13.1% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 199 | 13.1% | $11,438 |
| R51 | 80053 | 194 | 12.4% | $8,979 |
| R51 | 93000 | 192 | 9.9% | $11,124 |
| M54.5 | 85025 | 185 | 14.1% | $5,620 |
| R51 | 43239 | 184 | 17.4% | $210,563 |
| J06.9 | 99285 | 183 | 12.6% | $108,957 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7114 | 76.8% | $17,119,904 | $11,223,850 |
| adjusted | 908 | 9.8% | $2,406,582 | $1,559,026 |
| denied | 1238 | 13.4% | $3,082,546 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 393 | missing prior authorization | 27.0% |
| 2026-10 | 424 | missing prior authorization | 27.4% |
| 2026-11 | 302 | out-of-network provider | 24.8% |

## Denial reasons

- missing prior authorization (295)
- out-of-network provider (289)
- not medically necessary (287)
- timely filing exceeded (270)
- duplicate claim (97)

## Plan mix

- EPO: 2360
- HMO: 2315
- PPO: 2293
- HDHP: 2292

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2360 | 13.7% | 54.5% |
| HMO | 2315 | 13.4% | 56.4% |
| PPO | 2293 | 12.9% | 55.0% |
| HDHP | 2292 | 13.4% | 60.0% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1998 | 22.7% | 16.2% |
| EPO | 2036 | 23.6% | 15.3% |
| HMO | 2004 | 22.7% | 15.2% |
| HDHP | 1984 | 22.1% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,082,545.94 | 13.6% |
| Network discount | $4,439,272.14 | 19.6% |
| Member share | $2,304,337.34 | 10.2% |
| Plan paid | $12,782,876.41 | 56.5% |
| Total billed | $22,609,031.83 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2292 | $149.59 | $2,686.71 | $32,657.79 |
| PPO | 2293 | $149.91 | $2,594.10 | $32,656.84 |
| HMO | 2315 | $148.32 | $2,592.08 | $32,000.97 |
| EPO | 2360 | $144.97 | $2,529.28 | $31,291.08 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9260 claims: chi2 = 0.784, df = 3, p = 0.8533. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9260 claims: chi2 = 10.095, df = 5, p = 0.0726. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1978 members with claims: mean 4.681, variance 4.688, variance-to-mean ratio 1.001. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.16 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.16 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.16 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.16 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2360 | 13.7% | 863,761.07 | 15.8% |
| PPO | 2293 | 12.9% | 853,901.35 | 15.1% |
| HMO | 2315 | 13.4% | 748,451.65 | 14.0% |
| HDHP | 2292 | 13.4% | 616,431.87 | 10.1% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 565 | 45.6% | 1,542,899.20 |
| network / coverage | 289 | 23.3% | 710,670.13 |
| clinical review | 287 | 23.2% | 647,714.46 |
| billing error | 97 | 7.8% | 181,262.15 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7114 | 7114 | 84.9% | 77.5% |
| adjusted | 908 | 908 | 84.6% | 78.1% |
| denied | 1238 | 1142 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 270 | $783,505 | 25.4% | $2,902 |
| missing prior authorization | 295 | $759,394 | 24.6% | $2,574 |
| out-of-network provider | 289 | $710,670 | 23.1% | $2,459 |
| not medically necessary | 287 | $647,714 | 21.0% | $2,257 |
| duplicate claim | 97 | $181,262 | 5.9% | $1,869 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 232 (245 later claims)
- Later claims denied as duplicate: 97
- Later claims still paid: 136 ($249,357 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 101 | 5.1% | $95,799 | 0.8% |
| 2 claims | 220 | 11.1% | $537,506 | 4.2% |
| 3 claims | 313 | 15.8% | $1,220,315 | 9.6% |
| 4+ claims | 1344 | 68.0% | $10,929,256 | 85.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2727 | 29.4% | $105,942 | 0.8% | 13.2% |
| $100-$999 | 4303 | 46.5% | $787,154 | 6.2% | 13.3% |
| $1,000-$9,999 | 1490 | 16.1% | $1,504,473 | 11.8% | 13.6% |
| $10,000+ | 740 | 8.0% | $10,385,307 | 81.2% | 13.7% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,260 | 9,260 | yes |
| claims: plan mix | 9,260 | 9,260 | yes |
| claims: plan performance | 9,260 | 9,260 | yes |
| claims: age bands | 9,260 | 9,260 | yes |
| claims: cost per member | 9,260 | 9,260 | yes |
| paid $: monthly view | 12,782,876.41 | 12,782,876.41 | yes |
| paid $: age bands | 12,782,884.59 | 12,782,876.41 | yes |
| denied claims: reasons | 1,238 | 1,238 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4123 |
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
| HDHP | 468 | 2292 | 4.90 | $7,847 |
| PPO | 501 | 2293 | 4.58 | $6,212 |
| HMO | 503 | 2315 | 4.60 | $6,008 |
| EPO | 506 | 2360 | 4.66 | $5,882 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-0093 | 6 | 4 | 66.7% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 639 | $15,868,889 | $12,254,035 | 77.2% |
| 99214 | 814 | $136,720 | $105,630 | 77.3% |
| 43239 | 833 | $1,726,612 | $1,335,244 | 77.3% |
| 93000 | 879 | $87,160 | $67,450 | 77.4% |
| 99213 | 816 | $98,030 | $75,886 | 77.4% |
| 85025 | 806 | $42,436 | $32,872 | 77.5% |

## Paid-amount concentration

Share of total paid (9260 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 93 | 17.7% |
| top 5% | 463 | 66.2% |
| top 10% | 926 | 85.3% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 295 | 70450 (13%), 85025 (12%), 97110 (12%) |
| out-of-network provider | 289 | 80053 (12%), 93000 (12%), 99285 (12%) |
| not medically necessary | 287 | 43239 (15%), 99285 (12%), 93000 (12%) |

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
| 27447 | 740 | $24,857 | $10,385,307 | 13.7% |
| 43239 | 971 | $2,062 | $1,127,155 | 14.2% |
| 99285 | 964 | $1,055 | $582,782 | 13.3% |
| 70450 | 904 | $654 | $343,260 | 12.6% |
| 99214 | 936 | $168 | $89,852 | 13.0% |

## Member utilization

1657 of 1978 synthetic members have 3+ claims and account for 95.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-0220 | 12 | $26,131 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 324 | not medically necessary | 80 |
| HDHP | 308 | missing prior authorization | 79 |
| HMO | 311 | not medically necessary | 77 |
| PPO | 295 | missing prior authorization | 73 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2360 | 13.7% | 12.4% to 15.2% | no |
| HMO | 2315 | 13.4% | 12.1% to 14.9% | no |
| PPO | 2293 | 12.9% | 11.6% to 14.3% | no |
| HDHP | 2292 | 13.4% | 12.1% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $234 | $1,345 | $1,183 | $1,675 | $1,550 | $1,665 |
| HDHP | $329 | $1,960 | $1,828 | $1,515 | $1,883 | $2,152 |
| HMO | $266 | $1,771 | $1,509 | $1,620 | $1,539 | $1,368 |
| PPO | $250 | $1,393 | $1,685 | $1,407 | $1,612 | $1,669 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1657). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 830 | 50.1% |
| 1 denial | 559 | 33.7% |
| 2+ denials | 268 | 16.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1610 | 191 | 11.9% | missing prior authorization |
| 18-29 | 1425 | 178 | 12.5% | out-of-network provider |
| 30-44 | 1538 | 206 | 13.4% | out-of-network provider |
| 45-59 | 1525 | 203 | 13.3% | out-of-network provider |
| 60-74 | 1596 | 218 | 13.7% | not medically necessary |
| 75+ | 1566 | 242 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +355.9% | +329.9% | +1.42 pp |
| 2026-10 | +0.8% | -4.9% | +0.95 pp |
| 2026-11 | -21.9% | -13.0% | -1.26 pp |

## Potential duplicate services

232 groups share a member, procedure and service date (review queue, not a quality failure).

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
