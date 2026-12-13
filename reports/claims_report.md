# Healthcare Data - claims pipeline report

Generated 2026-12-13 00:50 UTC. All data is synthetic - no real member, patient or plan information.

**11600 claims** in store. Billed $28,655,009, paid $16,023,362, denied 1574 overall.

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
| 2026-09 | 3445 | $8,285,426 | $6,360,620 | $4,823,329 | 13.1% |
| 2026-10 | 3788 | $9,193,153 | $7,001,261 | $4,978,814 | 14.5% |
| 2026-11 | 3139 | $7,996,987 | $6,117,974 | $4,432,393 | 13.5% |
| 2026-12 | 228 | $614,120 | $455,028 | $269,279 | 16.2% |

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
| 2026-08 | 646 | 5.6% |
| 2026-09 | 3445 | 29.7% |
| 2026-10 (largest) | 3788 | 32.7% |
| 2026-11 | 3139 | 27.1% |
| 2026-12 | 228 | 2.0% |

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
| 2026-09 | generated | 1847 | 54.3% | 12.4% |
| 2026-09 | regenerated | 1553 | 45.7% | 11.5% |
| 2026-10 | generated | 2183 | 58.1% | 14.9% |
| 2026-10 | regenerated | 1571 | 41.9% | 12.0% |
| 2026-11 | generated | 2098 | 67.2% | 14.2% |
| 2026-11 | regenerated | 1022 | 32.8% | 10.6% |
| 2026-12 | generated | 228 | 100.0% | 16.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2040 | $2,485 | $2,909,563 | 12.6% |
| M54.5 | Low back pain | 2055 | $2,275 | $2,719,778 | 13.3% |
| J06.9 | Acute upper respiratory infection | 2001 | $2,444 | $2,697,747 | 14.2% |
| Z00.00 | General adult medical exam | 1538 | $2,998 | $2,616,142 | 13.9% |
| R51 | Headache | 2036 | $2,399 | $2,586,175 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 1930 | $2,345 | $2,493,958 | 13.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2055 | 13.3% | 11.9% to 14.9% | no |
| I10 | 2040 | 12.6% | 11.2% to 14.1% | no |
| R51 | 2036 | 14.3% | 12.8% to 15.9% | no |
| J06.9 | 2001 | 14.2% | 12.7% to 15.8% | no |
| E11.9 | 1930 | 13.2% | 11.7% to 14.7% | no |
| Z00.00 | 1538 | 13.9% | 12.3% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 242 | 12.8% | $11,131 |
| R51 | 93000 | 236 | 11.9% | $13,616 |
| M54.5 | 43239 | 227 | 14.5% | $256,922 |
| M54.5 | 85025 | 227 | 13.2% | $6,906 |
| R51 | 43239 | 227 | 15.9% | $265,319 |
| J06.9 | 99285 | 222 | 13.1% | $134,083 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8896 | 76.7% | $21,833,287 | $14,274,717 |
| adjusted | 1130 | 9.7% | $2,722,456 | $1,748,644 |
| denied | 1574 | 13.6% | $4,099,265 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 452 | missing prior authorization | 26.3% |
| 2026-10 | 548 | missing prior authorization | 27.0% |
| 2026-11 | 425 | out-of-network provider | 24.2% |
| 2026-12 | 37 | not medically necessary | 29.7% |

## Denial reasons

- out-of-network provider (366)
- not medically necessary (364)
- missing prior authorization (363)
- timely filing exceeded (333)
- duplicate claim (148)

## Plan mix

