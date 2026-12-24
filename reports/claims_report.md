# Healthcare Data - claims pipeline report

Generated 2026-12-24 02:31 UTC. All data is synthetic - no real member, patient or plan information.

**14780 claims** in store. Billed $37,103,907, paid $20,725,409, denied 2014 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-23). Do not compare that total with a full month.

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
| 2026-09 | 3859 | $9,286,542 | $7,147,657 | $5,385,746 | 13.3% |
| 2026-10 | 4868 | $12,014,686 | $9,129,322 | $6,527,864 | 14.6% |
| 2026-11 | 4175 | $11,077,985 | $8,458,413 | $6,208,516 | 13.4% |
| 2026-12 | 878 | $2,159,372 | $1,607,975 | $1,083,737 | 13.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment. Claims with invalid service dates are counted separately and included in the share denominator.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.3% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.3% | 22 / 30 |
| 2026-07 | 47 | 0.3% | 24 / 31 |
| 2026-08 | 646 | 4.4% | 29 / 31 |
| 2026-09 | 3859 | 26.1% | 30 / 30 |
| 2026-10 (largest) | 4868 | 32.9% | 31 / 31 |
| 2026-11 | 4175 | 28.2% | 30 / 30 |
| 2026-12 | 878 | 5.9% | 23 / 31 |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

Excluded claims: 0 with invalid service dates, 117 tagged based on denial outcome, and 17 in months below the volume floor.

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
| 2026-09 | generated | 2261 | 59.3% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.7% | 11.5% |
| 2026-10 | generated | 3263 | 67.5% | 15.0% |
| 2026-10 | regenerated | 1571 | 32.5% | 12.0% |
| 2026-11 | generated | 3134 | 75.4% | 13.8% |
| 2026-11 | regenerated | 1022 | 24.6% | 10.6% |
| 2026-12 | generated | 878 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2616 | $2,552 | $3,822,400 | 13.2% |
| M54.5 | Low back pain | 2614 | $2,370 | $3,571,296 | 13.4% |
| Z00.00 | General adult medical exam | 1990 | $3,122 | $3,517,953 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2554 | $2,435 | $3,440,571 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2486 | $2,389 | $3,291,702 | 13.2% |
| R51 | Headache | 2520 | $2,327 | $3,081,486 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2616 | 13.2% | 11.9% to 14.5% | no |
| M54.5 | 2614 | 13.4% | 12.2% to 14.8% | no |
| J06.9 | 2554 | 14.1% | 12.8% to 15.5% | no |
| R51 | 2520 | 14.0% | 12.7% to 15.4% | no |
| E11.9 | 2486 | 13.2% | 11.9% to 14.5% | no |
| Z00.00 | 1990 | 14.0% | 12.6% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 296 | 12.2% | $17,158 |
| R51 | 43239 | 291 | 15.5% | $342,995 |
| I10 | 93000 | 281 | 14.9% | $15,971 |
| M54.5 | 80053 | 281 | 13.5% | $12,337 |
| R51 | 80053 | 280 | 11.4% | $13,229 |
| M54.5 | 93000 | 279 | 12.2% | $16,140 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11346 | 76.8% | $28,181,544 | $18,453,556 |
| adjusted | 1420 | 9.6% | $3,496,929 | $2,271,853 |
| denied | 2014 | 13.6% | $5,425,434 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 512 | missing prior authorization | 26.0% |
| 2026-10 | 712 | missing prior authorization | 24.7% |
| 2026-11 | 560 | timely filing exceeded | 23.8% |
| 2026-12 | 118 | not medically necessary | 28.0% |

## Denial reasons

- not medically necessary (471)
- out-of-network provider (468)
- missing prior authorization (449)
- timely filing exceeded (421)
- duplicate claim (205)

## Plan mix

