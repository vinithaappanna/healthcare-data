# Healthcare Data - claims pipeline report

Generated 2026-12-25 18:36 UTC. All data is synthetic - no real member, patient or plan information.

**15260 claims** in store. Billed $38,356,605, paid $21,380,777, denied 2090 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-25). Do not compare that total with a full month.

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
| 2026-09 | 3892 | $9,381,998 | $7,217,964 | $5,428,748 | 13.3% |
| 2026-10 | 5011 | $12,239,565 | $9,296,604 | $6,647,325 | 14.6% |
| 2026-11 | 4338 | $11,369,620 | $8,669,499 | $6,330,900 | 13.6% |
| 2026-12 | 1019 | $2,800,100 | $2,082,052 | $1,454,258 | 13.7% |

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
| 2026-08 | 646 | 4.2% | 29 / 31 |
| 2026-09 | 3892 | 25.5% | 30 / 30 |
| 2026-10 (largest) | 5011 | 32.8% | 31 / 31 |
| 2026-11 | 4338 | 28.4% | 30 / 30 |
| 2026-12 | 1019 | 6.7% | 25 / 31 |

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
| 2026-09 | generated | 2294 | 59.6% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.4% | 11.5% |
| 2026-10 | generated | 3406 | 68.4% | 15.0% |
| 2026-10 | regenerated | 1571 | 31.6% | 12.0% |
| 2026-11 | generated | 3297 | 76.3% | 14.0% |
| 2026-11 | regenerated | 1022 | 23.7% | 10.6% |
| 2026-12 | generated | 1019 | 100.0% | 13.7% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2697 | $2,579 | $3,990,570 | 13.1% |
| M54.5 | Low back pain | 2698 | $2,377 | $3,711,609 | 13.5% |
| Z00.00 | General adult medical exam | 2065 | $3,113 | $3,613,735 | 14.3% |
| J06.9 | Acute upper respiratory infection | 2647 | $2,398 | $3,520,543 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2554 | $2,401 | $3,377,721 | 13.3% |
| R51 | Headache | 2599 | $2,340 | $3,166,598 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2698 | 13.5% | 12.2% to 14.8% | no |
| I10 | 2697 | 13.1% | 11.9% to 14.4% | no |
| J06.9 | 2647 | 14.1% | 12.8% to 15.5% | no |
| R51 | 2599 | 14.0% | 12.7% to 15.4% | no |
| E11.9 | 2554 | 13.3% | 12.0% to 14.7% | no |
| Z00.00 | 2065 | 14.3% | 12.8% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 306 | 12.4% | $17,657 |
| R51 | 43239 | 300 | 15.3% | $353,870 |
| M54.5 | 80053 | 290 | 14.1% | $12,710 |
| R51 | 80053 | 290 | 11.7% | $13,716 |
| M54.5 | 85025 | 287 | 13.6% | $8,726 |
| M54.5 | 93000 | 287 | 12.2% | $16,597 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11704 | 76.7% | $28,993,624 | $18,996,999 |
| adjusted | 1466 | 9.6% | $3,665,632 | $2,383,777 |
| denied | 2090 | 13.7% | $5,697,349 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 516 | missing prior authorization | 26.0% |
| 2026-10 | 734 | missing prior authorization | 24.4% |
| 2026-11 | 588 | out-of-network provider | 23.8% |
| 2026-12 | 140 | not medically necessary | 27.9% |

## Denial reasons

- not medically necessary (494)
- out-of-network provider (482)
- missing prior authorization (464)
- timely filing exceeded (433)
- duplicate claim (217)

## Plan mix

