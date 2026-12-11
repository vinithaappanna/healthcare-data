# Healthcare Data - claims pipeline report

Generated 2026-12-11 08:39 UTC. All data is synthetic - no real member, patient or plan information.

**11120 claims** in store. Billed $27,165,494, paid $15,306,884, denied 1509 overall.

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
| 2026-09 | 3349 | $8,027,832 | $6,166,352 | $4,665,328 | 13.4% |
| 2026-10 | 3635 | $8,671,593 | $6,608,460 | $4,734,660 | 14.4% |
| 2026-11 | 2960 | $7,448,207 | $5,712,345 | $4,187,887 | 13.5% |
| 2026-12 | 176 | $452,540 | $350,435 | $199,463 | 16.5% |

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
| 2026-09 | 3349 | 30.1% |
| 2026-10 (largest) | 3635 | 32.7% |
| 2026-11 | 2960 | 26.6% |
| 2026-12 | 176 | 1.6% |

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
| 2026-09 | generated | 1751 | 53.0% | 12.8% |
| 2026-09 | regenerated | 1553 | 47.0% | 11.5% |
| 2026-10 | generated | 2030 | 56.4% | 14.8% |
| 2026-10 | regenerated | 1571 | 43.6% | 12.0% |
| 2026-11 | generated | 1919 | 65.2% | 14.2% |
| 2026-11 | regenerated | 1022 | 34.8% | 10.6% |
| 2026-12 | generated | 176 | 100.0% | 16.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1960 | $2,475 | $2,791,496 | 12.6% |
| J06.9 | Acute upper respiratory infection | 1922 | $2,444 | $2,615,932 | 14.3% |
| M54.5 | Low back pain | 1967 | $2,232 | $2,546,831 | 13.4% |
| R51 | Headache | 1951 | $2,354 | $2,497,611 | 13.8% |
| Z00.00 | General adult medical exam | 1460 | $2,972 | $2,484,169 | 14.0% |
| E11.9 | Type 2 diabetes without complications | 1860 | $2,310 | $2,370,845 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 1967 | 13.4% | 12.0% to 15.0% | no |
| I10 | 1960 | 12.6% | 11.2% to 14.1% | no |
| R51 | 1951 | 13.8% | 12.4% to 15.4% | no |
| J06.9 | 1922 | 14.3% | 12.8% to 15.9% | no |
| E11.9 | 1860 | 13.4% | 11.9% to 15.0% | no |
| Z00.00 | 1460 | 14.0% | 12.3% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 235 | 12.8% | $10,821 |
| R51 | 93000 | 228 | 12.3% | $13,061 |
| R51 | 43239 | 222 | 16.2% | $257,202 |
| M54.5 | 85025 | 219 | 13.2% | $6,673 |
| M54.5 | 43239 | 216 | 14.8% | $243,635 |
| J06.9 | 99285 | 215 | 13.0% | $128,988 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8525 | 76.7% | $20,737,073 | $13,594,957 |
| adjusted | 1086 | 9.8% | $2,665,442 | $1,711,927 |
| denied | 1509 | 13.6% | $3,762,979 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 447 | missing prior authorization | 26.4% |
| 2026-10 | 522 | missing prior authorization | 26.8% |
| 2026-11 | 399 | out-of-network provider | 24.6% |
| 2026-12 | 29 | not medically necessary | 27.6% |

## Denial reasons

- out-of-network provider (355)
- not medically necessary (349)
- missing prior authorization (347)
- timely filing exceeded (322)
- duplicate claim (136)

## Plan mix

- EPO: 2855
- HMO: 2829
- PPO: 2742
- HDHP: 2694

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2855 | 13.9% | 54.8% |
| HMO | 2829 | 13.6% | 56.3% |
| PPO | 2742 | 13.1% | 55.0% |
| HDHP | 2694 | 13.6% | 59.0% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2383 | 22.6% | 16.3% |
| HMO | 2444 | 22.6% | 15.6% |
| EPO | 2457 | 23.5% | 15.2% |
| HDHP | 2327 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,762,978.84 | 13.9% |
| Network discount | $5,309,914.55 | 19.6% |
| Member share | $2,785,716.15 | 10.2% |
| Plan paid | $15,306,884.09 | 56.4% |
| Total billed | $27,165,493.63 | 100.0% |