- EPO: 3788
- HMO: 3774
- PPO: 3651
- HDHP: 3567

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3788 | 13.8% | 53.3% |
| HMO | 3774 | 13.7% | 56.0% |
| PPO | 3651 | 13.5% | 55.6% |
| HDHP | 3567 | 13.5% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3158 | 22.4% | 16.2% |
| HMO | 3256 | 22.9% | 15.5% |
| EPO | 3267 | 23.2% | 15.4% |
| HDHP | 3085 | 22.3% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,425,433.63 | 14.6% |
| Network discount | $7,180,001.62 | 19.4% |
| Member share | $3,773,062.65 | 10.2% |
| Plan paid | $20,725,408.75 | 55.9% |
| Total billed | $37,103,906.65 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3651 | $148.91 | $2,604.57 | $32,577.41 |
| HMO | 3774 | $148.62 | $2,646.45 | $32,448.27 |
| HDHP | 3567 | $152.88 | $2,708.89 | $32,249.82 |
| EPO | 3788 | $147.18 | $2,588.02 | $32,112.66 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14780 claims: chi2 = 0.17, df = 3, p = 0.9823. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14780 claims: chi2 = 9.046, df = 5, p = 0.1073. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.394, variance 7.605, variance-to-mean ratio 1.029. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.33 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.33 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.33 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.33 | 1.52x |
| CLM-61117-B05-000050 | 85025 | 79.30 | 52.33 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3788 | 13.8% | 1,656,865.52 | 18.0% |
| PPO | 3651 | 13.5% | 1,335,126.62 | 14.5% |
| HMO | 3774 | 13.7% | 1,313,165.33 | 14.0% |
| HDHP | 3567 | 13.5% | 1,120,276.16 | 12.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 870 | 43.2% | 2,569,847.17 |
| clinical review | 471 | 23.4% | 1,132,849.47 |
| network / coverage | 468 | 23.2% | 1,293,648.13 |
| billing error | 205 | 10.2% | 429,088.86 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11346 | 11346 | 84.9% | 77.5% |
| adjusted | 1420 | 1420 | 84.7% | 78.0% |
| denied | 2014 | 1810 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 468 | $1,293,648 | 23.8% | $2,764 |
| missing prior authorization | 449 | $1,291,008 | 23.8% | $2,875 |
| timely filing exceeded | 421 | $1,278,839 | 23.6% | $3,038 |
| not medically necessary | 471 | $1,132,849 | 20.9% | $2,405 |
| duplicate claim | 205 | $429,089 | 7.9% | $2,093 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 416 (441 later claims)
- Later claims denied as duplicate: 205
- Later claims still paid: 220 ($419,545 to review)
- Claims denied as duplicate with no matching original: 0
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 26 claims in 25 groups ($33,837 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 7 |
| missing prior authorization | 6 |
| not medically necessary | 3 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,459 | 0.1% |
| 2 claims | 41 | 2.1% | $143,165 | 0.7% |
| 3 claims | 75 | 3.8% | $292,955 | 1.4% |
| 4+ claims | 1876 | 93.8% | $20,271,829 | 97.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4291 | 29.0% | $166,137 | 0.8% | 13.5% |
| $100-$999 | 6869 | 46.5% | $1,253,400 | 6.0% | 13.5% |
| $1,000-$9,999 | 2403 | 16.3% | $2,436,818 | 11.8% | 13.8% |
| $10,000+ | 1217 | 8.2% | $16,869,054 | 81.4% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,780 | 14,780 | yes |
| claims: plan mix | 14,780 | 14,780 | yes |
| claims: plan performance | 14,780 | 14,780 | yes |
| claims: age bands | 14,780 | 14,780 | yes |
| claims: cost per member | 14,780 | 14,780 | yes |
| billed $: monthly view | 37,103,906.65 | 37,103,906.65 | yes |
| allowed $: monthly view | 28,321,148.3 | 28,321,148.3 | yes |
| paid $: monthly view | 20,725,408.75 | 20,725,408.75 | yes |
| paid $: age bands | 20,725,408.75 | 20,725,408.75 | yes |
| billed $: waterfall components | 37,103,906.65 | 37,103,906.65 | yes |
| paid $: waterfall | 20,725,408.75 | 20,725,408.75 | yes |
| denied claims: monthly view | 2,014 | 2,014 | yes |
| denied claims: reasons | 2,014 | 2,014 | yes |
| denial follow-up: matchable denials | 2,014 | 2,014 | yes |
| denial follow-up: 30-day eligible denials | 1,812 | 1,812 | yes |
| denial follow-up: matches within 30 days | 238 | 238 | yes |
| claims by status: adjusted | 1,420 | 1,420 | yes |
| claims by status: denied | 2,014 | 2,014 | yes |
| claims by status: paid | 11,346 | 11,346 | yes |
| paid $ by status: adjusted | 2,271,852.7 | 2,271,852.7 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,453,556.05 | 18,453,556.05 | yes |
| duplicate denials with nothing paid on the service key | 26 | 26 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9643 |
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
| HDHP | 471 | 3567 | 7.57 | $11,555 |
| HMO | 509 | 3774 | 7.41 | $10,324 |
| PPO | 504 | 3651 | 7.24 | $10,160 |
| EPO | 515 | 3788 | 7.36 | $9,529 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-23. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 427 | 44 | 45 | 10.54% |
| out-of-network provider | 425 | 43 | 63 | 14.82% |
| missing prior authorization | 409 | 40 | 59 | 14.43% |
| timely filing exceeded | 377 | 44 | 44 | 11.67% |
| duplicate claim | 174 | 31 | 27 | 15.52% |
| All reasons | 1,812 | 202 | 238 | 13.13% |

The 238 matched denials point to 232 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,812 | 69 | 3.81% |
| 14 | 1,812 | 128 | 7.06% |
| 30 | 1,812 | 238 | 13.13% |

### By service month of the denied claim

A later match can fall in a different month. Recent exclusions show how much of each cohort is too close to the latest stored date for this comparison. n/a means no eligible denials, not no matches. Earlier backfill is sparse, and cohorts may differ in mix. Do not read these rates as a trend.

| Denied service month | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| 2025-11 | 2 | 0 | 0 | 0.00% |
| 2025-12 | 4 | 0 | 0 | 0.00% |
| 2026-02 | 4 | 0 | 0 | 0.00% |
| 2026-03 | 5 | 0 | 0 | 0.00% |
| 2026-04 | 4 | 0 | 0 | 0.00% |
| 2026-05 | 5 | 0 | 0 | 0.00% |
| 2026-06 | 7 | 0 | 0 | 0.00% |
| 2026-07 | 4 | 0 | 0 | 0.00% |
| 2026-08 | 77 | 0 | 6 | 7.79% |
| 2026-09 | 512 | 0 | 77 | 15.04% |
| 2026-10 | 712 | 0 | 109 | 15.31% |
| 2026-11 | 476 | 84 | 46 | 9.66% |
| 2026-12 | 0 | 118 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1293 | $850,230 | $656,278 | 77.2% |
| 99213 | 1299 | $155,925 | $120,453 | 77.2% |
| 27447 | 1039 | $25,815,203 | $19,947,249 | 77.3% |
| 97110 | 1255 | $150,831 | $116,987 | 77.6% |
| 99214 | 1273 | $213,922 | $165,983 | 77.6% |
| 43239 | 1338 | $2,782,065 | $2,162,054 | 77.7% |

## Paid-amount concentration

Share of total paid (14780 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 148 | 17.2% |
| top 5% | 739 | 65.5% |
| top 10% | 1478 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 471 | 43239 (13%), 99285 (12%), 99214 (11%) |
| out-of-network provider | 468 | 93000 (12%), 80053 (11%), 99285 (11%) |
| missing prior authorization | 449 | 85025 (12%), 70450 (11%), 99213 (11%) |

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
| 27447 | 1217 | $24,909 | $16,869,054 | 14.6% |
| 43239 | 1566 | $2,074 | $1,827,871 | 14.6% |
| 99285 | 1535 | $1,052 | $924,951 | 13.6% |
| 70450 | 1478 | $655 | $558,614 | 12.5% |
| 99214 | 1476 | $168 | $141,123 | 13.8% |

## Member utilization

1951 of 1999 synthetic members have 3+ claims and account for 99.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-0784 | 17 | $47,846 |
| MBR-1200 | 17 | $20,954 |
| MBR-1276 | 17 | $13,931 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 521 | missing prior authorization | 125 |
| HDHP | 482 | out-of-network provider | 115 |
| HMO | 518 | not medically necessary | 125 |
| PPO | 493 | not medically necessary | 122 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3788 | 13.8% | 12.7% to 14.9% | no |
| HMO | 3774 | 13.7% | 12.7% to 14.9% | no |
| PPO | 3651 | 13.5% | 12.4% to 14.6% | no |
| HDHP | 3567 | 13.5% | 12.4% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,506 | $1,511 | $1,636 | $1,404 | $1,580 |
| HDHP | $322 | $1,830 | $1,668 | $1,871 | $1,710 | $1,924 |
| HMO | $271 | $1,734 | $1,745 | $1,569 | $1,728 | $1,522 |
| PPO | $252 | $1,415 | $1,758 | $1,377 | $1,759 | $1,788 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1580 | 13.5% | 11.9% to 15.2% | no |
| 43239 | 1566 | 14.6% | 12.9% to 16.4% | no |
| 99285 | 1535 | 13.6% | 12.0% to 15.4% | no |
| 99213 | 1499 | 13.3% | 11.7% to 15.2% | no |
| 85025 | 1491 | 13.9% | 12.2% to 15.7% | no |
| 80053 | 1490 | 13.3% | 11.7% to 15.1% | no |
| 70450 | 1478 | 12.5% | 10.9% to 14.3% | no |
| 99214 | 1476 | 13.8% | 12.1% to 15.6% | no |
| 97110 | 1448 | 13.3% | 11.7% to 15.2% | no |
| 27447 | 1217 | 14.6% | 12.8% to 16.7% | no |

## Denial-reason mix by procedure

Among 2014 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.969, df = 36, p = 0.7502, Cramer's V = 0.061. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1338 | 22.3% | 15.5% | $1,616 |
| 27447 | 1039 | 22.7% | 15.4% | $19,199 |
| 93000 | 1367 | 22.3% | 15.4% | $77 |
| 99213 | 1299 | 22.8% | 15.3% | $93 |
| 99285 | 1326 | 22.3% | 15.2% | $823 |
| 97110 | 1255 | 22.4% | 15.1% | $93 |
| 80053 | 1292 | 22.1% | 15.0% | $62 |
| 99214 | 1273 | 22.4% | 15.0% | $130 |
| 85025 | 1284 | 22.2% | 14.9% | $41 |
| 70450 | 1293 | 22.8% | 14.9% | $508 |

## Member denial experience

Members with 3+ claims (1951). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 698 | 35.8% |
| 1 denial | 728 | 37.3% |
| 2+ denials | 525 | 26.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2656 | 343 | 12.9% | out-of-network provider |
| 18-29 | 2291 | 295 | 12.9% | missing prior authorization |
| 30-44 | 2414 | 318 | 13.2% | out-of-network provider |
| 45-59 | 2410 | 339 | 14.1% | out-of-network provider |
| 60-74 | 2546 | 342 | 13.4% | not medically necessary |
| 75+ | 2463 | 377 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +497.4% | +472.2% | +1.35 pp |
| 2026-10 | +26.2% | +21.2% | +1.36 pp |
| 2026-11 | -14.2% | -4.9% | -1.21 pp |

## Potential duplicate services

416 groups share a member, procedure and service date (review queue, not a quality failure).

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
