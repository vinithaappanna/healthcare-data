# Healthcare Data - claims pipeline report

Generated 2026-12-11 13:42 UTC. All data is synthetic - no real member, patient or plan information.

**11180 claims** in store. Billed $27,309,747, paid $15,369,788, denied 1514 overall.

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
| 2026-09 | 3359 | $8,032,496 | $6,169,913 | $4,668,184 | 13.3% |
| 2026-10 | 3658 | $8,681,012 | $6,615,736 | $4,741,009 | 14.3% |
| 2026-11 | 2982 | $7,557,795 | $5,797,985 | $4,225,457 | 13.5% |
| 2026-12 | 181 | $473,122 | $368,636 | $215,591 | 16.0% |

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
| 2026-08 | 646 | 5.8% |
| 2026-09 | 3359 | 30.0% |
| 2026-10 (largest) | 3658 | 32.7% |
| 2026-11 | 2982 | 26.7% |
| 2026-12 | 181 | 1.6% |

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
| 2026-09 | generated | 1761 | 53.1% | 12.7% |
| 2026-09 | regenerated | 1553 | 46.9% | 11.5% |
| 2026-10 | generated | 2053 | 56.6% | 14.7% |
| 2026-10 | regenerated | 1571 | 43.4% | 12.0% |
| 2026-11 | generated | 1941 | 65.5% | 14.2% |
| 2026-11 | regenerated | 1022 | 34.5% | 10.6% |
| 2026-12 | generated | 181 | 100.0% | 16.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1973 | $2,484 | $2,807,481 | 12.6% |
| J06.9 | Acute upper respiratory infection | 1931 | $2,434 | $2,618,386 | 14.2% |
| M54.5 | Low back pain | 1978 | $2,230 | $2,563,387 | 13.4% |
| Z00.00 | General adult medical exam | 1470 | $2,994 | $2,507,632 | 14.0% |
| R51 | Headache | 1956 | $2,350 | $2,499,559 | 13.8% |
| E11.9 | Type 2 diabetes without complications | 1872 | $2,297 | $2,373,343 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 1978 | 13.4% | 12.0% to 15.0% | no |
| I10 | 1973 | 12.6% | 11.2% to 14.1% | no |
| R51 | 1956 | 13.8% | 12.3% to 15.4% | no |
| J06.9 | 1931 | 14.2% | 12.8% to 15.9% | no |
| E11.9 | 1872 | 13.4% | 11.9% to 15.0% | no |
| Z00.00 | 1470 | 14.0% | 12.3% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 236 | 12.7% | $10,880 |
| R51 | 93000 | 229 | 12.2% | $13,133 |
| R51 | 43239 | 223 | 16.1% | $258,869 |
| M54.5 | 85025 | 220 | 13.2% | $6,710 |
| M54.5 | 93000 | 218 | 12.4% | $12,533 |
| M54.5 | 43239 | 216 | 14.8% | $243,635 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8573 | 76.7% | $20,829,384 | $13,656,815 |
| adjusted | 1093 | 9.8% | $2,667,064 | $1,712,973 |
| denied | 1514 | 13.5% | $3,813,300 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 447 | missing prior authorization | 26.4% |
| 2026-10 | 524 | missing prior authorization | 26.7% |
| 2026-11 | 402 | out-of-network provider | 24.4% |
| 2026-12 | 29 | not medically necessary | 27.6% |

## Denial reasons

- out-of-network provider (355)
- not medically necessary (350)
- missing prior authorization (347)
- timely filing exceeded (325)
- duplicate claim (137)

## Plan mix