Unreconciled difference: $-0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2694 | $150.98 | $2,685.04 | $32,464.30 |
| HMO | 2829 | $149.63 | $2,629.32 | $32,382.72 |
| PPO | 2742 | $148.94 | $2,538.34 | $32,195.62 |
| EPO | 2855 | $146.08 | $2,528.62 | $31,416.63 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11120 claims: chi2 = 0.877, df = 3, p = 0.831. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11120 claims: chi2 = 14.048, df = 5, p = 0.0153. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1994 members with claims: mean 5.577, variance 5.729, variance-to-mean ratio 1.027. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.66 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.79 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.79 | 1.52x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.79 | 1.52x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 78.79 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2855 | 13.9% | 1,013,976.16 | 15.6% |
| PPO | 2742 | 13.1% | 998,636.41 | 15.1% |
| HMO | 2829 | 13.6% | 957,918.73 | 13.8% |
| HDHP | 2694 | 13.6% | 792,447.54 | 11.1% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 669 | 44.3% | 1,878,405.87 |
| network / coverage | 355 | 23.5% | 854,743.29 |
| clinical review | 349 | 23.1% | 806,611.51 |
| billing error | 136 | 9.0% | 223,218.17 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8525 | 8525 | 84.9% | 77.5% |
| adjusted | 1086 | 1086 | 84.7% | 78.0% |
| denied | 1509 | 1374 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 322 | $942,680 | 25.1% | $2,928 |
| missing prior authorization | 347 | $935,726 | 24.9% | $2,697 |
| out-of-network provider | 355 | $854,743 | 22.7% | $2,408 |
| not medically necessary | 349 | $806,612 | 21.4% | $2,311 |
| duplicate claim | 136 | $223,218 | 5.9% | $1,641 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 300 (321 later claims)
- Later claims denied as duplicate: 136
- Later claims still paid: 169 ($316,865 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 43 | 2.2% | $77,854 | 0.5% |
| 2 claims | 130 | 6.5% | $342,868 | 2.2% |
| 3 claims | 231 | 11.6% | $871,944 | 5.7% |
| 4+ claims | 1590 | 79.7% | $14,014,218 | 91.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3242 | 29.1% | $125,799 | 0.8% | 13.5% |
| $100-$999 | 5175 | 46.5% | $943,428 | 6.2% | 13.6% |
| $1,000-$9,999 | 1817 | 16.3% | $1,836,241 | 12.0% | 13.5% |
| $10,000+ | 886 | 8.0% | $12,401,416 | 81.0% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,120 | 11,120 | yes |
| claims: plan mix | 11,120 | 11,120 | yes |
| claims: plan performance | 11,120 | 11,120 | yes |
| claims: age bands | 11,120 | 11,120 | yes |
| claims: cost per member | 11,120 | 11,120 | yes |
| paid $: monthly view | 15,306,884.09 | 15,306,884.09 | yes |
| paid $: age bands | 15,306,884.59 | 15,306,884.09 | yes |
| denied claims: reasons | 1,509 | 1,509 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5983 |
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
| HDHP | 470 | 2694 | 5.73 | $8,951 |
| HMO | 508 | 2829 | 5.57 | $7,676 |
| PPO | 503 | 2742 | 5.45 | $7,258 |
| EPO | 513 | 2855 | 5.57 | $6,919 |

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
| 27447 | 764 | $18,974,275 | $14,660,642 | 77.3% |
| 43239 | 1010 | $2,095,757 | $1,622,515 | 77.4% |
| 93000 | 1036 | $103,503 | $80,147 | 77.4% |
| 99214 | 959 | $160,915 | $124,614 | 77.4% |
| 70450 | 964 | $632,574 | $489,944 | 77.5% |
| 99213 | 971 | $116,400 | $90,162 | 77.5% |

## Paid-amount concentration

Share of total paid (11120 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 112 | 17.6% |
| top 5% | 556 | 66.1% |
| top 10% | 1112 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 355 | 99285 (13%), 93000 (12%), 80053 (12%) |
| not medically necessary | 349 | 43239 (13%), 99285 (12%), 99213 (11%) |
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
| 27447 | 886 | $24,884 | $12,401,416 | 13.8% |
| 43239 | 1180 | $2,070 | $1,370,317 | 14.4% |
| 99285 | 1168 | $1,056 | $709,273 | 13.4% |
| 70450 | 1102 | $653 | $415,221 | 12.5% |
| 99214 | 1112 | $168 | $105,855 | 13.8% |

## Member utilization

1821 of 1994 synthetic members have 3+ claims and account for 97.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 13 | $48,128 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 398 | not medically necessary | 97 |
| HDHP | 367 | missing prior authorization | 91 |
| HMO | 385 | not medically necessary | 90 |
| PPO | 359 | not medically necessary | 86 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2855 | 13.9% | 12.7% to 15.3% | no |
| HMO | 2829 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2742 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2694 | 13.6% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $246 | $1,436 | $1,384 | $1,567 | $1,373 | $1,556 |
| HDHP | $321 | $1,902 | $1,959 | $1,615 | $1,688 | $1,973 |
| HMO | $265 | $1,880 | $1,784 | $1,494 | $1,579 | $1,506 |
| PPO | $251 | $1,334 | $1,687 | $1,274 | $1,748 | $1,642 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative. 
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1196 | 13.4% | 11.6% to 15.4% | no |
| 43239 | 1180 | 14.4% | 12.5% to 16.5% | no |
| 99285 | 1168 | 13.4% | 11.5% to 15.4% | no |
| 80053 | 1137 | 13.5% | 11.7% to 15.7% | no |
| 85025 | 1124 | 13.6% | 11.7% to 15.7% | no |
| 99213 | 1123 | 13.5% | 11.7% to 15.7% | no |
| 99214 | 1112 | 13.8% | 11.9% to 15.9% | no |
| 70450 | 1102 | 12.5% | 10.7% to 14.6% | no |
| 97110 | 1092 | 13.8% | 11.9% to 16.0% | no |
| 27447 | 886 | 13.8% | 11.7% to 16.2% | no |

## Denial-reason mix by procedure

Among 1509 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.665, df = 36, p = 0.6749, Cramer's V = 0.0724. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1010 | 22.6% | 15.5% | $1,606 |
| 27447 | 764 | 22.7% | 15.4% | $19,189 |
| 93000 | 1036 | 22.6% | 15.3% | $77 |
| 99213 | 971 | 22.5% | 15.3% | $93 |
| 70450 | 964 | 22.6% | 15.2% | $508 |
| 97110 | 941 | 22.3% | 15.1% | $94 |
| 99285 | 1012 | 22.4% | 15.1% | $826 |
| 99214 | 959 | 22.6% | 15.0% | $130 |
| 85025 | 971 | 22.3% | 15.0% | $41 |
| 80053 | 983 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1821). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 820 | 45.0% |
| 1 denial | 637 | 35.0% |
| 2+ denials | 364 | 20.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1970 | 245 | 12.4% | out-of-network provider |
| 18-29 | 1743 | 214 | 12.3% | out-of-network provider |
| 30-44 | 1819 | 236 | 13.0% | out-of-network provider |
| 45-59 | 1803 | 250 | 13.9% | out-of-network provider |
| 60-74 | 1901 | 265 | 13.9% | not medically necessary |
| 75+ | 1884 | 299 | 15.9% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +418.4% | +395.7% | +1.43 pp |
| 2026-10 | +8.5% | +1.5% | +1.01 pp |
| 2026-11 | -18.6% | -11.6% | -0.88 pp |

## Potential duplicate services

300 groups share a member, procedure and service date (review queue, not a quality failure).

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
