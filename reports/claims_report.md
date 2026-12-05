# Healthcare Data - claims pipeline report

Generated 2026-12-05 22:20 UTC. All data is synthetic - no real member, patient or plan information.

**9560 claims** in store. Billed $23,057,393, paid $13,028,405, denied 1281 overall.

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
| 2026-09 | 3021 | $7,106,695 | $5,451,160 | $4,144,154 | 13.3% |
| 2026-10 | 3075 | $7,166,011 | $5,449,368 | $3,900,665 | 14.3% |
| 2026-11 | 2413 | $6,134,680 | $4,714,143 | $3,425,060 | 13.2% |
| 2026-12 | 51 | $84,685 | $66,761 | $38,980 | 19.6% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.8% |
| 2026-09 | 3021 | 31.6% |
| 2026-10 (largest) | 3075 | 32.2% |
| 2026-11 | 2413 | 25.2% |
| 2026-12 | 51 | 0.5% |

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
| 2026-09 | generated | 1423 | 47.8% | 12.5% |
| 2026-09 | regenerated | 1553 | 52.2% | 11.5% |
| 2026-10 | generated | 1470 | 48.3% | 14.8% |
| 2026-10 | regenerated | 1571 | 51.7% | 12.0% |
| 2026-11 | generated | 1372 | 57.3% | 14.0% |
| 2026-11 | regenerated | 1022 | 42.7% | 10.6% |
| 2026-12 | generated | 51 | 100.0% | 19.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1665 | $2,478 | $2,362,351 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1680 | $2,349 | $2,195,781 | 14.4% |
| R51 | Headache | 1681 | $2,396 | $2,183,998 | 14.2% |
| Z00.00 | General adult medical exam | 1248 | $3,011 | $2,156,717 | 13.9% |
| M54.5 | Low back pain | 1680 | $2,167 | $2,119,008 | 13.0% |
| E11.9 | Type 2 diabetes without complications | 1606 | $2,217 | $2,010,551 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 202 | 12.9% | $11,686 |
| R51 | 93000 | 201 | 11.4% | $11,544 |
| R51 | 80053 | 199 | 12.1% | $9,280 |
| M54.5 | 85025 | 191 | 14.1% | $5,794 |
| E11.9 | 93000 | 188 | 13.3% | $10,597 |
| J06.9 | 99285 | 188 | 12.8% | $111,569 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7345 | 76.8% | $17,478,851 | $11,461,461 |
| adjusted | 933 | 9.8% | $2,418,640 | $1,566,945 |
| denied | 1282 | 13.4% | $3,159,902 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 401 | missing prior authorization | 27.2% |
| 2026-10 | 440 | missing prior authorization | 27.3% |
| 2026-11 | 319 | timely filing exceeded | 24.8% |
| 2026-12 | 10 | timely filing exceeded | 30.0% |

## Denial reasons

- missing prior authorization (303)
- out-of-network provider (296)
- not medically necessary (296)
- timely filing exceeded (281)
- duplicate claim (106)

## Plan mix

