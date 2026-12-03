# Healthcare Data - claims pipeline report

Generated 2026-12-03 15:13 UTC. All data is synthetic - no real member, patient or plan information.

**8780 claims** in store. Billed $21,475,965, paid $12,232,213, denied 1171 overall.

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
| 2026-09 | 2814 | $6,618,099 | $5,085,108 | $3,863,993 | 13.3% |
| 2026-10 | 2817 | $6,755,694 | $5,134,438 | $3,716,547 | 14.3% |
| 2026-11 | 2137 | $5,516,217 | $4,232,340 | $3,119,653 | 13.0% |
| 2026-12 | 12 | $20,633 | $16,424 | $12,475 | 33.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 7.4% |
| 2026-09 | 2814 | 32.0% |
| 2026-10 (largest) | 2817 | 32.1% |
| 2026-11 | 2137 | 24.3% |
| 2026-12 | 12 | 0.1% |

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
| 2026-09 | generated | 1216 | 43.9% | 12.4% |
| 2026-09 | regenerated | 1553 | 56.1% | 11.5% |
| 2026-10 | generated | 1212 | 43.5% | 14.9% |
| 2026-10 | regenerated | 1571 | 56.5% | 12.0% |
| 2026-11 | generated | 1096 | 51.7% | 13.8% |
| 2026-11 | regenerated | 1022 | 48.2% | 10.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1543 | $2,563 | $2,287,865 | 12.4% |
| R51 | Headache | 1549 | $2,486 | $2,068,228 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1539 | $2,327 | $2,019,553 | 13.9% |
| Z00.00 | General adult medical exam | 1141 | $2,999 | $2,015,861 | 13.6% |
| M54.5 | Low back pain | 1533 | $2,202 | $1,981,268 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1475 | $2,233 | $1,859,437 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 190 | 13.2% | $10,914 |
| R51 | 80053 | 187 | 11.8% | $8,683 |
| R51 | 93000 | 183 | 10.4% | $10,601 |
| M54.5 | 85025 | 174 | 13.8% | $5,354 |
| J06.9 | 99285 | 172 | 11.6% | $102,058 |
| R51 | 43239 | 172 | 17.4% | $197,120 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6750 | 76.9% | $16,342,233 | $10,735,756 |
| adjusted | 859 | 9.8% | $2,314,941 | $1,496,457 |
| denied | 1171 | 13.3% | $2,818,791 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 374 | missing prior authorization | 27.0% |
| 2026-10 | 403 | missing prior authorization | 27.1% |
| 2026-11 | 278 | out-of-network provider | 24.5% |

## Denial reasons

- missing prior authorization (280)
- out-of-network provider (273)
- not medically necessary (272)
- timely filing exceeded (257)
- duplicate claim (89)

## Plan mix

