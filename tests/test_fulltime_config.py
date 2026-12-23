"""The real full-time config: IT jobs in Germany, Austria, Switzerland and France, no student jobs,
senior roles held back (logged only)."""
from pathlib import Path

import pytest

from jobwatcher.alert_text import describe
from jobwatcher.config import load
from jobwatcher.models import Job


@pytest.fixture(scope="module")
def cfg():
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("JOBWATCHER_NTFY_TOPIC", "test")
        return load(Path(__file__).parent.parent / "config.toml")


@pytest.mark.parametrize("title,place", [
    ("Software Engineer (m/w/d)", "Berlin, Germany"),
    ("Junior Data Scientist", "München"),
    ("Python Developer", "Wien, Austria"),
    ("Data Engineer", "Zürich, Switzerland"),
    ("Développeur Full Stack", "Paris, France"),
    ("DevOps Engineer", "Remote - Europe"),
    ("IT-Administrator (m/w/d)", "Weiterstadt"),
    ("SAP Berater FI/CO", "Walldorf"),
    ("Machine Learning Engineer", "Lausanne"),
    ("Fachinformatiker Anwendungsentwicklung (m/w/d)", "Stuttgart"),
    ("Backend Entwickler Java", ""),
])
def test_wanted(cfg, title, place):
    assert cfg.filters.matches(Job("x", title, "u", place)), (title, place)


@pytest.mark.parametrize("title,place", [
    ("Werkstudent Software Engineering", "Berlin"),
    ("Internship Data Science", "Munich"),
    ("Masterarbeit KI", "Stuttgart"),
    ("Stage Développeur", "Paris"),
    ("Ausbildung Fachinformatiker", "Köln"),
    ("Software Engineer", "Amsterdam, Netherlands"),   # elsewhere in Europe, on site
    ("Software Engineer", "Austin, TX, United States"),
    ("Software Engineer", "London, United Kingdom"),
    ("Sales Manager DACH", "Berlin"),
    ("Mechanical Engineer", "Stuttgart"),
    ("Cyber Security Engineer", "Berlin"),
])
def test_not_wanted(cfg, title, place):
    assert not cfg.filters.matches(Job("x", title, "u", place)), (title, place)


@pytest.mark.parametrize("title", ["Senior Software Engineer", "Lead Data Engineer", "Head of Data",
                                   "Teamleiter IT (m/w/d)", "Solution Architect Cloud", "Principal ML Engineer"])
def test_senior_roles_logged_not_alerted(cfg, title):
    job = Job("x", title, "u", "Berlin")
    assert not cfg.filters.matches(job) and cfg.filters.matches(job, ignore_level=True)


def test_alert_says_full_time(cfg):
    assert describe("SAP", Job("x", "Software Developer", "u", "Walldorf"))[0] == "💼 Full-time · SAP"
    assert describe("SAP", Job("x", "Junior Software Developer", "u", "Walldorf"))[0] == "🌱 Full-time junior · SAP"


def test_settings(cfg):
    assert cfg.interval_minutes == 20 and cfg.watcher == "fulltime" and cfg.market_log.name == "market"
    names = {c.name for c in cfg.companies}
    assert "Jobbörse Arbeitsagentur" in names and "CHECK24" not in names and len(names) > 2500
    agency = next(c for c in cfg.companies if c.type == "arbeitsagentur")
    assert agency.options["params"] == {"angebotsart": 1}


def test_job_boards_alert_junior_titles_only(cfg):
    boards = {c.name for c in cfg.companies if c.options.get("junior_only")}
    assert boards == {"Jobbörse Arbeitsagentur", "EURES (EU job portal)", "Arbeitnow"}
    from jobwatcher.config import fold
    from jobwatcher.watcher import _JUNIOR
    assert _JUNIOR.search(fold("Junior Softwareentwickler (m/w/d)"))
    assert _JUNIOR.search(fold("Berufseinsteiger Data Analyst"))
    assert not _JUNIOR.search(fold("Softwareentwickler (m/w/d)"))
