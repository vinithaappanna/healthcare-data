# Healthcare Data - claims pipeline report

Generated 2026-12-27 15:40 UTC. All data is synthetic - no real member, patient or plan information.

**15800 claims** in store. Billed $39,798,284, paid $22,204,291, denied 2164 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-27). Do not compare that total with a full month.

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
| 2026-09 | 3908 | $9,394,464 | $7,228,009 | $5,435,902 | 13.3% |
| 2026-10 | 5181 | $12,732,570 | $9,662,065 | $6,953,095 | 14.6% |
| 2026-11 | 4532 | $11,963,527 | $9,125,506 | $6,657,399 | 13.6% |
| 2026-12 | 1179 | $3,142,401 | $2,346,157 | $1,638,350 | 13.6% |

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
| 2026-08 | 646 | 4.1% | 29 / 31 |
| 2026-09 | 3908 | 24.7% | 30 / 30 |
| 2026-10 (largest) | 5181 | 32.8% | 31 / 31 |
| 2026-11 | 4532 | 28.7% | 30 / 30 |
| 2026-12 | 1179 | 7.5% | 27 / 31 |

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
| 2026-09 | generated | 2310 | 59.8% | 12.9% |
| 2026-09 | regenerated | 1553 | 40.2% | 11.5% |
| 2026-10 | generated | 3576 | 69.5% | 14.9% |
| 2026-10 | regenerated | 1571 | 30.5% | 12.0% |
| 2026-11 | generated | 3491 | 77.3% | 14.0% |
| 2026-11 | regenerated | 1022 | 22.7% | 10.6% |
| 2026-12 | generated | 1179 | 100.0% | 13.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2788 | $2,568 | $4,120,702 | 13.1% |
| M54.5 | Low back pain | 2783 | $2,386 | $3,823,002 | 13.5% |
| Z00.00 | General adult medical exam | 2136 | $3,133 | $3,758,811 | 14.3% |
| J06.9 | Acute upper respiratory infection | 2731 | $2,461 | $3,752,727 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2670 | $2,361 | $3,462,001 | 13.5% |
| R51 | Headache | 2692 | $2,333 | $3,287,048 | 13.8% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2788 | 13.1% | 11.9% to 14.4% | no |
| M54.5 | 2783 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2731 | 14.1% | 12.8% to 15.4% | no |
| R51 | 2692 | 13.8% | 12.6% to 15.2% | no |
| E11.9 | 2670 | 13.5% | 12.3% to 14.9% | no |
| Z00.00 | 2136 | 14.3% | 12.9% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 311 | 15.1% | $366,782 |
| J06.9 | 93000 | 309 | 12.6% | $17,801 |
| R51 | 80053 | 301 | 11.6% | $14,311 |
| I10 | 93000 | 299 | 15.4% | $16,876 |
| M54.5 | 80053 | 298 | 13.8% | $13,111 |
| E11.9 | 99213 | 295 | 14.2% | $20,181 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12114 | 76.7% | $30,091,521 | $19,707,011 |
| adjusted | 1522 | 9.6% | $3,830,438 | $2,497,280 |
| denied | 2164 | 13.7% | $5,876,326 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 520 | missing prior authorization | 26.0% |
| 2026-10 | 756 | missing prior authorization | 24.5% |
| 2026-11 | 616 | timely filing exceeded | 23.5% |
| 2026-12 | 160 | not medically necessary | 26.9% |

## Denial reasons

- not medically necessary (505)
- out-of-network provider (497)
- missing prior authorization (481)
- timely filing exceeded (452)
- duplicate claim (229)

## Plan mix

