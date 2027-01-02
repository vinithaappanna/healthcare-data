# healthcare-data

![tests](https://github.com/vinithaappanna/healthcare-data/actions/workflows/tests.yml/badge.svg)

A synthetic healthcare **insurance claims** data project: generator, pipeline,
quality checks, marts, visuals and a quick demo. Every record is invented by a
seeded RNG - no real member, patient, provider or plan data anywhere.

![Monthly billed vs paid](reports/monthly_financials.png)

A dashed segment and asterisks mark the latest partial month and every recently ended month that can still gain claims (batches reach back 90 days). The latest stored service date is not a completeness measure.

![Denial reasons](reports/denial_reasons.png)

![What moved paid dollars](reports/paid_change_bridge.png)

Paid dollars between the two latest ended service months, split into claim volume, procedure mix and paid per claim. It is arithmetic on synthetic data, not a cause.

![Denied billed dollars by month](reports/denied_dollars_by_month.png)

Billed dollars on denied claims by reason for recent ended service months. A charge is not a loss, and synthetic month size is not utilization.

![Denial rate by plan and age band](reports/denial_matrix.png)

Plan and age band are synthetic labels, and the generator does not use them to decide denials, so colour here is mostly chance.

![Denial rate by procedure](reports/procedure_denial_intervals.png)

Denial rate per illustrative procedure code with a 95% interval against the overall rate. The data is synthetic and the generator does not model procedure as a cause of denial.

## What it does

- `healthdata.claims` - deterministic synthetic claims (plans, procedures,
  diagnoses, billed/allowed/paid amounts, denials with reasons)
- `healthdata.pipeline` - validate, dedupe on `claim_id`, append to a CSV
  store, and build monthly financial marts, denial-reason and plan-mix views
- `healthdata.quality` - amount-consistency, denial-reason, duplicate-grain,
  procedure-range, diagnosis, service-date, member-consistency (one plan and age band per member) and status/id checks (known statuses, no reason on non-denied claims, no negative amounts, unique ids) and data-origin tag checks (valid provenance tags) that fail loudly
- `healthdata.report` - markdown report plus charts. Sections include plan
  performance and cost sharing, denial reasons (and the procedures behind them),
  plan x month denial-rate outliers, paid-amount concentration, cost by age
  band, month-over-month trend, potential duplicate services and a per-check
  data quality gate table
- `healthdata.cli` - read-only lookups: claim, member, plan, procedure, diagnosis,
  plus whole-store `reconcile`, `origins` and `bands`
- `scripts/daily_update.py` - one update round: fresh synthetic batch, quality
  gates, regenerated report. Each run adds a new sequenced batch (claim ids
  carry a -Bnn- segment), so multiple rounds a day all bring new data;
  pipeline dedupe still prevents double-ingesting an identical batch

## Try it

```bash
pip install -r requirements.txt
python examples/quick_demo.py       # 500 synthetic claims through the pipeline
python scripts/daily_update.py      # full update round with quality gates (adds one synthetic batch per run; a repeat run within 4 hours falls back to report-only, `--force` overrides, `--report-only` never adds a batch)
python scripts/daily_update.py --report-only   # regenerate report and charts only; no new batch, safe to repeat
python scripts/query.py claim CLM-61116-B01-000001   # claim lookup
python scripts/query.py member MBR-0076   # member lookup
python scripts/query.py plan PPO          # plan lookup
python scripts/query.py procedure 99213   # procedure lookup
python scripts/query.py diagnosis I10     # diagnosis lookup
python scripts/query.py denialqueue       # missing-prior-authorization denials, largest billed first (--reason, --limit 0 for all, --csv)
python scripts/query.py dupqueue          # duplicate denials with nothing paid on the service key
python scripts/query.py dupqueue --csv    # same list, one row per claim
python scripts/query.py duppaid           # later claims that paid on a repeated service key
python scripts/query.py duppaid --csv     # same list for a spreadsheet
python scripts/query.py reconcile         # do all views account for the store? (exit 2 if not)
python scripts/query.py batches           # claims per ingest batch
python scripts/query.py roundcheck        # verify log timestamp and exact IDs; flag newer batches on that same date
python scripts/query.py waterfall         # billed dollars split: denied, network discount, member share, plan paid
python scripts/query.py costshare         # member cost share by plan and by age band (non-denied claims)
python scripts/query.py claimconc       # share of paid dollars held by the top 1%, 5% and 10% of paid claims (claim level, where memberconc is member level)
python scripts/query.py arrivals        # per service month: active, new (first seen in the store) and returning members; not enrollment or churn
python scripts/query.py sameday         # member-days with 2+ claims: share of claims and denial rate vs single-claim days, with a z-test
python scripts/query.py ageintervals    # denial rate per age band with a 95% Wilson interval and a flag vs the overall rate
python scripts/query.py reasonage       # does the denial-reason mix differ by age band? chi-square + Cramer's V
python scripts/query.py procintervals   # denial rate per procedure code (30+ claims) with a 95% Wilson interval and a flag vs the overall rate
python scripts/query.py reasonproc      # does the denial-reason mix differ by procedure code? chi-square + Cramer V
python scripts/query.py costproc        # network discount, member cost share and average allowed per procedure code (non-denied claims)
python scripts/query.py planintervals   # denial rate per plan with a 95% Wilson interval and a flag vs the overall rate
python scripts/query.py memberconc       # share of paid dollars held by the top 10% of members, plus Gini
python scripts/query.py stopwatch [--attachment 50000] [--share 0.5] [--csv]   # synthetic members above or approaching an attachment point in the reporting service year (illustrative, not contract terms)
python scripts/query.py oopscreen [--limits 3000,6000,9000]   # member cost share per service year against hypothetical out-of-pocket limits (synthetic; the generator applies no limit, not plan terms)
python scripts/query.py oopshift [--limits ...] [--attachments 25000,50000]   # stop-loss counts if the plan absorbed cost share above an out-of-pocket limit (synthetic what-if)
python scripts/query.py oopplans [--limit 6000]   # members above a hypothetical out-of-pocket limit by plan type (synthetic; no plan design applied)
python scripts/query.py oopmonths [--limit 6000]   # members newly above a hypothetical out-of-pocket limit per service month (synthetic)
python scripts/query.py oopwatch [--limit 6000] [--share 0.8] [--csv]   # members close to, not above, a hypothetical out-of-pocket limit (synthetic)
python scripts/query.py serviceyears   # totals per service year; check can_still_gain_claims before comparing
python scripts/query.py denialaging --csv   # denied claims by reason and days since service, not since denial
python scripts/query.py edfrequent --csv   # members with 3+ emergency visit dates (99285) within 365 days, synthetic screen
python scripts/query.py stoploss [--attachment 10000]   # illustrative excess-of-loss view: paid dollars above a per-member attachment point (synthetic, not annual, not a quote); also split by service year, which the daily report shows at three attachment points
python scripts/query.py appealscenario [--rates 0.05,0.1] [--exclude "Duplicate claim"]   # hypothetical review-queue sizing: billed dollars touched at assumed overturn rates (not a prediction)
python scripts/query.py weekday          # denial rate by service weekday (synthetic, no weekday effect modeled)
python scripts/query.py ratespread        # allowed-amount spread across plans per procedure (synthetic noise, not contract rates)
python scripts/query.py pairs            # procedure x diagnosis pairs: denial rate with 95% interval, flags vs the chance baseline
python scripts/query.py dxintervals        # denial rate with 95% interval per diagnosis code (multiple-comparison caveat)
python scripts/query.py pam                # paid per active member by service month (utilization proxy, not true PMPM)
python scripts/query.py pareto             # procedure codes holding the most denied billed dollars (charges, not losses)
python scripts/query.py reasonmix         # does the denial-reason mix differ by plan? chi-square + Cramer's V
python scripts/query.py batchdrift        # is the denial rate steady across ingest batches? chi-square + flagged batches
python scripts/query.py trendtest         # denial trend across service months, pooled and within each data-origin family
python scripts/query.py originrates       # denial rate by data-origin family, 95% intervals, chi-square
python scripts/query.py originmix         # per service month: claims and denial rate by data-origin family
python scripts/query.py repeatdenials     # members with 2+ denials vs what independent denials would give
python scripts/query.py denialmatrix       # denial rate by plan x age band, thin cells hidden (multiple-comparison caveat)
python scripts/query.py gaps               # days with no claims between first and last service date (completeness prompt)
python scripts/query.py stats             # billed percentiles + plan/age vs denial independence tests
python scripts/query.py profile           # column profile: blanks, distinct values, numeric range
python scripts/query.py denials           # denial categories and denied dollars by plan
python scripts/query.py gates             # run every quality gate against the store (exit 2 if any fails)
python scripts/query.py origins           # claims per data_origin
python scripts/query.py bands             # claim-size bands (billed amount)
python scripts/query.py summary           # store totals at a glance
python scripts/query.py months            # claims and dates with at least one stored claim per service month
python scripts/query.py utilization       # claims per member: buckets, median, top-decile claim share
python scripts/query.py dxbreadth          # members by distinct-diagnosis-code breadth: shares, denial rate, paid per member
python scripts/query.py memberspan         # per-member first-to-last service date span: bucketed distribution (censored by the store window)
python scripts/query.py codemix            # diagnosis mix per top procedure code: top codes, shares, concentration
python scripts/query.py repeatvisits       # members with the same procedure on distinct service dates (repeat services, not same-day duplicates)
python scripts/query.py denialfollowup    # denied claims with a later paid claim for the same member and procedure, by nearest lag
python scripts/query.py firstclaim         # denial rate on a member's first claim in the store vs later claims, with a z-test
python scripts/query.py codeconc           # procedure code concentration: top codes and the Herfindahl index
python scripts/query.py costspread         # spread (p10, p50, p90, mean) of per-claim member cost share by plan
python scripts/query.py dxletter           # claims, denial rate and average paid by first letter of the diagnosis code
python scripts/query.py seqgaps            # claim numbers missing inside each batch's range
python scripts/query.py billedquartile     # denial rate by billed-amount quartile
python scripts/query.py memberconflicts    # members with more than one plan type or age band
python scripts/query.py roundamount        # share of claims with whole-dollar billed amounts, overall and by plan
python scripts/query.py zerodiscount       # non-denied claims with allowed = billed, and paid = allowed, overall and by plan
python -m pytest                    # offline test suite
```
`scripts/daily_update.py` also draws the same view as `reports/denial_aging.png`.


The update uses the New York calendar date for batch IDs and stores the last batch ingest timestamp with a UTC offset. If the generated batch is incomplete, the update fails without writing any of that batch or advancing the batch log. The repeat guard measures elapsed time; it reads older offset-free log timestamps as New York time. An unreadable log, missing or invalid timestamp in an existing log, or a future timestamp blocks ingest, including with `--force`, until the clock or log is fixed. A first run with no log is allowed. `--report-only` still works. The log is replaced only after its new JSON is fully written. If that replacement fails after ingest, the script stops without regenerating the report and names the batch already in the store. Check the store and log before retrying; the two files are not one transaction.


The latest generated report lives at
[reports/claims_report.md](reports/claims_report.md).

## Service years

Stop-loss and out-of-pocket views describe one reporting service year. That is the latest stored year, except that a new year only takes over once stored service dates in it reach April 1. Until then the views stay on the year before, and the report says so.

## Data

**Provenance.** The store has a `data_origin` column. On 2026-11-21 older synthetic
history was repaired in place: early batches gave one member different plans and age
bands on different claims, and some pediatric rows carried adult-only procedures.
Repaired rows are tagged `regenerated-2026-11-21` (billed re-drawn in the procedure's
range for changed procedures, allowed/paid ratios and denial status kept); claims
generated under the current rules are `generated`. Earlier per-member and per-plan
figures from before that date are superseded. The report lists the counts.
The tag is conservative, not an exact count of changed rows: the plan/age fix was
identified by diffing against the pre-fix snapshot, and all of batch B05 (ingested
just before the fix, so absent from that snapshot) is tagged, even if a few of its
rows already matched.

**Duplicate denials (2026-11-22).** "duplicate claim" used to be drawn at random, so
most such denials had no earlier matching claim. The generator now assigns it only to
deliberate repeats of an earlier claim in the same batch (about 3% of claims, ~70%
denied as duplicate, the rest paid). Older unsupported denials were reassigned another
reason (suffix `+2026-11-22` or tag `regenerated-2026-11-22` in `data_origin`), and a
new gate checks that every duplicate denial has an earlier matching claim. Older
repeats in the history are chance collisions, not designed duplicates.

**What the labels mean.** Plan type and age band are labels only. Nothing here
implements plan-specific benefits, deductibles, networks or adjudication, and the
age plausibility rule is a tiny illustrative filter, not clinical realism.

All synthetic, from `healthdata.claims.ClaimGenerator` with a fixed seed per
run. Amounts follow simple rules (paid <= allowed <= billed; denied claims pay
nothing) so the marts and quality checks have realistic invariants to enforce. Ingest and store checks reject fractional cents and flag any amount-order reversal, even by one cent.
The procedure/diagnosis codes, plan types, denial reasons and payment rules are
illustrative teaching examples - they are not authoritative coding, coverage
or adjudication logic, and nothing here is medical, financial or insurance
advice.

## Service dates

Daily batches spread service dates over the trailing 90 days, and older single-date batches were
redistributed once (provenance tag `+2026-11-23`, a quality gate caps any month at 50% of claims).
Monthly figures are generator-shaped, not evidence of utilization trends. Details and before/after
metrics: [docs/service-date-redistribution.md](docs/service-date-redistribution.md).

## Committing

`scripts/safe_commit.sh "message"` runs the test suite and commits only if it passes (fail-closed: a failing test, a collection error or no passing tests blocks the commit). It does not push.

See `docs/generator-limitations.md` for the generator simplifications to keep in mind when reading any metric.