- EPO: 2978
- HMO: 2952
- PPO: 2879
- HDHP: 2791

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2978 | 13.9% | 54.6% |
| HMO | 2952 | 13.6% | 55.8% |
| PPO | 2879 | 13.1% | 54.4% |
| HDHP | 2791 | 13.7% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2502 | 22.8% | 16.5% |
| HMO | 2551 | 22.7% | 15.6% |
| EPO | 2563 | 23.4% | 15.2% |
| HDHP | 2410 | 22.4% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,099,265.24 | 14.3% |
| Network discount | $5,598,581.81 | 19.5% |
| Member share | $2,933,799.92 | 10.2% |
| Plan paid | $16,023,361.60 | 55.9% |
| Total billed | $28,655,008.57 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2791 | $152.87 | $2,734.51 | $32,467.81 |
| PPO | 2879 | $148.94 | $2,539.26 | $32,420.74 |
| HMO | 2952 | $148.72 | $2,628.62 | $32,402.62 |
| EPO | 2978 | $146.53 | $2,528.81 | $31,394.90 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11600 claims: chi2 = 0.91, df = 3, p = 0.8231. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11600 claims: chi2 = 13.258, df = 5, p = 0.0211. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.815, variance 5.974, variance-to-mean ratio 1.027. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| PPO | 2879 | 13.1% | 1,106,043.03 | 15.7% |
| EPO | 2978 | 13.9% | 1,083,772.05 | 15.9% |
| HMO | 2952 | 13.6% | 1,052,440.82 | 14.5% |
| HDHP | 2791 | 13.7% | 857,009.34 | 11.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 696 | 44.2% | 2,028,451.77 |
| network / coverage | 366 | 23.2% | 939,696.71 |
| clinical review | 364 | 23.1% | 882,907.79 |
| billing error | 148 | 9.4% | 248,208.97 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8896 | 8896 | 84.9% | 77.5% |
| adjusted | 1130 | 1130 | 84.6% | 78.1% |
| denied | 1574 | 1427 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 333 | $1,054,163 | 25.7% | $3,166 |
| missing prior authorization | 363 | $974,289 | 23.8% | $2,684 |
| out-of-network provider | 366 | $939,697 | 22.9% | $2,567 |
| not medically necessary | 364 | $882,908 | 21.5% | $2,426 |
| duplicate claim | 148 | $248,209 | 6.0% | $1,677 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 315 (336 later claims)
- Later claims denied as duplicate: 148
- Later claims still paid: 172 ($317,818 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 38 | 1.9% | $79,218 | 0.5% |
| 2 claims | 105 | 5.3% | $332,229 | 2.1% |
| 3 claims | 204 | 10.2% | $729,141 | 4.5% |
| 4+ claims | 1648 | 82.6% | $14,882,774 | 92.9% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3386 | 29.2% | $131,524 | 0.8% | 13.4% |
| $100-$999 | 5382 | 46.4% | $983,412 | 6.1% | 13.6% |
| $1,000-$9,999 | 1897 | 16.4% | $1,919,170 | 12.0% | 13.4% |
| $10,000+ | 935 | 8.1% | $12,989,256 | 81.1% | 14.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,600 | 11,600 | yes |
| claims: plan mix | 11,600 | 11,600 | yes |
| claims: plan performance | 11,600 | 11,600 | yes |
| claims: age bands | 11,600 | 11,600 | yes |
| claims: cost per member | 11,600 | 11,600 | yes |
| paid $: monthly view | 16,023,361.6 | 16,023,361.6 | yes |
| paid $: age bands | 16,023,360.6 | 16,023,361.6 | yes |
| denied claims: monthly view | 1,574 | 1,574 | yes |
| denied claims: reasons | 1,574 | 1,574 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6463 |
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
| HDHP | 470 | 2791 | 5.94 | $9,405 |
| HMO | 508 | 2952 | 5.81 | $7,947 |
| PPO | 504 | 2879 | 5.71 | $7,619 |
| EPO | 513 | 2978 | 5.81 | $7,263 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 7 | 4 | 57.1% |
| MBR-0093 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 801 | $19,935,420 | $15,373,633 | 77.1% |
| 93000 | 1071 | $106,832 | $82,680 | 77.4% |
| 70450 | 1011 | $664,496 | $514,448 | 77.4% |
| 99214 | 999 | $167,507 | $129,686 | 77.4% |
| 99213 | 1010 | $121,121 | $93,862 | 77.5% |
| 43239 | 1054 | $2,185,065 | $1,694,708 | 77.6% |

## Paid-amount concentration

Share of total paid (11600 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 116 | 17.4% |
| top 5% | 580 | 65.9% |
| top 10% | 1160 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 366 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 364 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 363 | 85025 (12%), 70450 (11%), 97110 (11%) |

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
| 27447 | 935 | $24,944 | $12,989,256 | 14.3% |
| 43239 | 1228 | $2,067 | $1,431,143 | 14.2% |
| 99285 | 1217 | $1,057 | $738,929 | 13.4% |
| 70450 | 1155 | $655 | $436,795 | 12.5% |
| 99214 | 1156 | $168 | $110,173 | 13.6% |

## Member utilization

1852 of 1995 synthetic members have 3+ claims and account for 97.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 415 | not medically necessary | 102 |
| HDHP | 381 | missing prior authorization | 94 |
| HMO | 401 | not medically necessary | 94 |
| PPO | 377 | not medically necessary | 91 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2978 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2952 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2879 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2791 | 13.7% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $246 | $1,575 | $1,378 | $1,582 | $1,321 | $1,528 |
| HDHP | $332 | $1,957 | $1,916 | $1,709 | $1,712 | $1,977 |
| HMO | $268 | $1,825 | $1,762 | $1,481 | $1,653 | $1,453 |
| PPO | $245 | $1,413 | $1,660 | $1,317 | $1,679 | $1,644 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1236 | 13.4% | 11.6% to 15.4% | no |
| 43239 | 1228 | 14.2% | 12.3% to 16.2% | no |
| 99285 | 1217 | 13.4% | 11.6% to 15.4% | no |
| 80053 | 1182 | 13.5% | 11.6% to 15.5% | no |
| 85025 | 1176 | 13.7% | 11.8% to 15.8% | no |
| 99213 | 1171 | 13.8% | 11.9% to 15.8% | no |
| 99214 | 1156 | 13.6% | 11.7% to 15.7% | no |
| 70450 | 1155 | 12.5% | 10.7% to 14.5% | no |
| 97110 | 1144 | 13.6% | 11.8% to 15.8% | no |
| 27447 | 935 | 14.3% | 12.2% to 16.7% | no |

## Denial-reason mix by procedure

Among 1574 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.76, df = 36, p = 0.7159, Cramer's V = 0.0699. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1054 | 22.4% | 15.6% | $1,608 |
| 27447 | 801 | 22.9% | 15.5% | $19,193 |
| 99213 | 1010 | 22.5% | 15.4% | $93 |
| 93000 | 1071 | 22.6% | 15.3% | $77 |
| 97110 | 988 | 22.3% | 15.2% | $93 |
| 99285 | 1054 | 22.4% | 15.1% | $826 |
| 70450 | 1011 | 22.6% | 15.1% | $509 |
| 99214 | 999 | 22.6% | 15.0% | $130 |
| 85025 | 1015 | 22.2% | 15.0% | $41 |
| 80053 | 1023 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1852). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 814 | 44.0% |
| 1 denial | 649 | 35.0% |
| 2+ denials | 389 | 21.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2068 | 261 | 12.6% | out-of-network provider |
| 18-29 | 1810 | 222 | 12.3% | not medically necessary |
| 30-44 | 1885 | 244 | 12.9% | out-of-network provider |
| 45-59 | 1889 | 262 | 13.9% | out-of-network provider |
| 60-74 | 1989 | 276 | 13.9% | not medically necessary |
| 75+ | 1959 | 309 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +433.3% | +412.5% | +1.20 pp |
| 2026-10 | +10.0% | +3.2% | +1.35 pp |
| 2026-11 | -17.1% | -11.0% | -0.93 pp |

## Potential duplicate services

315 groups share a member, procedure and service date (review queue, not a quality failure).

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