- HMO: 4056
- EPO: 4043
- PPO: 3899
- HDHP: 3802

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4056 | 13.9% | 55.1% |
| EPO | 4043 | 13.7% | 53.9% |
| PPO | 3899 | 13.7% | 55.7% |
| HDHP | 3802 | 13.5% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3365 | 22.5% | 16.2% |
| HMO | 3492 | 22.9% | 15.5% |
| EPO | 3491 | 22.9% | 15.1% |
| HDHP | 3288 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,876,325.57 | 14.8% |
| Network discount | $7,692,724.89 | 19.3% |
| Member share | $4,024,942.27 | 10.1% |
| Plan paid | $22,204,291.38 | 55.8% |
| Total billed | $39,798,284.11 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3899 | $148.64 | $2,569.72 | $32,632.26 |
| HMO | 4056 | $149.14 | $2,674.24 | $32,401.07 |
| HDHP | 3802 | $153.54 | $2,777.98 | $32,287.53 |
| EPO | 4043 | $148.16 | $2,618.80 | $32,045.90 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15800 claims: chi2 = 0.257, df = 3, p = 0.9679. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15800 claims: chi2 = 8.296, df = 5, p = 0.1406. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.904, variance 8.207, variance-to-mean ratio 1.038. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 4043 | 13.7% | 1,747,500.44 | 17.6% |
| HMO | 4056 | 13.9% | 1,563,339.04 | 15.4% |
| PPO | 3899 | 13.7% | 1,377,663.60 | 14.3% |
| HDHP | 3802 | 13.5% | 1,187,822.49 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 933 | 43.1% | 2,778,107.58 |
| clinical review | 505 | 23.3% | 1,229,589.18 |
| network / coverage | 497 | 23.0% | 1,362,804.20 |
| billing error | 229 | 10.6% | 505,824.61 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12114 | 12114 | 84.9% | 77.5% |
| adjusted | 1522 | 1522 | 84.7% | 78.0% |
| denied | 2164 | 1936 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 481 | $1,418,774 | 24.1% | $2,950 |
| out-of-network provider | 497 | $1,362,804 | 23.2% | $2,742 |
| timely filing exceeded | 452 | $1,359,334 | 23.1% | $3,007 |
| not medically necessary | 505 | $1,229,589 | 20.9% | $2,435 |
| duplicate claim | 229 | $505,825 | 8.6% | $2,209 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 452 (479 later claims)
- Later claims denied as duplicate: 229
- Later claims still paid: 233 ($463,408 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 204 ($432,682) follow an earlier paid claim in the group; 29 ($30,726) have no earlier paid claim, so they are not a second payment in this store
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 29 claims in 28 groups ($57,853 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 8 |
| missing prior authorization | 6 |
| not medically necessary | 5 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

Which to look at first: later paid claims that follow an earlier paid claim, by whether the billed amount matches one of those earlier claims. A match is a stronger reason to check, not proof. A different amount does not clear a claim. The synthetic generator copies billed and diagnosis into its deliberate repeats, so this split is not a real-world duplicate rate.

| Compared with earlier paid claims | Later paid claims | Paid to review |
| --- | ---: | ---: |
| same billed and diagnosis | 101 | $214,287 |
| different billed | 103 | $218,395 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 24 | $398,318 | 86.0% |
| 43239 | 18 | $23,045 | 5.0% |
| 99285 | 26 | $17,800 | 3.8% |
| 70450 | 34 | $14,631 | 3.2% |
| 99214 | 22 | $2,530 | 0.5% |
| 93000 | 24 | $1,847 | 0.4% |
| 97110 | 23 | $1,840 | 0.4% |
| 80053 | 25 | $1,292 | 0.3% |
| 99213 | 13 | $1,202 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 5 | 0.2% | $15,735 | 0.1% |
| 2 claims | 29 | 1.5% | $119,790 | 0.5% |
| 3 claims | 51 | 2.5% | $201,265 | 0.9% |
| 4+ claims | 1914 | 95.8% | $21,867,501 | 98.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4572 | 28.9% | $177,242 | 0.8% | 13.5% |
| $100-$999 | 7355 | 46.6% | $1,343,914 | 6.0% | 13.6% |
| $1,000-$9,999 | 2566 | 16.2% | $2,600,635 | 11.7% | 13.8% |
| $10,000+ | 1307 | 8.3% | $18,082,500 | 81.4% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,800 | 15,800 | yes |
| claims: plan mix | 15,800 | 15,800 | yes |
| claims: plan performance | 15,800 | 15,800 | yes |
| claims: age bands | 15,800 | 15,800 | yes |
| claims: cost per member | 15,800 | 15,800 | yes |
| billed $: monthly view | 39,798,284.11 | 39,798,284.11 | yes |
| allowed $: monthly view | 30,339,518.01 | 30,339,518.01 | yes |
| paid $: monthly view | 22,204,291.38 | 22,204,291.38 | yes |
| paid $: age bands | 22,204,291.38 | 22,204,291.38 | yes |
| billed $: waterfall components | 39,798,284.11 | 39,798,284.11 | yes |
| paid $: waterfall | 22,204,291.38 | 22,204,291.38 | yes |
| denied claims: monthly view | 2,164 | 2,164 | yes |
| denied claims: reasons | 2,164 | 2,164 | yes |
| denial follow-up: matchable denials | 2,164 | 2,164 | yes |
| denial follow-up: 30-day eligible denials | 1,965 | 1,965 | yes |
| denial follow-up: matches within 30 days | 266 | 266 | yes |
| claims by status: adjusted | 1,522 | 1,522 | yes |
| claims by status: denied | 2,164 | 2,164 | yes |
| claims by status: paid | 12,114 | 12,114 | yes |
| paid $ by status: adjusted | 2,497,280.39 | 2,497,280.39 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 19,707,010.99 | 19,707,010.99 | yes |
| denial follow-up: EPO eligible denials | 506 | 506 | yes |
| denial follow-up: EPO matches within 30 days | 80 | 80 | yes |
| denial follow-up: HDHP eligible denials | 469 | 469 | yes |
| denial follow-up: HDHP matches within 30 days | 59 | 59 | yes |
| denial follow-up: HMO eligible denials | 504 | 504 | yes |
| denial follow-up: HMO matches within 30 days | 63 | 63 | yes |
| denial follow-up: PPO eligible denials | 486 | 486 | yes |
| denial follow-up: PPO matches within 30 days | 64 | 64 | yes |
| duplicate denials with nothing paid on the service key | 29 | 29 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10663 |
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
| HDHP | 471 | 3802 | 8.07 | $12,454 |
| HMO | 509 | 4056 | 7.97 | $11,025 |
| PPO | 504 | 3899 | 7.74 | $10,652 |
| EPO | 515 | 4043 | 7.85 | $10,403 |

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

Latest stored service date: 2026-12-27. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 459 | 46 | 46 | 10.02% |
| out-of-network provider | 459 | 38 | 71 | 15.47% |
| missing prior authorization | 439 | 42 | 66 | 15.03% |
| timely filing exceeded | 408 | 44 | 52 | 12.75% |
| duplicate claim | 200 | 29 | 31 | 15.50% |
| All reasons | 1,965 | 199 | 266 | 13.54% |

The 266 matched denials point to 260 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

24 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 506 | 46 | 80 | 15.81% | 12.9% to 19.2% |
| HDHP | 469 | 45 | 59 | 12.58% | 9.9% to 15.9% |
| HMO | 504 | 60 | 63 | 12.50% | 9.9% to 15.7% |
| PPO | 486 | 48 | 64 | 13.17% | 10.4% to 16.5% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,965 | 77 | 3.92% |
| 14 | 1,965 | 142 | 7.23% |
| 30 | 1,965 | 266 | 13.54% |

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
| 2026-09 | 520 | 0 | 86 | 16.54% |
| 2026-10 | 756 | 0 | 119 | 15.74% |
| 2026-11 | 577 | 39 | 55 | 9.53% |
| 2026-12 | 0 | 160 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1388 | $910,097 | $702,588 | 77.2% |
| 99213 | 1389 | $166,814 | $128,794 | 77.2% |
| 27447 | 1113 | $27,653,074 | $21,366,925 | 77.3% |
| 99214 | 1357 | $228,456 | $177,087 | 77.5% |
| 97110 | 1343 | $161,475 | $125,219 | 77.5% |
| 99285 | 1425 | $1,505,777 | $1,167,938 | 77.6% |

## Paid-amount concentration

Share of total paid (15800 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 158 | 17.1% |
| top 5% | 790 | 65.4% |
| top 10% | 1580 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-27 | 1999 | $10,000 | 781 | $11,704,311 | 52.8% |
| 2026 | 12 | 2026-12-27 | 1999 | $25,000 | 286 | $3,659,547 | 16.5% |
| 2026 | 12 | 2026-12-27 | 1999 | $50,000 | 36 | $445,186 | 2.0% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-27. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 286 | 453 |
| $50,000 | 36 | 250 |

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61227-B03 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-1733 | $2,516 | $42,544 | $45,060 |
| $50,000 | MBR-0158 | $46,963 | $13,175 | $60,138 |
| $50,000 | MBR-0015 | $44,104 | $13,460 | $57,565 |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 36, with $2,245,186 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,162,153 | 96.3% | 79.8% | 36 |
| 43239 | $43,992 | 2.0% | 9.5% | 23 |
| 99285 | $19,465 | 0.9% | 4.9% | 21 |
| 70450 | $9,879 | 0.4% | 2.9% | 16 |
| 99214 | $3,141 | 0.1% | 0.7% | 20 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 505 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 497 | 43239 (11%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 481 | 85025 (12%), 99213 (11%), 70450 (11%) |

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
| 27447 | 1307 | $24,891 | $18,082,500 | 14.8% |
| 43239 | 1674 | $2,075 | $1,951,724 | 14.7% |
| 99285 | 1647 | $1,050 | $990,605 | 13.5% |
| 70450 | 1592 | $653 | $598,168 | 12.8% |
| 99214 | 1572 | $169 | $150,417 | 13.7% |

## Member utilization

1965 of 1999 synthetic members have 3+ claims and account for 99.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1200 | 18 | $21,008 |
| MBR-0784 | 17 | $47,846 |
| MBR-1276 | 17 | $13,931 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 552 | missing prior authorization | 131 |
| HDHP | 514 | out-of-network provider | 120 |
| HMO | 564 | not medically necessary | 134 |
| PPO | 534 | not medically necessary | 133 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4056 | 13.9% | 12.9% to 15.0% | no |
| EPO | 4043 | 13.7% | 12.6% to 14.8% | no |
| PPO | 3899 | 13.7% | 12.7% to 14.8% | no |
| HDHP | 3802 | 13.5% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,576 | $1,539 | $1,618 | $1,443 | $1,620 |
| HDHP | $320 | $1,855 | $1,745 | $1,840 | $1,702 | $1,943 |
| HMO | $270 | $1,807 | $1,784 | $1,498 | $1,631 | $1,540 |
| PPO | $258 | $1,405 | $1,654 | $1,390 | $1,723 | $1,762 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 43239 | 1674 | 14.7% | 13.1% to 16.5% | no |
| 93000 | 1674 | 13.6% | 12.1% to 15.3% | no |
| 99285 | 1647 | 13.5% | 11.9% to 15.2% | no |
| 99213 | 1610 | 13.7% | 12.1% to 15.5% | no |
| 70450 | 1592 | 12.8% | 11.3% to 14.5% | no |
| 80053 | 1592 | 13.2% | 11.7% to 15.0% | no |
| 85025 | 1584 | 13.8% | 12.2% to 15.6% | no |
| 99214 | 1572 | 13.7% | 12.1% to 15.5% | no |
| 97110 | 1548 | 13.2% | 11.6% to 15.0% | no |
| 27447 | 1307 | 14.8% | 13.0% to 16.9% | no |

## Denial-reason mix by procedure

Among 2164 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.095, df = 36, p = 0.7009, Cramer's V = 0.0599. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1428 | 22.3% | 15.4% | $1,616 |
| 93000 | 1446 | 22.3% | 15.4% | $77 |
| 27447 | 1113 | 22.7% | 15.4% | $19,198 |
| 99213 | 1389 | 22.8% | 15.2% | $93 |
| 99285 | 1425 | 22.4% | 15.2% | $820 |
| 99214 | 1357 | 22.5% | 15.1% | $130 |
| 97110 | 1343 | 22.4% | 15.0% | $93 |
| 85025 | 1366 | 22.2% | 15.0% | $41 |
| 80053 | 1381 | 22.1% | 14.9% | $62 |
| 70450 | 1388 | 22.8% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1965). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 657 | 33.4% |
| 1 denial | 730 | 37.1% |
| 2+ denials | 578 | 29.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2815 | 358 | 12.7% | out-of-network provider |
| 18-29 | 2453 | 322 | 13.1% | missing prior authorization |
| 30-44 | 2586 | 346 | 13.4% | out-of-network provider |
| 45-59 | 2603 | 368 | 14.1% | out-of-network provider |
| 60-74 | 2702 | 370 | 13.7% | not medically necessary |
| 75+ | 2641 | 400 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,181 claims) to 2026-11 (4,532 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 185 (3.57%) | 108 (2.38%) | -1.19 | -1.86 to -0.51 |
| duplicate claim | 75 (1.45%) | 89 (1.96%) | +0.52 | +0.00 to +1.05 |
| not medically necessary | 175 (3.38%) | 130 (2.87%) | -0.51 | -1.20 to +0.19 |
| timely filing exceeded | 144 (2.78%) | 145 (3.20%) | +0.42 | -0.26 to +1.11 |
| out-of-network provider | 177 (3.42%) | 144 (3.18%) | -0.24 | -0.95 to +0.48 |

## What moved paid dollars, latest two ended months

Paid went from $6,953,095 on 5,181 claims (2026-10) to $6,657,399 on 4,532 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$870,982 |
| Procedure mix | $520,812 |
| Paid per claim within procedure (includes denial changes) | $54,474 |
| Total change | -$295,696 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +504.9% | +477.6% | +1.39 pp |
| 2026-10 | +32.6% | +27.9% | +1.29 pp |
| 2026-11 | -12.5% | -4.2% | -1.00 pp |

## Potential duplicate services

452 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-1155 | 27447 | 2026-11-03 | 2 | $43,752 |
| MBR-1733 | 27447 | 2026-10-01 | 2 | $42,544 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
