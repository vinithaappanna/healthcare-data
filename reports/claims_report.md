# Healthcare Data - claims pipeline report

Generated 2026-12-13 10:53 UTC. All data is synthetic - no real member, patient or plan information.

**11720 claims** in store. Billed $29,098,176, paid $16,278,497, denied 1591 overall.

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
| 2026-09 | 3473 | $8,362,241 | $6,418,985 | $4,860,618 | 13.2% |
| 2026-10 | 3824 | $9,323,621 | $7,106,418 | $5,055,577 | 14.5% |
| 2026-11 | 3176 | $8,154,274 | $6,241,962 | $4,541,451 | 13.4% |
| 2026-12 | 247 | $692,718 | $510,988 | $301,305 | 15.8% |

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
| 2026-08 | 646 | 5.5% |
| 2026-09 | 3473 | 29.6% |
| 2026-10 (largest) | 3824 | 32.6% |
| 2026-11 | 3176 | 27.1% |
| 2026-12 | 247 | 2.1% |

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
| 2026-09 | generated | 1875 | 54.7% | 12.6% |
| 2026-09 | regenerated | 1553 | 45.3% | 11.5% |
| 2026-10 | generated | 2219 | 58.6% | 15.0% |
| 2026-10 | regenerated | 1571 | 41.4% | 12.0% |
| 2026-11 | generated | 2135 | 67.6% | 14.0% |
| 2026-11 | regenerated | 1022 | 32.4% | 10.6% |
| 2026-12 | generated | 247 | 100.0% | 15.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2060 | $2,482 | $2,946,943 | 12.5% |
| Z00.00 | General adult medical exam | 1561 | $3,077 | $2,745,436 | 13.8% |
| M54.5 | Low back pain | 2073 | $2,306 | $2,742,748 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2017 | $2,441 | $2,716,756 | 14.1% |
| R51 | Headache | 2055 | $2,380 | $2,590,933 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 1954 | $2,347 | $2,535,682 | 13.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2073 | 13.6% | 12.2% to 15.2% | no |
| I10 | 2060 | 12.5% | 11.2% to 14.0% | no |
| R51 | 2055 | 14.2% | 12.8% to 15.8% | no |
| J06.9 | 2017 | 14.1% | 12.7% to 15.7% | no |
| E11.9 | 1954 | 13.2% | 11.8% to 14.8% | no |
| Z00.00 | 1561 | 13.8% | 12.2% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 245 | 12.7% | $11,296 |
| R51 | 93000 | 239 | 11.7% | $13,807 |
| R51 | 43239 | 229 | 15.7% | $267,694 |
| M54.5 | 85025 | 228 | 13.2% | $6,933 |
| M54.5 | 43239 | 227 | 14.5% | $256,922 |
| M54.5 | 93000 | 224 | 13.0% | $12,762 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8988 | 76.7% | $22,142,817 | $14,483,753 |
| adjusted | 1141 | 9.7% | $2,780,023 | $1,794,744 |
| denied | 1591 | 13.6% | $4,175,336 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 460 | missing prior authorization | 25.9% |
| 2026-10 | 554 | missing prior authorization | 27.1% |
| 2026-11 | 426 | out-of-network provider | 24.2% |
| 2026-12 | 39 | not medically necessary | 28.2% |

## Denial reasons

- out-of-network provider (371)
- not medically necessary (369)
- missing prior authorization (365)
- timely filing exceeded (336)
- duplicate claim (150)

## Plan mix

