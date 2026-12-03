# Healthcare Data - claims pipeline report

Generated 2026-12-03 10:13 UTC. All data is synthetic - no real member, patient or plan information.

**8720 claims** in store. Billed $21,375,335, paid $12,182,580, denied 1163 overall.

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
| 2026-09 | 2792 | $6,569,804 | $5,046,074 | $3,841,818 | 13.4% |
| 2026-10 | 2795 | $6,745,228 | $5,126,560 | $3,710,370 | 14.3% |
| 2026-11 | 2125 | $5,474,813 | $4,203,083 | $3,098,633 | 13.0% |
| 2026-12 | 8 | $20,168 | $16,116 | $12,213 | 37.5% |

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
| 2026-09 | 2792 | 32.0% |
| 2026-10 (largest) | 2795 | 32.0% |
| 2026-11 | 2125 | 24.4% |
| 2026-12 | 8 | 0.1% |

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
| 2026-09 | generated | 1194 | 43.5% | 12.6% |
| 2026-09 | regenerated | 1553 | 56.5% | 11.5% |
| 2026-10 | generated | 1190 | 43.1% | 14.9% |
| 2026-10 | regenerated | 1571 | 56.9% | 12.0% |
| 2026-11 | generated | 1084 | 51.5% | 13.8% |
| 2026-11 | regenerated | 1022 | 48.5% | 10.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1538 | $2,570 | $2,287,261 | 12.3% |
| R51 | Headache | 1539 | $2,498 | $2,064,781 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1528 | $2,342 | $2,018,605 | 13.9% |
| Z00.00 | General adult medical exam | 1130 | $3,003 | $1,999,337 | 13.6% |
| M54.5 | Low back pain | 1523 | $2,204 | $1,980,009 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1462 | $2,222 | $1,832,586 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 189 | 13.2% | $10,819 |
| R51 | 80053 | 185 | 11.9% | $8,587 |
| R51 | 93000 | 182 | 10.4% | $10,552 |
| J06.9 | 99285 | 172 | 11.6% | $102,058 |
| M54.5 | 85025 | 172 | 14.0% | $5,292 |
| M54.5 | 99285 | 170 | 17.6% | $99,912 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6703 | 76.9% | $16,281,218 | $10,697,378 |
| adjusted | 854 | 9.8% | $2,293,823 | $1,485,202 |
| denied | 1163 | 13.3% | $2,800,294 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 373 | missing prior authorization | 26.8% |
| 2026-10 | 399 | missing prior authorization | 27.3% |
| 2026-11 | 276 | out-of-network provider | 24.3% |

## Denial reasons

- missing prior authorization (278)
- not medically necessary (272)
- out-of-network provider (270)
- timely filing exceeded (257)
- duplicate claim (86)

## Plan mix

