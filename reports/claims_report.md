# Healthcare Data - claims pipeline report

Generated 2026-12-12 04:47 UTC. All data is synthetic - no real member, patient or plan information.

**11360 claims** in store. Billed $27,901,822, paid $15,630,973, denied 1541 overall.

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
| 2026-09 | 3394 | $8,106,978 | $6,231,768 | $4,720,075 | 13.2% |
| 2026-10 | 3710 | $8,877,301 | $6,766,499 | $4,826,017 | 14.4% |
| 2026-11 | 3052 | $7,796,178 | $5,973,427 | $4,312,216 | 13.5% |
| 2026-12 | 204 | $556,042 | $413,379 | $253,120 | 17.2% |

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
| 2026-08 | 646 | 5.7% |
| 2026-09 | 3394 | 29.9% |
| 2026-10 (largest) | 3710 | 32.7% |
| 2026-11 | 3052 | 26.9% |
| 2026-12 | 204 | 1.8% |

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
| 2026-09 | generated | 1796 | 53.6% | 12.6% |
| 2026-09 | regenerated | 1553 | 46.4% | 11.5% |
| 2026-10 | generated | 2105 | 57.3% | 14.8% |
| 2026-10 | regenerated | 1571 | 42.7% | 12.0% |
| 2026-11 | generated | 2011 | 66.3% | 14.2% |
| 2026-11 | regenerated | 1022 | 33.7% | 10.6% |
| 2026-12 | generated | 204 | 100.0% | 17.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2006 | $2,481 | $2,854,077 | 12.6% |
| J06.9 | Acute upper respiratory infection | 1955 | $2,448 | $2,639,554 | 14.4% |
| M54.5 | Low back pain | 2004 | $2,233 | $2,596,800 | 13.3% |
| Z00.00 | General adult medical exam | 1505 | $2,979 | $2,564,960 | 13.8% |
| R51 | Headache | 2000 | $2,388 | $2,556,848 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 1890 | $2,331 | $2,418,733 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2006 | 12.6% | 11.2% to 14.1% | no |
| M54.5 | 2004 | 13.3% | 11.9% to 14.8% | no |
| R51 | 2000 | 14.1% | 12.6% to 15.6% | no |
| J06.9 | 1955 | 14.4% | 12.9% to 16.0% | no |
| E11.9 | 1890 | 13.3% | 11.9% to 14.9% | no |
| Z00.00 | 1505 | 13.8% | 12.2% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 240 | 12.5% | $11,095 |
| R51 | 93000 | 233 | 12.0% | $13,397 |
| R51 | 43239 | 225 | 16.0% | $262,013 |
| M54.5 | 85025 | 223 | 13.0% | $6,811 |
| M54.5 | 43239 | 220 | 14.5% | $248,632 |
| M54.5 | 93000 | 219 | 12.3% | $12,586 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8709 | 76.7% | $21,189,296 | $13,887,813 |
| adjusted | 1110 | 9.8% | $2,714,080 | $1,743,160 |
| denied | 1541 | 13.6% | $3,998,446 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 449 | missing prior authorization | 26.3% |
| 2026-10 | 533 | missing prior authorization | 26.8% |
| 2026-11 | 412 | out-of-network provider | 24.8% |
| 2026-12 | 35 | not medically necessary | 31.4% |

## Denial reasons

- out-of-network provider (362)
- not medically necessary (358)
- missing prior authorization (353)
- timely filing exceeded (326)
- duplicate claim (142)

## Plan mix