- EPO: 2872
- HMO: 2842
- PPO: 2764
- HDHP: 2702

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2872 | 13.9% | 54.6% |
| HMO | 2842 | 13.6% | 56.4% |
| PPO | 2764 | 13.1% | 55.1% |
| HDHP | 2702 | 13.7% | 58.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2403 | 22.6% | 16.3% |
| HMO | 2457 | 22.6% | 15.6% |
| EPO | 2473 | 23.4% | 15.2% |
| HDHP | 2333 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,813,299.59 | 14.0% |
| Network discount | $5,330,087.97 | 19.5% |
| Member share | $2,796,571.97 | 10.2% |
| Plan paid | $15,369,787.88 | 56.3% |
| Total billed | $27,309,747.41 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2702 | $151.12 | $2,686.91 | $32,453.85 |
| HMO | 2842 | $149.49 | $2,629.99 | $32,406.50 |
| PPO | 2764 | $148.73 | $2,536.46 | $32,193.25 |
| EPO | 2872 | $146.06 | $2,528.76 | $31,400.57 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11180 claims: chi2 = 0.879, df = 3, p = 0.8305. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11180 claims: chi2 = 13.66, df = 5, p = 0.0179. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1994 members with claims: mean 5.607, variance 5.756, variance-to-mean ratio 1.027. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.66 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.88 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.88 | 1.52x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.88 | 1.52x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.66 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2872 | 13.9% | 1,037,694.55 | 15.9% |
| PPO | 2764 | 13.1% | 998,922.71 | 15.0% |
| HMO | 2842 | 13.6% | 957,918.73 | 13.8% |
| HDHP | 2702 | 13.7% | 818,763.60 | 11.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 672 | 44.4% | 1,928,440.32 |
| network / coverage | 355 | 23.4% | 854,743.29 |
| clinical review | 350 | 23.1% | 806,755.02 |
| billing error | 137 | 9.0% | 223,360.96 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8573 | 8573 | 84.9% | 77.5% |
| adjusted | 1093 | 1093 | 84.6% | 78.0% |
| denied | 1514 | 1378 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 325 | $992,714 | 26.0% | $3,054 |
| missing prior authorization | 347 | $935,726 | 24.5% | $2,697 |
| out-of-network provider | 355 | $854,743 | 22.4% | $2,408 |
| not medically necessary | 350 | $806,755 | 21.2% | $2,305 |
| duplicate claim | 137 | $223,361 | 5.9% | $1,630 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 301 (322 later claims)
- Later claims denied as duplicate: 137
- Later claims still paid: 169 ($316,865 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 42 | 2.1% | $77,454 | 0.5% |
| 2 claims | 129 | 6.5% | $343,113 | 2.2% |
| 3 claims | 226 | 11.3% | $870,660 | 5.7% |
| 4+ claims | 1597 | 80.1% | $14,078,560 | 91.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3260 | 29.2% | $126,721 | 0.8% | 13.4% |
| $100-$999 | 5206 | 46.6% | $947,898 | 6.2% | 13.6% |
| $1,000-$9,999 | 1823 | 16.3% | $1,843,769 | 12.0% | 13.5% |
| $10,000+ | 891 | 8.0% | $12,451,399 | 81.0% | 13.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,180 | 11,180 | yes |
| claims: plan mix | 11,180 | 11,180 | yes |
| claims: plan performance | 11,180 | 11,180 | yes |
| claims: age bands | 11,180 | 11,180 | yes |
| claims: cost per member | 11,180 | 11,180 | yes |
| paid $: monthly view | 15,369,787.88 | 15,369,787.88 | yes |
| paid $: age bands | 15,369,792.35 | 15,369,787.88 | yes |
| denied claims: monthly view | 1,514 | 1,514 | yes |
| denied claims: reasons | 1,514 | 1,514 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6043 |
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
| HDHP | 470 | 2702 | 5.75 | $8,954 |
| HMO | 508 | 2842 | 5.59 | $7,729 |
| PPO | 503 | 2764 | 5.50 | $7,292 |
| EPO | 513 | 2872 | 5.60 | $6,954 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 8 | 4 | 50.0% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 767 | $19,048,721 | $14,719,388 | 77.3% |
| 43239 | 1014 | $2,104,713 | $1,628,841 | 77.4% |
| 99214 | 967 | $162,199 | $125,585 | 77.4% |
| 93000 | 1044 | $104,284 | $80,765 | 77.5% |
| 70450 | 968 | $635,114 | $491,979 | 77.5% |
| 99213 | 980 | $117,512 | $91,040 | 77.5% |

## Paid-amount concentration

Share of total paid (11180 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 112 | 17.5% |
| top 5% | 559 | 66.2% |
| top 10% | 1118 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 355 | 99285 (13%), 93000 (12%), 80053 (12%) |
| not medically necessary | 350 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 347 | 70450 (12%), 85025 (12%), 97110 (11%) |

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
| 27447 | 891 | $24,884 | $12,451,399 | 13.9% |
| 43239 | 1184 | $2,070 | $1,375,816 | 14.4% |
| 99285 | 1171 | $1,056 | $711,907 | 13.3% |
| 70450 | 1106 | $653 | $417,066 | 12.5% |
| 99214 | 1122 | $168 | $106,640 | 13.8% |

## Member utilization

1823 of 1994 synthetic members have 3+ claims and account for 97.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 399 | not medically necessary | 97 |
| HDHP | 369 | missing prior authorization | 91 |
| HMO | 385 | not medically necessary | 90 |
| PPO | 361 | not medically necessary | 87 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2872 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2842 | 13.6% | 12.3% to 14.8% | no |
| PPO | 2764 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2702 | 13.7% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $246 | $1,433 | $1,415 | $1,557 | $1,357 | $1,549 |
| HDHP | $321 | $1,897 | $1,956 | $1,615 | $1,676 | $1,964 |
| HMO | $267 | $1,876 | $1,780 | $1,492 | $1,614 | $1,501 |
| PPO | $248 | $1,328 | $1,673 | $1,293 | $1,740 | $1,633 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1204 | 13.3% | 11.5% to 15.3% | no |
| 43239 | 1184 | 14.4% | 12.5% to 16.5% | no |
| 99285 | 1171 | 13.3% | 11.5% to 15.4% | no |
| 80053 | 1144 | 13.5% | 11.6% to 15.6% | no |
| 99213 | 1133 | 13.5% | 11.6% to 15.6% | no |
| 85025 | 1128 | 13.6% | 11.7% to 15.7% | no |
| 99214 | 1122 | 13.8% | 11.9% to 16.0% | no |
| 70450 | 1106 | 12.5% | 10.7% to 14.6% | no |
| 97110 | 1097 | 13.8% | 11.8% to 15.9% | no |
| 27447 | 891 | 13.9% | 11.8% to 16.3% | no |

## Denial-reason mix by procedure

Among 1514 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.319, df = 36, p = 0.5968, Cramer's V = 0.0742. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1014 | 22.6% | 15.5% | $1,606 |
| 27447 | 767 | 22.7% | 15.4% | $19,191 |
| 93000 | 1044 | 22.6% | 15.3% | $77 |
| 99213 | 980 | 22.5% | 15.3% | $93 |
| 70450 | 968 | 22.5% | 15.2% | $508 |
| 97110 | 946 | 22.4% | 15.2% | $94 |
| 99285 | 1015 | 22.3% | 15.1% | $826 |
| 99214 | 967 | 22.6% | 15.1% | $130 |
| 85025 | 975 | 22.3% | 14.9% | $41 |
| 80053 | 990 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1823). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 818 | 44.9% |
| 1 denial | 640 | 35.1% |
| 2+ denials | 365 | 20.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1984 | 247 | 12.4% | out-of-network provider |
| 18-29 | 1748 | 214 | 12.2% | out-of-network provider |
| 30-44 | 1826 | 236 | 12.9% | out-of-network provider |
| 45-59 | 1810 | 250 | 13.8% | out-of-network provider |
| 60-74 | 1917 | 268 | 14.0% | not medically necessary |
| 75+ | 1895 | 299 | 15.8% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +420.0% | +396.0% | +1.39 pp |
| 2026-10 | +8.9% | +1.6% | +1.01 pp |
| 2026-11 | -18.5% | -10.9% | -0.84 pp |

## Potential duplicate services

301 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