- EPO: 2229
- HMO: 2183
- HDHP: 2161
- PPO: 2147

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2229 | 13.6% | 55.3% |
| HMO | 2183 | 13.5% | 57.1% |
| HDHP | 2161 | 13.4% | 59.9% |
| PPO | 2147 | 12.9% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1871 | 22.7% | 16.0% |
| EPO | 1926 | 23.6% | 15.2% |
| HMO | 1889 | 22.7% | 15.0% |
| HDHP | 1871 | 21.8% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,800,294.02 | 13.1% |
| Network discount | $4,214,052.83 | 19.7% |
| Member share | $2,178,408.43 | 10.2% |
| Plan paid | $12,182,579.65 | 57.0% |
| Total billed | $21,375,334.93 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2161 | $148.38 | $2,692.15 | $32,746.16 |
| PPO | 2147 | $150.97 | $2,583.33 | $32,665.59 |
| HMO | 2183 | $149.03 | $2,565.13 | $31,814.97 |
| EPO | 2229 | $146.11 | $2,536.84 | $31,334.22 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8720 claims: chi2 = 0.603, df = 3, p = 0.8957. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8720 claims: chi2 = 11.324, df = 5, p = 0.0453. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1969 members with claims: mean 4.429, variance 4.298, variance-to-mean ratio 0.97. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.45 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.45 | 1.53x |
| CLM-00007-000110 | 80053 | 119.06 | 78.45 | 1.52x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.45 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.45 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2147 | 12.9% | 785,372.87 | 14.7% |
| EPO | 2229 | 13.6% | 755,423.32 | 14.6% |
| HMO | 2183 | 13.5% | 647,424.12 | 13.0% |
| HDHP | 2161 | 13.4% | 612,073.71 | 10.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 535 | 46.0% | 1,357,047.05 |
| clinical review | 272 | 23.4% | 642,174.30 |
| network / coverage | 270 | 23.2% | 623,946.91 |
| billing error | 86 | 7.4% | 177,125.76 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6703 | 6703 | 84.9% | 77.5% |
| adjusted | 854 | 854 | 84.6% | 78.1% |
| denied | 1163 | 1078 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 278 | $703,235 | 25.1% | $2,530 |
| timely filing exceeded | 257 | $653,812 | 23.4% | $2,544 |
| not medically necessary | 272 | $642,174 | 22.9% | $2,361 |
| out-of-network provider | 270 | $623,947 | 22.3% | $2,311 |
| duplicate claim | 86 | $177,126 | 6.3% | $2,060 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 214 (226 later claims)
- Later claims denied as duplicate: 86
- Later claims still paid: 128 ($224,883 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 119 | 6.0% | $139,124 | 1.1% |
| 2 claims | 254 | 12.9% | $612,425 | 5.0% |
| 3 claims | 327 | 16.6% | $1,202,505 | 9.9% |
| 4+ claims | 1269 | 64.5% | $10,228,526 | 84.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2547 | 29.2% | $99,137 | 0.8% | 13.0% |
| $100-$999 | 4067 | 46.6% | $746,633 | 6.1% | 13.5% |
| $1,000-$9,999 | 1405 | 16.1% | $1,407,801 | 11.6% | 13.7% |
| $10,000+ | 701 | 8.0% | $9,929,009 | 81.5% | 13.1% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,720 | 8,720 | yes |
| claims: plan mix | 8,720 | 8,720 | yes |
| claims: plan performance | 8,720 | 8,720 | yes |
| claims: age bands | 8,720 | 8,720 | yes |
| claims: cost per member | 8,720 | 8,720 | yes |
| paid $: monthly view | 12,182,579.65 | 12,182,579.65 | yes |
| paid $: age bands | 12,182,574.2 | 12,182,579.65 | yes |
| denied claims: reasons | 1,163 | 1,163 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3583 |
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
| HDHP | 467 | 2161 | 4.63 | $7,498 |
| PPO | 496 | 2147 | 4.33 | $5,980 |
| HMO | 501 | 2183 | 4.36 | $5,687 |
| EPO | 505 | 2229 | 4.41 | $5,674 |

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
| 27447 | 609 | $15,136,937 | $11,697,828 | 77.3% |
| 43239 | 777 | $1,604,343 | $1,239,921 | 77.3% |
| 85025 | 762 | $40,210 | $31,134 | 77.4% |
| 93000 | 825 | $82,021 | $63,510 | 77.4% |
| 99214 | 758 | $127,738 | $98,976 | 77.5% |
| 97110 | 719 | $86,402 | $66,969 | 77.5% |

## Paid-amount concentration

Share of total paid (8720 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 88 | 17.6% |
| top 5% | 436 | 65.8% |
| top 10% | 872 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 278 | 70450 (13%), 97110 (12%), 85025 (12%) |
| not medically necessary | 272 | 43239 (15%), 99285 (12%), 93000 (12%) |
| out-of-network provider | 270 | 93000 (13%), 99285 (13%), 80053 (12%) |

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
| 27447 | 701 | $24,833 | $9,929,009 | 13.1% |
| 43239 | 908 | $2,055 | $1,046,857 | 14.4% |
| 99285 | 919 | $1,055 | $554,631 | 13.4% |
| 70450 | 866 | $653 | $329,141 | 12.5% |
| 99214 | 872 | $169 | $84,051 | 13.1% |

## Member utilization

1596 of 1969 synthetic members have 3+ claims and account for 93.8% of paid dollars.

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
| EPO | 303 | not medically necessary | 76 |
| HDHP | 290 | missing prior authorization | 77 |
| HMO | 294 | not medically necessary | 75 |
| PPO | 276 | missing prior authorization | 67 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2229 | 13.6% | 12.2% to 15.1% | no |
| HMO | 2183 | 13.5% | 12.1% to 15.0% | no |
| HDHP | 2161 | 13.4% | 12.0% to 14.9% | no |
| PPO | 2147 | 12.9% | 11.5% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $232 | $1,400 | $1,247 | $1,631 | $1,582 | $1,719 |
| HDHP | $337 | $1,997 | $1,805 | $1,498 | $1,879 | $2,247 |
| HMO | $265 | $1,771 | $1,496 | $1,684 | $1,471 | $1,371 |
| PPO | $254 | $1,340 | $1,732 | $1,474 | $1,683 | $1,689 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1596). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 813 | 50.9% |
| 1 denial | 541 | 33.9% |
| 2+ denials | 242 | 15.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1514 | 178 | 11.8% | missing prior authorization |
| 18-29 | 1343 | 169 | 12.6% | not medically necessary |
| 30-44 | 1450 | 197 | 13.6% | out-of-network provider |
| 45-59 | 1434 | 188 | 13.1% | out-of-network provider |
| 60-74 | 1503 | 199 | 13.2% | not medically necessary |
| 75+ | 1476 | 232 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +332.2% | +308.2% | +1.44 pp |
| 2026-10 | +0.1% | -3.4% | +0.92 pp |
| 2026-11 | -24.0% | -16.5% | -1.29 pp |

## Potential duplicate services

214 groups share a member, procedure and service date (review queue, not a quality failure).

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