- EPO: 2447
- HMO: 2406
- PPO: 2355
- HDHP: 2352

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2447 | 13.8% | 54.6% |
| HMO | 2406 | 13.6% | 56.1% |
| PPO | 2355 | 12.9% | 55.1% |
| HDHP | 2352 | 13.3% | 59.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2052 | 22.7% | 16.3% |
| EPO | 2109 | 23.6% | 15.3% |
| HMO | 2078 | 22.7% | 15.1% |
| HDHP | 2039 | 22.1% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,159,901.72 | 13.7% |
| Network discount | $4,520,659.11 | 19.6% |
| Member share | $2,348,426.47 | 10.2% |
| Plan paid | $13,028,405.27 | 56.5% |
| Total billed | $23,057,392.57 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2352 | $149.80 | $2,671.95 | $32,653.53 |
| PPO | 2355 | $149.45 | $2,579.13 | $32,492.92 |
| HMO | 2406 | $148.52 | $2,567.90 | $31,981.44 |
| EPO | 2447 | $144.93 | $2,500.16 | $31,233.33 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9560 claims: chi2 = 1.065, df = 3, p = 0.7854. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9560 claims: chi2 = 10.214, df = 5, p = 0.0694. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1983 members with claims: mean 4.821, variance 4.884, variance-to-mean ratio 1.013. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.95 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.95 | 1.54x |
| CLM-61203-B07-000026 | 80053 | 119.68 | 77.95 | 1.54x |
| CLM-61205-B03-000009 | 80053 | 119.73 | 77.95 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.95 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2447 | 13.8% | 869,122.86 | 15.6% |
| PPO | 2355 | 12.9% | 858,303.04 | 14.8% |
| HMO | 2406 | 13.6% | 791,643.56 | 14.5% |
| HDHP | 2352 | 13.3% | 640,832.26 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 584 | 45.6% | 1,570,443.59 |
| clinical review | 296 | 23.1% | 650,817.62 |
| network / coverage | 296 | 23.1% | 755,222.25 |
| billing error | 106 | 8.3% | 183,418.26 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7345 | 7345 | 84.9% | 77.5% |
| adjusted | 933 | 933 | 84.5% | 78.1% |
| denied | 1282 | 1177 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 281 | $808,733 | 25.6% | $2,878 |
| missing prior authorization | 303 | $761,711 | 24.1% | $2,514 |
| out-of-network provider | 296 | $755,222 | 23.9% | $2,551 |
| not medically necessary | 296 | $650,818 | 20.6% | $2,199 |
| duplicate claim | 106 | $183,418 | 5.8% | $1,730 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 245 (258 later claims)
- Later claims denied as duplicate: 106
- Later claims still paid: 140 ($249,953 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 91 | 4.6% | $94,410 | 0.7% |
| 2 claims | 207 | 10.4% | $513,614 | 3.9% |
| 3 claims | 290 | 14.6% | $1,164,711 | 8.9% |
| 4+ claims | 1395 | 70.3% | $11,255,670 | 86.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2814 | 29.4% | $109,398 | 0.8% | 13.2% |
| $100-$999 | 4444 | 46.5% | $811,098 | 6.2% | 13.6% |
| $1,000-$9,999 | 1550 | 16.2% | $1,570,174 | 12.0% | 13.2% |
| $10,000+ | 752 | 7.9% | $10,537,736 | 80.9% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,560 | 9,560 | yes |
| claims: plan mix | 9,560 | 9,560 | yes |
| claims: plan performance | 9,560 | 9,560 | yes |
| claims: age bands | 9,560 | 9,560 | yes |
| claims: cost per member | 9,560 | 9,560 | yes |
| paid $: monthly view | 13,028,405.27 | 13,028,405.27 | yes |
| paid $: age bands | 13,028,394.22 | 13,028,405.27 | yes |
| denied claims: reasons | 1,282 | 1,282 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4423 |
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
| HDHP | 468 | 2352 | 5.03 | $7,963 |
| PPO | 502 | 2355 | 4.69 | $6,346 |
| HMO | 505 | 2406 | 4.76 | $6,080 |
| EPO | 508 | 2447 | 4.82 | $5,995 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 99214 | 832 | $139,856 | $108,000 | 77.2% |
| 27447 | 648 | $16,098,272 | $12,433,196 | 77.2% |
| 43239 | 865 | $1,794,087 | $1,387,548 | 77.3% |
| 99213 | 838 | $100,706 | $77,904 | 77.4% |
| 93000 | 912 | $90,607 | $70,231 | 77.5% |
| 85025 | 836 | $44,044 | $34,157 | 77.5% |

## Paid-amount concentration

Share of total paid (9560 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 96 | 17.8% |
| top 5% | 478 | 66.7% |
| top 10% | 956 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 303 | 85025 (13%), 70450 (12%), 97110 (12%) |
| not medically necessary | 296 | 43239 (14%), 93000 (11%), 99285 (11%) |
| out-of-network provider | 296 | 99285 (13%), 93000 (12%), 80053 (12%) |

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
| 27447 | 752 | $24,848 | $10,537,736 | 13.8% |
| 43239 | 1005 | $2,064 | $1,170,619 | 13.9% |
| 99285 | 1002 | $1,057 | $610,634 | 13.1% |
| 70450 | 940 | $655 | $354,742 | 13.0% |
| 99214 | 961 | $168 | $91,828 | 13.4% |

## Member utilization

1685 of 1983 synthetic members have 3+ claims and account for 95.3% of paid dollars.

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
| EPO | 338 | not medically necessary | 82 |
| HDHP | 313 | missing prior authorization | 80 |
| HMO | 328 | not medically necessary | 81 |
| PPO | 303 | missing prior authorization | 74 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2447 | 13.8% | 12.5% to 15.2% | no |
| HMO | 2406 | 13.6% | 12.3% to 15.1% | no |
| PPO | 2355 | 12.9% | 11.6% to 14.3% | no |
| HDHP | 2352 | 13.3% | 12.0% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $235 | $1,342 | $1,194 | $1,634 | $1,531 | $1,620 |
| HDHP | $322 | $1,932 | $1,847 | $1,538 | $1,843 | $2,085 |
| HMO | $274 | $1,766 | $1,477 | $1,575 | $1,482 | $1,328 |
| PPO | $252 | $1,364 | $1,654 | $1,397 | $1,665 | $1,674 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1685). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 832 | 49.4% |
| 1 denial | 568 | 33.7% |
| 2+ denials | 285 | 16.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1675 | 199 | 11.9% | missing prior authorization |
| 18-29 | 1473 | 186 | 12.6% | not medically necessary |
| 30-44 | 1579 | 210 | 13.3% | missing prior authorization |
| 45-59 | 1565 | 209 | 13.4% | out-of-network provider |
| 60-74 | 1650 | 228 | 13.8% | not medically necessary |
| 75+ | 1618 | 250 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +367.6% | +340.3% | +1.35 pp |
| 2026-10 | +1.8% | -5.9% | +1.04 pp |
| 2026-11 | -21.5% | -12.2% | -1.09 pp |

## Potential duplicate services

245 groups share a member, procedure and service date (review queue, not a quality failure).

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
