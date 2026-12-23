# AGENTS.md: context for AI agents working on the full-time jobwatcher

Read this before changing anything, and keep it current.

## What this is

- **Purpose:** phone alerts (ntfy) for new **full-time IT, software, data and AI jobs** in **Germany, Austria, Switzerland and France**, every 20 minutes, on GitHub Actions.
- **Origin:** a copy of the student watcher, [Aditya74747/jobwatcher](https://github.com/Aditya74747/jobwatcher) (local folder `Desktop/jobwatcher`). Its AGENTS.md documents every platform reader, the politeness rules, speed limits and matching details. **Those rules apply here unchanged:** read that file before touching readers, lanes or limits.
- **Created:** 2026-12-23, at the owner's request ("full-time IT jobs in Germany, Switzerland, Austria and France, not thesis or working student; use the same ntfy; every 20 minutes").
- **Other folders on the Desktop:**
  - `jobwatcher`: student jobs.
  - `mini jobwatcher`: local Stuttgart odd jobs, with its own ntfy topic.
  - `apply-assistant`: a private project, not to be mixed in here.

## Differences from the student watcher

- **Filters** ([config.toml](config.toml)):
  - **Wanted:** `include` is empty, `only_field = true` and `broad = []`, so a title must name IT, software, data or AI (`field`, the student list plus role words such as administrator, SRE, product owner, iOS).
  - **Excluded:** the student words (all of the student watcher's `include`), apprenticeships, mini-jobs, cybersecurity and HR. PhD positions are not excluded here (they are paid jobs).
  - **Held back:** `level` (senior, lead, head, principal, architect, expert, Leiter…) is not alerted, but `matches(job, ignore_level=True)` lets the market log record those jobs as "not alerted: senior or lead role".
  - **Places:** `home` covers Germany, Austria, Switzerland and France (country names, codes and cities). `abroad` is the rest of Europe: on-site jobs there are dropped, remote ones kept.
- **Companies:** generated on 2026-12-23 from the student config (4,439) and its saved jobs.
  - **Kept:** companies with at least one saved job in DE/AT/CH/FR, or only jobs without a place, which makes 2,913.
  - **Dropped:** 1,509 companies without such jobs, plus the student-only sources: chair thesis pages, Stellenticket, the GitHub internship list, the fediscience thesis hashtags, Duisburg-Essen's SHK feed, the student folders of CHECK24 and Siemens Energy, Salesforce Futureforce internships, Lazard Student Careers and Brose's student page. The 7 Beesite boards (Mercedes-Benz, Porsche, Commerzbank, Lufthansa, Daimler Truck, KfW, Union Investment) were also dropped, because their `codes` were student career levels. Adding them back needs each site's codes for professional levels.
  - **Search words:** companies whose own `search` list had student words now use the global IT words. Some `search` lists aren't words: Henkel's are page offsets (kept). Fresenius's held hex-encoded search settings with two category ids (`term_ids`, probably its student categories), so Fresenius was dropped until its ids for professional jobs are known.
  - **EURES:** since 2026-12-23 every request is sent to `sorry.ec.europa.eu` (HTTP 307), the Commission's "service unavailable" page. Both watchers rest it and try again later. Don't work around it.
  - **Job boards:**
    - **Agency:** IT job titles, `params = { angebotsart = 1 }` (jobs only), every 40 minutes. `sources.arbeitsagentur` passes `params` on to the search.
    - **EURES:** `countries = ["at", "fr", "ch"]`, IT words.
    - **Mastodon:** general job tags only.
    - **Junior titles only from job boards** (`junior_only = true` on the Agency, EURES and Arbeitnow): on 2026-12-23 the Agency listed 686 IT jobs published in one day, and 473 passed the filters. That is far too many alerts, and over ntfy.sh's free limit of about 250 messages a day. So the job boards alert only junior, graduate and trainee titles (`watcher._JUNIOR`, the "Full-time junior" words); their other matching jobs go into the market log as "not alerted: job board, junior titles only". Employers' own career sites alert every non-senior IT job.
- **Alerts:**
  - **Wording:** the title reads "💼 Full-time · Company", or "🌱 Full-time junior · Company" for junior, graduate and trainee titles (`alert_text.KINDS`; the student kinds stay as `STUDENT_KINDS`, unused).
  - **Topic:** the ntfy topic is the student watcher's (secret `JOBWATCHER_NTFY_TOPIC`). If full-time alerts drown the student ones, give this repository its own topic secret.
- **Schedule:** the workflow runs at minutes 3, 23 and 43, with a self-starting fallback after 20 minutes. Its concurrency group is `fulltime-jobwatcher`.
- **Load:** both watchers read many of the same sites from different GitHub runners. To keep the combined load low, Workday is checked every 4 hours here (`check_every_minutes.workday = 240`); the other heavy platforms keep the student intervals. If either watcher's report shows 429s, slow this one down first.

## Job-market log

The same as in the student watcher (see its AGENTS.md, "Job-market log"):
- `market/YYYY-MM-DD.jsonl.gz` and `MARKET.md` on the `state` branch;
- a day file stops at 4 MB, and the folder at 60 MB (oldest days deleted);
- the save step uploads only changed files.

The line format is shared, with `watcher = "fulltime"`, so other projects can read both logs the same way. Full-time listings are many, so watch the size in the run log ("Market log: N day files, X MB").

## Privacy

The repository is public, because private repositories don't get enough Actions minutes for runs every 20 minutes.
- **Never commit:** the ntfy topic, the owner's email addresses, the database, logs or the market files (`.gitignore` covers them).
- **Before committing:** search the staged files for the topic and the addresses.

## Tests

- `uv run pytest`;
- `tests/test_fulltime_config.py` checks the real config (wanted and unwanted titles, senior roles, alert wording);
- lint with `uvx ruff check src tests --select F,E9,B`.