- EPO: 3009
- HMO: 2983
- PPO: 2911
- HDHP: 2817

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3009 | 14.0% | 54.7% |
| HMO | 2983 | 13.6% | 55.5% |
| PPO | 2911 | 13.0% | 54.5% |
| HDHP | 2817 | 13.6% | 58.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2532 | 22.8% | 16.5% |
| HMO | 2576 | 22.7% | 15.5% |
| EPO | 2587 | 23.3% | 15.1% |
| HDHP | 2434 | 22.4% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,175,335.64 | 14.3% |
| Network discount | $5,675,299.07 | 19.5% |
| Member share | $2,969,044.11 | 10.2% |
| Plan paid | $16,278,497.15 | 55.9% |
| Total billed | $29,098,175.97 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2817 | $152.00 | $2,743.57 | $32,554.38 |
| HMO | 2983 | $148.75 | $2,640.39 | $32,390.60 |
| PPO | 2911 | $148.85 | $2,537.23 | $32,339.13 |
| EPO | 3009 | $146.90 | $2,542.52 | $31,484.63 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11720 claims: chi2 = 1.297, df = 3, p = 0.7298. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11720 claims: chi2 = 13.12, df = 5, p = 0.0223. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.875, variance 6.01, variance-to-mean ratio 1.023. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3009 | 14.0% | 1,114,780.30 | 15.9% |
| PPO | 2911 | 13.0% | 1,106,243.10 | 15.5% |
| HMO | 2983 | 13.6% | 1,096,401.50 | 14.9% |
| HDHP | 2817 | 13.6% | 857,910.74 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 701 | 44.1% | 2,030,498.62 |
| network / coverage | 371 | 23.3% | 981,884.95 |
| clinical review | 369 | 23.2% | 914,443.34 |
| billing error | 150 | 9.4% | 248,508.73 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8988 | 8988 | 84.9% | 77.5% |
| adjusted | 1141 | 1141 | 84.6% | 78.1% |
| denied | 1591 | 1442 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 336 | $1,055,213 | 25.3% | $3,141 |
| out-of-network provider | 371 | $981,885 | 23.5% | $2,647 |
| missing prior authorization | 365 | $975,286 | 23.4% | $2,672 |
| not medically necessary | 369 | $914,443 | 21.9% | $2,478 |
| duplicate claim | 150 | $248,509 | 5.9% | $1,657 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 320 (341 later claims)
- Later claims denied as duplicate: 150
- Later claims still paid: 175 ($344,624 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 36 | 1.8% | $68,232 | 0.4% |
| 2 claims | 99 | 5.0% | $337,904 | 2.1% |
| 3 claims | 199 | 10.0% | $685,948 | 4.2% |
| 4+ claims | 1661 | 83.3% | $15,186,413 | 93.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3419 | 29.2% | $132,966 | 0.8% | 13.3% |
| $100-$999 | 5439 | 46.4% | $991,839 | 6.1% | 13.7% |
| $1,000-$9,999 | 1912 | 16.3% | $1,933,803 | 11.9% | 13.4% |
| $10,000+ | 950 | 8.1% | $13,219,889 | 81.2% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,720 | 11,720 | yes |
| claims: plan mix | 11,720 | 11,720 | yes |
| claims: plan performance | 11,720 | 11,720 | yes |
| claims: age bands | 11,720 | 11,720 | yes |
| claims: cost per member | 11,720 | 11,720 | yes |
| paid $: monthly view | 16,278,497.15 | 16,278,497.15 | yes |
| paid $: age bands | 16,278,504.86 | 16,278,497.15 | yes |
| denied claims: monthly view | 1,591 | 1,591 | yes |
| denied claims: reasons | 1,591 | 1,591 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6583 |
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
| HDHP | 470 | 2817 | 5.99 | $9,540 |
| HMO | 508 | 2983 | 5.87 | $8,033 |
| PPO | 504 | 2911 | 5.78 | $7,710 |
| EPO | 513 | 3009 | 5.87 | $7,462 |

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
| 27447 | 813 | $20,266,973 | $15,635,804 | 77.1% |
| 93000 | 1083 | $107,997 | $83,578 | 77.4% |
| 70450 | 1018 | $669,386 | $518,122 | 77.4% |
| 99214 | 1014 | $170,041 | $131,715 | 77.5% |
| 99213 | 1020 | $122,187 | $94,712 | 77.5% |
| 43239 | 1059 | $2,195,666 | $1,703,476 | 77.6% |

## Paid-amount concentration

Share of total paid (11720 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 118 | 17.4% |
| top 5% | 586 | 65.8% |
| top 10% | 1172 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 371 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 369 | 43239 (13%), 99285 (11%), 99213 (11%) |
| missing prior authorization | 365 | 85025 (12%), 70450 (12%), 97110 (11%) |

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
| 27447 | 950 | $24,970 | $13,219,889 | 14.4% |
| 43239 | 1235 | $2,067 | $1,439,068 | 14.2% |
| 99285 | 1229 | $1,057 | $747,069 | 13.3% |
| 70450 | 1166 | $655 | $440,136 | 12.7% |
| 99214 | 1172 | $168 | $111,895 | 13.5% |

## Member utilization

1860 of 1995 synthetic members have 3+ claims and account for 97.5% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 15 | $33,894 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-0209 | 14 | $35,589 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 422 | not medically necessary | 105 |
| HDHP | 383 | missing prior authorization | 94 |
| HMO | 407 | not medically necessary | 95 |
| PPO | 379 | not medically necessary | 91 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3009 | 14.0% | 12.8% to 15.3% | no |
| HMO | 2983 | 13.6% | 12.5% to 14.9% | no |
| PPO | 2911 | 13.0% | 11.8% to 14.3% | no |
| HDHP | 2817 | 13.6% | 12.4% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,615 | $1,374 | $1,621 | $1,372 | $1,522 |
| HDHP | $336 | $1,945 | $1,900 | $1,776 | $1,694 | $2,005 |
| HMO | $269 | $1,813 | $1,784 | $1,473 | $1,661 | $1,444 |
| PPO | $245 | $1,402 | $1,647 | $1,298 | $1,744 | $1,631 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1249 | 13.3% | 11.5% to 15.3% | no |
| 43239 | 1235 | 14.2% | 12.4% to 16.3% | no |
| 99285 | 1229 | 13.3% | 11.6% to 15.4% | no |
| 80053 | 1195 | 13.4% | 11.6% to 15.4% | no |
| 85025 | 1184 | 13.6% | 11.8% to 15.7% | no |
| 99213 | 1183 | 13.8% | 11.9% to 15.9% | no |
| 99214 | 1172 | 13.5% | 11.6% to 15.6% | no |
| 70450 | 1166 | 12.7% | 10.9% to 14.7% | no |
| 97110 | 1157 | 13.7% | 11.8% to 15.8% | no |
| 27447 | 950 | 14.4% | 12.3% to 16.8% | no |

## Denial-reason mix by procedure

Among 1591 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.526, df = 36, p = 0.6346, Cramer's V = 0.0715. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1059 | 22.4% | 15.5% | $1,609 |
| 27447 | 813 | 22.9% | 15.4% | $19,232 |
| 93000 | 1083 | 22.6% | 15.4% | $77 |
| 99213 | 1020 | 22.5% | 15.3% | $93 |
| 97110 | 999 | 22.3% | 15.2% | $94 |
| 99285 | 1065 | 22.4% | 15.2% | $827 |
| 70450 | 1018 | 22.6% | 15.0% | $509 |
| 85025 | 1023 | 22.2% | 15.0% | $41 |
| 99214 | 1014 | 22.5% | 15.0% | $130 |
| 80053 | 1035 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1860). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 817 | 43.9% |
| 1 denial | 646 | 34.7% |
| 2+ denials | 397 | 21.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2088 | 263 | 12.6% | out-of-network provider |
| 18-29 | 1829 | 225 | 12.3% | not medically necessary |
| 30-44 | 1903 | 247 | 13.0% | out-of-network provider |
| 45-59 | 1913 | 266 | 13.9% | out-of-network provider |
| 60-74 | 2013 | 279 | 13.9% | not medically necessary |
| 75+ | 1974 | 311 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +437.6% | +416.4% | +1.33 pp |
| 2026-10 | +10.1% | +4.0% | +1.24 pp |
| 2026-11 | -17.0% | -10.2% | -1.07 pp |

## Potential duplicate services

320 groups share a member, procedure and service date (review queue, not a quality failure).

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
