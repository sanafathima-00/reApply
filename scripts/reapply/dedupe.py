"""Duplicate detection across job boards, ATS destinations and title variants."""
from __future__ import annotations

import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

KEEP_PARAMS = {"gh_jid", "jobid", "job_id", "jk", "currentjobid", "id", "posting", "jobreqid", "req", "reqid"}
ATS_PATTERNS = [
    ("greenhouse", re.compile(r"(?:boards|job-boards)\.greenhouse\.io/(?:embed/job_app\?for=)?([^/?#]+)/jobs/(\d+)")),
    ("greenhouse", re.compile(r"[?&]gh_jid=(\d+)")),
    ("lever", re.compile(r"jobs\.lever\.co/([^/?#]+)/([0-9a-f-]{36})")),
    ("ashby", re.compile(r"jobs\.ashbyhq\.com/([^/?#]+)/([0-9a-f-]{36})")),
    ("workable", re.compile(r"apply\.workable\.com/([^/?#]+)/j/([0-9A-Za-z]+)")),
    ("rippling", re.compile(r"ats\.rippling\.com/([^/?#]+)/jobs/([0-9a-f-]{36})")),
    ("smartrecruiters", re.compile(r"jobs\.smartrecruiters\.com/([^/?#]+)/(\d+)")),
    ("yc", re.compile(r"ycombinator\.com/companies/([^/?#]+)/jobs/([0-9A-Za-z]+)")),
    ("waas", re.compile(r"workatastartup\.com/jobs/(\d+)")),
    ("wellfound", re.compile(r"wellfound\.com/jobs/(\d+)")),
    ("linkedin", re.compile(r"linkedin\.com/jobs/view/(?:[^/?#]*-)?(\d{6,})")),
    ("linkedin", re.compile(r"[?&]currentJobId=(\d{6,})")),
]
TITLE_SYNONYMS = [
    (r"\bsde\b|\bswe\b", "software engineer"), (r"\bsr\.?\b", "senior"), (r"\bjr\.?\b", "junior"),
    (r"\bml\b", "machine learning"), (r"\bfde\b", "forward deployed engineer"),
    (r"full[\s-]?stack", "fullstack"), (r"back[\s-]?end", "backend"), (r"front[\s-]?end", "frontend"),
    (r"\bengg?\b", "engineer"), (r"\bdev\b|\bdeveloper\b", "engineer"), (r"new[\s-]?grad(uate)?", "graduate"),
]
TITLE_NOISE = re.compile(r"\b(remote|hybrid|onsite|on-site|in-office|india|bengaluru|bangalore|london|berlin|munich|"
                         r"dublin|san francisco|sf|nyc|new york|usa|us|uk|eu|emea|apac|global|worldwide|anywhere|"
                         r"work from office|wfo|full[- ]time)\b")
COMPANY_SUFFIX = re.compile(r"\b(inc|llc|ltd|limited|gmbh|corp|corporation|co|technologies|technology|labs|hq|pvt|private)\b\.?")


def canonical_url(url: str) -> str:
    if not url:
        return ""
    parts = urlsplit(url.strip())
    host = parts.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    query = sorted((k, v) for k, v in parse_qsl(parts.query) if k.lower() in KEEP_PARAMS)
    path = re.sub(r"/+$", "", parts.path) or ""
    return urlunsplit(("https", host, path, urlencode(query), ""))


def ats_key(url: str) -> str:
    for name, pattern in ATS_PATTERNS:
        match = pattern.search(url or "")
        if match:
            return name + ":" + "/".join(g.lower() for g in match.groups())
    return ""


def norm_company(name: str) -> str:
    value = (name or "").casefold().replace("&", " and ")
    value = re.sub(r"[^\w\s]", " ", value)
    value = COMPANY_SUFFIX.sub(" ", value)
    return " ".join(value.split())


def norm_title(title: str) -> str:
    value = (title or "").casefold()
    value = TITLE_NOISE.sub(" ", value)
    for pattern, repl in TITLE_SYNONYMS:
        value = re.sub(pattern, repl, value)
    value = re.sub(r"[^\w\s]", " ", value)
    stop = {"the", "a", "an", "and", "of", "for", "at", "to", "in", "i", "ii", "1", "2"}
    return " ".join(w for w in value.split() if w not in stop)


def fingerprint(company: str, title: str) -> str:
    return norm_company(company) + "|" + norm_title(title)


def _tokens(title: str) -> set[str]:
    return set(norm_title(title).split())


def similarity(a: str, b: str) -> float:
    ta, tb = _tokens(a), _tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def find_job_duplicates(jobs: list[dict], url: str, company: str, title: str,
                        extra_urls: list[str] | None = None) -> list[dict]:
    """Return candidate duplicates with match type and confidence (EXACT / LIKELY / POSSIBLE)."""
    urls = {canonical_url(u) for u in [url, *(extra_urls or [])] if u}
    keys = {ats_key(u) for u in [url, *(extra_urls or [])] if u} - {""}
    fp = fingerprint(company, title)
    comp = norm_company(company)
    out = []
    for job in jobs:
        links = [job.get("canonical_url", "")] + [s for s in (job.get("source_links") or "").split(" | ") if s]
        job_urls = {canonical_url(u) for u in links if u}
        job_keys = {ats_key(u) for u in links if u} - {""}
        reason, level = "", ""
        if urls & job_urls:
            reason, level = "same canonical URL", "EXACT"
        elif keys & job_keys:
            reason, level = "same ATS destination", "EXACT"
        elif fp and fp == fingerprint(job.get("company", ""), job.get("title", "")):
            reason, level = "same normalized company and title", "LIKELY"
        elif comp and comp == norm_company(job.get("company", "")) and similarity(title, job.get("title", "")) >= 0.6:
            reason, level = "same company, similar title", "POSSIBLE"
        if level:
            out.append({"job_id": job.get("job_id"), "company": job.get("company"), "title": job.get("title"),
                        "status": job.get("status"), "match": level, "reason": reason})
    order = {"EXACT": 0, "LIKELY": 1, "POSSIBLE": 2}
    return sorted(out, key=lambda m: order[m["match"]])


def find_company(companies: list[dict], name: str, website: str = "") -> dict | None:
    target = norm_company(name)
    host = urlsplit(canonical_url(website)).netloc if website else ""
    for company in companies:
        if target and norm_company(company.get("name", "")) == target:
            return company
        if host and urlsplit(canonical_url(company.get("website", ""))).netloc == host:
            return company
    return None


def find_contact(contacts: list[dict], name: str, company_id: str, linkedin_url: str = "") -> dict | None:
    lk = canonical_url(linkedin_url) if linkedin_url else ""
    for contact in contacts:
        if lk and canonical_url(contact.get("linkedin_url", "")) == lk:
            return contact
        if contact.get("company_id") == company_id and norm_company(contact.get("name", "")) == norm_company(name):
            return contact
    return None