- EPO: 2922
- HMO: 2885
- PPO: 2817
- HDHP: 2736

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2922 | 13.9% | 54.5% |
| HMO | 2885 | 13.6% | 56.0% |
| PPO | 2817 | 13.0% | 54.5% |
| HDHP | 2736 | 13.7% | 58.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2450 | 22.7% | 16.4% |
| HMO | 2493 | 22.6% | 15.6% |
| EPO | 2516 | 23.4% | 15.2% |
| HDHP | 2360 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,998,445.72 | 14.3% |
| Network discount | $5,424,987.42 | 19.4% |
| Member share | $2,847,415.50 | 10.2% |
| Plan paid | $15,630,973.00 | 56.0% |
| Total billed | $27,901,821.64 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 2885 | $149.24 | $2,644.01 | $32,438.30 |
| HDHP | 2736 | $151.37 | $2,690.00 | $32,377.01 |
| PPO | 2817 | $148.94 | $2,539.76 | $32,198.31 |
| EPO | 2922 | $146.32 | $2,528.83 | $31,447.80 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11360 claims: chi2 = 1.038, df = 3, p = 0.792. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11360 claims: chi2 = 13.443, df = 5, p = 0.0196. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.694, variance 5.819, variance-to-mean ratio 1.022. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.38 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.38 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.91 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.91 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2817 | 13.0% | 1,078,135.27 | 15.7% |
| EPO | 2922 | 13.9% | 1,076,954.31 | 16.2% |
| HMO | 2885 | 13.6% | 1,022,068.46 | 14.4% |
| HDHP | 2736 | 13.7% | 821,287.68 | 11.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 679 | 44.1% | 1,962,842.04 |
| network / coverage | 362 | 23.5% | 910,603.50 |
| clinical review | 358 | 23.2% | 880,985.32 |
| billing error | 142 | 9.2% | 244,014.86 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8709 | 8709 | 84.9% | 77.5% |
| adjusted | 1110 | 1110 | 84.6% | 78.1% |
| denied | 1541 | 1400 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 326 | $993,963 | 24.9% | $3,049 |
| missing prior authorization | 353 | $968,879 | 24.2% | $2,745 |
| out-of-network provider | 362 | $910,604 | 22.8% | $2,515 |
| not medically necessary | 358 | $880,985 | 22.0% | $2,461 |
| duplicate claim | 142 | $244,015 | 6.1% | $1,718 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 307 (328 later claims)
- Later claims denied as duplicate: 142
- Later claims still paid: 170 ($317,336 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 40 | 2.0% | $100,138 | 0.6% |
| 2 claims | 123 | 6.2% | $319,391 | 2.0% |
| 3 claims | 208 | 10.4% | $821,807 | 5.3% |
| 4+ claims | 1624 | 81.4% | $14,389,637 | 92.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3313 | 29.2% | $128,934 | 0.8% | 13.3% |
| $100-$999 | 5286 | 46.5% | $967,308 | 6.2% | 13.6% |
| $1,000-$9,999 | 1850 | 16.3% | $1,871,184 | 12.0% | 13.5% |
| $10,000+ | 911 | 8.0% | $12,663,547 | 81.0% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,360 | 11,360 | yes |
| claims: plan mix | 11,360 | 11,360 | yes |
| claims: plan performance | 11,360 | 11,360 | yes |
| claims: age bands | 11,360 | 11,360 | yes |
| claims: cost per member | 11,360 | 11,360 | yes |
| paid $: monthly view | 15,630,973.0 | 15,630,973.0 | yes |
| paid $: age bands | 15,630,984.43 | 15,630,973.0 | yes |
| denied claims: monthly view | 1,541 | 1,541 | yes |
| denied claims: reasons | 1,541 | 1,541 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6223 |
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
| HDHP | 470 | 2736 | 5.82 | $9,111 |
| HMO | 508 | 2885 | 5.68 | $7,840 |
| PPO | 504 | 2817 | 5.59 | $7,412 |
| EPO | 513 | 2922 | 5.70 | $7,077 |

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
| 27447 | 780 | $19,383,826 | $14,974,780 | 77.2% |
| 43239 | 1028 | $2,134,386 | $1,652,884 | 77.4% |
| 93000 | 1055 | $105,260 | $81,521 | 77.5% |
| 70450 | 995 | $654,040 | $506,602 | 77.5% |
| 99214 | 980 | $164,413 | $127,361 | 77.5% |
| 99213 | 992 | $119,025 | $92,274 | 77.5% |

## Paid-amount concentration

Share of total paid (11360 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 114 | 17.5% |
| top 5% | 568 | 66.1% |
| top 10% | 1136 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 362 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 358 | 43239 (13%), 99285 (11%), 99213 (11%) |
| missing prior authorization | 353 | 70450 (11%), 85025 (11%), 97110 (11%) |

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
| 27447 | 911 | $24,900 | $12,663,547 | 14.4% |
| 43239 | 1199 | $2,070 | $1,396,356 | 14.3% |
| 99285 | 1189 | $1,056 | $721,640 | 13.4% |
| 70450 | 1135 | $655 | $430,047 | 12.3% |
| 99214 | 1136 | $168 | $108,157 | 13.7% |

## Member utilization

1832 of 1995 synthetic members have 3+ claims and account for 97.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-1583 | 13 | $33,790 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 406 | not medically necessary | 101 |
| HDHP | 376 | missing prior authorization | 94 |
| HMO | 392 | not medically necessary | 92 |
| PPO | 367 | not medically necessary | 89 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2922 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2885 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2817 | 13.0% | 11.8% to 14.3% | no |
| HDHP | 2736 | 13.7% | 12.5% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,504 | $1,402 | $1,543 | $1,343 | $1,530 |
| HDHP | $323 | $1,926 | $1,931 | $1,605 | $1,694 | $1,999 |
| HMO | $267 | $1,858 | $1,781 | $1,477 | $1,646 | $1,485 |
| PPO | $247 | $1,398 | $1,655 | $1,265 | $1,710 | $1,637 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1216 | 13.2% | 11.5% to 15.3% | no |
| 43239 | 1199 | 14.3% | 12.4% to 16.4% | no |
| 99285 | 1189 | 13.4% | 11.6% to 15.4% | no |
| 80053 | 1163 | 13.5% | 11.7% to 15.6% | no |
| 99213 | 1150 | 13.7% | 11.9% to 15.8% | no |
| 85025 | 1146 | 13.5% | 11.7% to 15.6% | no |
| 99214 | 1136 | 13.7% | 11.8% to 15.9% | no |
| 70450 | 1135 | 12.3% | 10.5% to 14.4% | no |
| 97110 | 1115 | 13.7% | 11.8% to 15.9% | no |
| 27447 | 911 | 14.4% | 12.2% to 16.8% | no |

## Denial-reason mix by procedure

Among 1541 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.544, df = 36, p = 0.7679, Cramer's V = 0.0692. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1028 | 22.6% | 15.5% | $1,608 |
| 27447 | 780 | 22.8% | 15.4% | $19,198 |
| 93000 | 1055 | 22.6% | 15.4% | $77 |
| 99213 | 992 | 22.5% | 15.3% | $93 |
| 70450 | 995 | 22.5% | 15.1% | $509 |
| 97110 | 962 | 22.4% | 15.1% | $93 |
| 99285 | 1030 | 22.3% | 15.1% | $825 |
| 99214 | 980 | 22.5% | 15.1% | $130 |
| 85025 | 991 | 22.2% | 15.0% | $41 |
| 80053 | 1006 | 21.8% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1832). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 812 | 44.3% |
| 1 denial | 646 | 35.3% |
| 2+ denials | 374 | 20.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2019 | 252 | 12.5% | out-of-network provider |
| 18-29 | 1776 | 220 | 12.4% | missing prior authorization |
| 30-44 | 1852 | 238 | 12.8% | out-of-network provider |
| 45-59 | 1842 | 255 | 13.8% | out-of-network provider |
| 60-74 | 1952 | 273 | 14.0% | not medically necessary |
| 75+ | 1919 | 303 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +425.4% | +401.5% | +1.31 pp |
| 2026-10 | +9.3% | +2.2% | +1.14 pp |
| 2026-11 | -17.7% | -10.7% | -0.87 pp |

## Potential duplicate services

307 groups share a member, procedure and service date (review queue, not a quality failure).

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