- HMO: 3908
- EPO: 3907
- PPO: 3764
- HDHP: 3681

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 3908 | 13.9% | 55.4% |
| EPO | 3907 | 13.7% | 53.8% |
| PPO | 3764 | 13.7% | 55.5% |
| HDHP | 3681 | 13.5% | 58.3% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3250 | 22.4% | 16.2% |
| HMO | 3365 | 22.8% | 15.6% |
| EPO | 3372 | 23.1% | 15.2% |
| HDHP | 3183 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,697,348.98 | 14.8% |
| Network discount | $7,393,082.15 | 19.3% |
| Member share | $3,885,397.00 | 10.1% |
| Plan paid | $21,380,776.58 | 55.7% |
| Total billed | $38,356,604.71 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3764 | $148.88 | $2,571.54 | $32,563.27 |
| HMO | 3908 | $148.72 | $2,652.38 | $32,383.40 |
| HDHP | 3681 | $152.87 | $2,734.51 | $32,321.71 |
| EPO | 3907 | $147.86 | $2,602.93 | $32,100.08 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15260 claims: chi2 = 0.222, df = 3, p = 0.9739. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15260 claims: chi2 = 8.971, df = 5, p = 0.1102. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.634, variance 7.894, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.37 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.37 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.37 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.37 | 1.52x |
| CLM-61124-B07-000025 | 85025 | 79.43 | 52.37 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3907 | 13.7% | 1,686,517.01 | 17.6% |
| HMO | 3908 | 13.9% | 1,459,807.53 | 15.0% |
| PPO | 3764 | 13.7% | 1,372,082.18 | 14.7% |
| HDHP | 3681 | 13.5% | 1,178,942.26 | 12.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 897 | 42.9% | 2,644,611.04 |
| clinical review | 494 | 23.6% | 1,221,960.54 |
| network / coverage | 482 | 23.1% | 1,331,032.77 |
| billing error | 217 | 10.4% | 499,744.63 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11704 | 11704 | 84.9% | 77.5% |
| adjusted | 1466 | 1466 | 84.7% | 78.1% |
| denied | 2090 | 1874 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 464 | $1,361,431 | 23.9% | $2,934 |
| out-of-network provider | 482 | $1,331,033 | 23.4% | $2,761 |
| timely filing exceeded | 433 | $1,283,180 | 22.5% | $2,963 |
| not medically necessary | 494 | $1,221,961 | 21.4% | $2,474 |
| duplicate claim | 217 | $499,745 | 8.8% | $2,303 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 435 (461 later claims)
- Later claims denied as duplicate: 217
- Later claims still paid: 228 ($421,753 to review)
- Claims denied as duplicate with no matching original: 0
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 28 claims in 27 groups ($57,751 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 8 |
| missing prior authorization | 6 |
| not medically necessary | 4 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 6 | 0.3% | $15,774 | 0.1% |
| 2 claims | 34 | 1.7% | $123,251 | 0.6% |
| 3 claims | 64 | 3.2% | $242,588 | 1.1% |
| 4+ claims | 1895 | 94.8% | $20,999,162 | 98.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4420 | 29.0% | $171,009 | 0.8% | 13.6% |
| $100-$999 | 7106 | 46.6% | $1,295,041 | 6.1% | 13.5% |
| $1,000-$9,999 | 2474 | 16.2% | $2,508,578 | 11.7% | 13.8% |
| $10,000+ | 1260 | 8.3% | $17,406,149 | 81.4% | 14.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,260 | 15,260 | yes |
| claims: plan mix | 15,260 | 15,260 | yes |
| claims: plan performance | 15,260 | 15,260 | yes |
| claims: age bands | 15,260 | 15,260 | yes |
| claims: cost per member | 15,260 | 15,260 | yes |
| billed $: monthly view | 38,356,604.71 | 38,356,604.71 | yes |
| allowed $: monthly view | 29,243,899.23 | 29,243,899.23 | yes |
| paid $: monthly view | 21,380,776.58 | 21,380,776.58 | yes |
| paid $: age bands | 21,380,776.58 | 21,380,776.58 | yes |
| billed $: waterfall components | 38,356,604.71 | 38,356,604.71 | yes |
| paid $: waterfall | 21,380,776.58 | 21,380,776.58 | yes |
| denied claims: monthly view | 2,090 | 2,090 | yes |
| denied claims: reasons | 2,090 | 2,090 | yes |
| denial follow-up: matchable denials | 2,090 | 2,090 | yes |
| denial follow-up: 30-day eligible denials | 1,885 | 1,885 | yes |
| denial follow-up: matches within 30 days | 247 | 247 | yes |
| claims by status: adjusted | 1,466 | 1,466 | yes |
| claims by status: denied | 2,090 | 2,090 | yes |
| claims by status: paid | 11,704 | 11,704 | yes |
| paid $ by status: adjusted | 2,383,777.38 | 2,383,777.38 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,996,999.2 | 18,996,999.2 | yes |
| denial follow-up: EPO eligible denials | 484 | 484 | yes |
| denial follow-up: EPO matches within 30 days | 75 | 75 | yes |
| denial follow-up: HDHP eligible denials | 451 | 451 | yes |
| denial follow-up: HDHP matches within 30 days | 53 | 53 | yes |
| denial follow-up: HMO eligible denials | 479 | 479 | yes |
| denial follow-up: HMO matches within 30 days | 57 | 57 | yes |
| denial follow-up: PPO eligible denials | 471 | 471 | yes |
| denial follow-up: PPO matches within 30 days | 62 | 62 | yes |
| duplicate denials with nothing paid on the service key | 28 | 28 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10123 |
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
| HDHP | 471 | 3681 | 7.82 | $11,978 |
| HMO | 509 | 3908 | 7.68 | $10,619 |
| PPO | 504 | 3764 | 7.47 | $10,296 |
| EPO | 515 | 3907 | 7.59 | $9,990 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |
| MBR-0296 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-25. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 447 | 47 | 46 | 10.29% |
| out-of-network provider | 443 | 39 | 64 | 14.45% |
| missing prior authorization | 418 | 46 | 60 | 14.35% |
| timely filing exceeded | 389 | 44 | 48 | 12.34% |
| duplicate claim | 188 | 29 | 29 | 15.43% |
| All reasons | 1,885 | 205 | 247 | 13.10% |

The 247 matched denials point to 241 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 484 | 51 | 75 | 15.50% | 12.5% to 19.0% |
| HDHP | 451 | 47 | 53 | 11.75% | 9.1% to 15.0% |
| HMO | 479 | 64 | 57 | 11.90% | 9.3% to 15.1% |
| PPO | 471 | 43 | 62 | 13.16% | 10.4% to 16.5% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,885 | 72 | 3.82% |
| 14 | 1,885 | 133 | 7.06% |
| 30 | 1,885 | 247 | 13.10% |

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
| 2026-09 | 516 | 0 | 79 | 15.31% |
| 2026-10 | 734 | 0 | 113 | 15.40% |
| 2026-11 | 523 | 65 | 49 | 9.37% |
| 2026-12 | 0 | 140 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1337 | $877,753 | $677,240 | 77.2% |
| 99213 | 1345 | $161,491 | $124,787 | 77.3% |
| 27447 | 1072 | $26,615,746 | $20,575,931 | 77.3% |
| 97110 | 1297 | $155,994 | $120,962 | 77.5% |
| 99214 | 1313 | $220,898 | $171,329 | 77.6% |
| 99285 | 1370 | $1,447,809 | $1,123,462 | 77.6% |

## Paid-amount concentration

Share of total paid (15260 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 153 | 17.2% |
| top 5% | 763 | 65.5% |
| top 10% | 1526 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-25 | 1999 | $10,000 | 762 | $11,136,759 | 52.2% |
| 2026 | 12 | 2026-12-25 | 1999 | $25,000 | 267 | $3,352,608 | 15.7% |
| 2026 | 12 | 2026-12-25 | 1999 | $50,000 | 31 | $399,670 | 1.9% |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 494 | 43239 (13%), 99285 (12%), 93000 (11%) |
| out-of-network provider | 482 | 93000 (11%), 43239 (11%), 80053 (11%) |
| missing prior authorization | 464 | 85025 (12%), 99213 (11%), 70450 (11%) |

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
| 27447 | 1260 | $24,885 | $17,406,149 | 14.9% |
| 43239 | 1613 | $2,075 | $1,883,266 | 14.6% |
| 99285 | 1586 | $1,051 | $952,773 | 13.6% |
| 70450 | 1529 | $654 | $576,154 | 12.6% |
| 99214 | 1522 | $168 | $145,542 | 13.7% |

## Member utilization

1959 of 1999 synthetic members have 3+ claims and account for 99.4% of paid dollars.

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
| EPO | 535 | missing prior authorization | 128 |
| HDHP | 498 | out-of-network provider | 117 |
| HMO | 543 | not medically necessary | 132 |
| PPO | 514 | not medically necessary | 129 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 3908 | 13.9% | 12.8% to 15.0% | no |
| EPO | 3907 | 13.7% | 12.7% to 14.8% | no |
| PPO | 3764 | 13.7% | 12.6% to 14.8% | no |
| HDHP | 3681 | 13.5% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $255 | $1,607 | $1,503 | $1,622 | $1,421 | $1,605 |
| HDHP | $318 | $1,853 | $1,717 | $1,833 | $1,683 | $1,955 |
| HMO | $266 | $1,740 | $1,747 | $1,511 | $1,687 | $1,557 |
| PPO | $250 | $1,382 | $1,694 | $1,368 | $1,716 | $1,788 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1623 | 13.6% | 12.0% to 15.3% | no |
| 43239 | 1613 | 14.6% | 12.9% to 16.4% | no |
| 99285 | 1586 | 13.6% | 12.0% to 15.4% | no |
| 99213 | 1556 | 13.6% | 11.9% to 15.3% | no |
| 80053 | 1539 | 13.3% | 11.7% to 15.1% | no |
| 85025 | 1534 | 13.9% | 12.2% to 15.7% | no |
| 70450 | 1529 | 12.6% | 11.0% to 14.3% | no |
| 99214 | 1522 | 13.7% | 12.1% to 15.6% | no |
| 97110 | 1498 | 13.4% | 11.8% to 15.2% | no |
| 27447 | 1260 | 14.9% | 13.1% to 17.0% | no |

## Denial-reason mix by procedure

Among 2090 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.474, df = 36, p = 0.7707, Cramer's V = 0.0594. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1378 | 22.2% | 15.4% | $1,616 |
| 27447 | 1072 | 22.7% | 15.4% | $19,194 |
| 93000 | 1403 | 22.3% | 15.4% | $77 |
| 99213 | 1345 | 22.7% | 15.2% | $93 |
| 99285 | 1370 | 22.4% | 15.2% | $820 |
| 99214 | 1313 | 22.4% | 15.0% | $130 |
| 97110 | 1297 | 22.5% | 15.0% | $93 |
| 85025 | 1321 | 22.2% | 15.0% | $41 |
| 70450 | 1337 | 22.8% | 14.9% | $507 |
| 80053 | 1334 | 22.1% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1959). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 678 | 34.6% |
| 1 denial | 727 | 37.1% |
| 2+ denials | 554 | 28.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2726 | 350 | 12.8% | out-of-network provider |
| 18-29 | 2367 | 306 | 12.9% | not medically necessary |
| 30-44 | 2499 | 330 | 13.2% | out-of-network provider |
| 45-59 | 2504 | 357 | 14.3% | out-of-network provider |
| 60-74 | 2626 | 361 | 13.8% | not medically necessary |
| 75+ | 2538 | 386 | 15.2% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +502.5% | +476.8% | +1.34 pp |
| 2026-10 | +28.7% | +22.4% | +1.39 pp |
| 2026-11 | -13.4% | -4.8% | -1.09 pp |

## Potential duplicate services

435 groups share a member, procedure and service date (review queue, not a quality failure).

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
