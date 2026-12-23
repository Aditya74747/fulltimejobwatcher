# Full-time jobwatcher

Phone alerts within minutes of a new **full-time IT, software, data or AI job** in **Germany, Austria, Switzerland or France**, so you can apply early.

It runs on GitHub Actions every 20 minutes and sends alerts through [ntfy](https://ntfy.sh). Each alert starts with **Full-time** (or **Full-time junior** for junior, graduate and trainee roles), so it stands apart from the student alerts on the same topic.

It is a sibling of [jobwatcher](https://github.com/Aditya74747/jobwatcher), which watches student jobs (Werkstudent, internship, thesis). The code is the same; this copy has its own filters, companies and saved state.

## What it watches

- About 2,900 companies of the student watcher that list jobs in Germany, Austria, Switzerland or France: Greenhouse, Lever, Ashby, Personio, Recruitee, SmartRecruiters, Workday, softgarden, JOIN, SuccessFactors feeds and more.
- The Federal Employment Agency's Jobbörse (Germany, all employers, jobs only: no apprenticeships or internships, no temp agencies).
- EURES, the EU job portal, for Austria, France and Switzerland.
- Arbeitnow and Hacker News "Who is hiring?".

## What it alerts

- Titles that name IT, software, data or AI work (`[filters] field` in [config.toml](config.toml)).
- Jobs whose place is in Germany, Austria, Switzerland or France, plus remote jobs elsewhere in Europe. A job with no place, or a small town, is kept.
- From the job boards (Agency, EURES, Arbeitnow), only **junior, graduate and trainee** titles: the Agency alone lists about 470 matching IT jobs a day. The rest are logged.
- **Not alerted:** student jobs (Werkstudent, internship, thesis, HiWi), apprenticeships, mini-jobs, cybersecurity, HR, and **senior, lead and management roles** (`level`). The senior roles still go into the market log.
- Held back, as in the student watcher: reposts of jobs first posted 30+ days ago, the same job on two watched sites, and jobs dated at night or on a weekend.

## Job-market log

Every new matching job is also written to the **market log**: one JSON line per job with title, company, place, role family, level, technologies, German asked for, remote, salary when stated, and part of the description. Each day gets one gzip file in `market/` on the `state` branch. `MARKET.md` there summarises the last 7 and 30 days.

```sh
git fetch origin state
git show origin/state:MARKET.md                                   # the summary
git show origin/state:market/2026-12-24.jsonl.gz | gunzip | head   # the lines of one day
uv run jobwatcher market --folder market --days 7 30               # summarise downloaded day files
```

## Running it

- **Secret:** `JOBWATCHER_NTFY_TOPIC` (the ntfy topic). It is never written into the repository.
- **Pause:** add a file named `PAUSED` to the repository root. To resume, delete it and click "Run workflow".
- **Locally:** `uv run jobwatcher check` (needs `JOBWATCHER_NTFY_TOPIC` in the environment), `uv run pytest`.