- EPO: 2241
- HMO: 2202
- HDHP: 2177
- PPO: 2160

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2241 | 13.6% | 55.2% |
| HMO | 2202 | 13.5% | 57.1% |
| HDHP | 2177 | 13.4% | 59.9% |
| PPO | 2160 | 12.8% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1883 | 22.7% | 16.0% |
| EPO | 1936 | 23.6% | 15.3% |
| HMO | 1904 | 22.8% | 15.2% |
| HDHP | 1886 | 21.8% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,818,790.60 | 13.1% |
| Network discount | $4,232,778.52 | 19.7% |
| Member share | $2,192,182.51 | 10.2% |
| Plan paid | $12,232,213.14 | 57.0% |
| Total billed | $21,475,964.77 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2177 | $148.38 | $2,681.03 | $32,728.05 |
| PPO | 2160 | $150.61 | $2,548.57 | $32,663.11 |
| HMO | 2202 | $149.01 | $2,565.22 | $31,775.53 |
| EPO | 2241 | $146.08 | $2,550.97 | $31,317.52 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8780 claims: chi2 = 0.711, df = 3, p = 0.8706. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8780 claims: chi2 = 11.544, df = 5, p = 0.0416. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1970 members with claims: mean 4.457, variance 4.347, variance-to-mean ratio 0.975. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.37 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.36 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.36 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.36 | 1.53x |
| CLM-00007-000110 | 80053 | 119.06 | 78.36 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2160 | 12.8% | 785,442.52 | 14.6% |
| EPO | 2241 | 13.6% | 772,830.68 | 14.8% |
| HMO | 2202 | 13.5% | 648,405.57 | 12.9% |
| HDHP | 2177 | 13.4% | 612,111.83 | 10.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 537 | 45.9% | 1,374,424.94 |
| network / coverage | 273 | 23.3% | 624,845.78 |
| clinical review | 272 | 23.2% | 642,174.30 |
| billing error | 89 | 7.6% | 177,345.58 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6750 | 6750 | 84.9% | 77.5% |
| adjusted | 859 | 859 | 84.5% | 78.1% |
| denied | 1171 | 1083 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 280 | $720,612 | 25.6% | $2,574 |
| timely filing exceeded | 257 | $653,812 | 23.2% | $2,544 |
| not medically necessary | 272 | $642,174 | 22.8% | $2,361 |
| out-of-network provider | 273 | $624,846 | 22.2% | $2,289 |
| duplicate claim | 89 | $177,346 | 6.3% | $1,993 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 217 (229 later claims)
- Later claims denied as duplicate: 89
- Later claims still paid: 128 ($224,883 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 117 | 5.9% | $138,922 | 1.1% |
| 2 claims | 250 | 12.7% | $594,948 | 4.9% |
| 3 claims | 325 | 16.5% | $1,195,918 | 9.8% |
| 4+ claims | 1278 | 64.9% | $10,302,425 | 84.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2573 | 29.3% | $100,006 | 0.8% | 13.1% |
| $100-$999 | 4090 | 46.6% | $750,580 | 6.1% | 13.4% |
| $1,000-$9,999 | 1412 | 16.1% | $1,417,087 | 11.6% | 13.7% |
| $10,000+ | 705 | 8.0% | $9,964,541 | 81.5% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,780 | 8,780 | yes |
| claims: plan mix | 8,780 | 8,780 | yes |
| claims: plan performance | 8,780 | 8,780 | yes |
| claims: age bands | 8,780 | 8,780 | yes |
| claims: cost per member | 8,780 | 8,780 | yes |
| paid $: monthly view | 12,232,213.14 | 12,232,213.14 | yes |
| paid $: age bands | 12,232,194.2 | 12,232,213.14 | yes |
| denied claims: reasons | 1,171 | 1,171 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3643 |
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
| HDHP | 467 | 2177 | 4.66 | $7,511 |
| PPO | 497 | 2160 | 4.35 | $5,976 |
| HMO | 501 | 2202 | 4.40 | $5,730 |
| EPO | 505 | 2241 | 4.44 | $5,712 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0093 | 5 | 4 | 80.0% |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-1416 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 612 | $15,198,001 | $11,744,457 | 77.3% |
| 43239 | 782 | $1,615,495 | $1,248,895 | 77.3% |
| 99214 | 767 | $129,175 | $99,952 | 77.4% |
| 93000 | 830 | $82,505 | $63,866 | 77.4% |
| 85025 | 770 | $40,608 | $31,438 | 77.4% |
| 99213 | 767 | $92,061 | $71,380 | 77.5% |

## Paid-amount concentration

Share of total paid (8780 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 88 | 17.6% |
| top 5% | 439 | 65.9% |
| top 10% | 878 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 280 | 70450 (13%), 97110 (12%), 85025 (11%) |
| out-of-network provider | 273 | 93000 (13%), 99285 (12%), 80053 (12%) |
| not medically necessary | 272 | 43239 (15%), 99285 (12%), 93000 (12%) |

## Data quality gates

13 of 13 checks passed on this run.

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
| repair tag provenance | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 705 | $24,804 | $9,964,541 | 13.2% |
| 43239 | 913 | $2,056 | $1,054,294 | 14.3% |
| 99285 | 922 | $1,055 | $557,160 | 13.3% |
| 70450 | 871 | $653 | $330,880 | 12.5% |
| 99214 | 881 | $169 | $84,907 | 12.9% |

## Member utilization

1603 of 1970 synthetic members have 3+ claims and account for 94.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-1067 | 11 | $13,850 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 305 | not medically necessary | 76 |
| HDHP | 291 | missing prior authorization | 77 |
| HMO | 298 | not medically necessary | 75 |
| PPO | 277 | missing prior authorization | 68 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2241 | 13.6% | 12.2% to 15.1% | no |
| HMO | 2202 | 13.5% | 12.2% to 15.0% | no |
| HDHP | 2177 | 13.4% | 12.0% to 14.9% | no |
| PPO | 2160 | 12.8% | 11.5% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $231 | $1,400 | $1,237 | $1,665 | $1,574 | $1,712 |
| HDHP | $339 | $1,992 | $1,796 | $1,494 | $1,866 | $2,226 |
| HMO | $263 | $1,754 | $1,485 | $1,680 | $1,492 | $1,381 |
| PPO | $254 | $1,333 | $1,717 | $1,463 | $1,673 | $1,687 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1603). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 817 | 51.0% |
| 1 denial | 541 | 33.8% |
| 2+ denials | 245 | 15.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1527 | 179 | 11.7% | missing prior authorization |
| 18-29 | 1349 | 170 | 12.6% | out-of-network provider |
| 30-44 | 1462 | 198 | 13.5% | out-of-network provider |
| 45-59 | 1442 | 189 | 13.1% | out-of-network provider |
| 60-74 | 1512 | 201 | 13.3% | not medically necessary |
| 75+ | 1488 | 234 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +335.6% | +310.6% | +1.37 pp |
| 2026-10 | +0.1% | -3.8% | +1.02 pp |
| 2026-11 | -24.1% | -16.1% | -1.30 pp |

## Potential duplicate services

217 groups share a member, procedure and service date (review queue, not a quality failure).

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
