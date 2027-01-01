"""Stateless triage of reviewed job facts. A pass never authorizes submission."""
import re
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo


def hours_to_ist(on_date, start, end, timezone):
    zone = ZoneInfo(timezone)
    first, last = [datetime.fromisoformat(f"{on_date}T{x}") for x in (start, end)]
    if last <= first:
        last += timedelta(days=1)

    def convert(local):
        aware = local.replace(tzinfo=zone)
        if aware.utcoffset() != aware.replace(fold=1).utcoffset():
            raise ValueError("Confirm ambiguous or nonexistent local time")
        return aware.astimezone(ZoneInfo("Asia/Kolkata")).isoformat(timespec="minutes")

    return {"start": convert(first), "end": convert(last)}


def plan_followup(sent_on, initial_send_confirmed, reply_received, today=None,
                  delay_days=3, followups_sent=0):
    if delay_days not in (3, 4):
        raise ValueError("Use three or four calendar days")
    if reply_received is True:
        return {"status": "CANCELLED", "due_on": None}
    if followups_sent:
        return {"status": "ALREADY_SENT", "due_on": None}
    if (initial_send_confirmed is not True or not sent_on or reply_received is not False
            or followups_sent != 0):
        return {"status": "UNKNOWN", "due_on": None}
    current = date.fromisoformat(str(today)) if today else datetime.now(ZoneInfo("Asia/Kolkata")).date()
    sent = date.fromisoformat(str(sent_on))
    if current < sent:
        return {"status": "UNKNOWN", "due_on": None}
    due = sent + timedelta(days=delay_days)
    return {"status": "DUE" if current >= due else "SCHEDULED", "due_on": due.isoformat()}


def norm(value):
    return " ".join(re.sub(r"[-_]", " ", str(value or "").casefold()).split())


def geography(job, flags):
    country, mode, region = map(lambda k: norm(job.get(k)), ("country", "work_mode", "region"))
    if country in ("uae", "united arab emirates", "ae"):
        flags.append("UAE_REVIEW")
        return "UNKNOWN"
    if region in ("africa", "middle east") or country in (
        "saudi arabia", "south africa", "egypt", "ivory coast", "burkina faso", "cape verde",
        "central african republic", "equatorial guinea", "guinea bissau", "sierra leone",
        "south sudan", "dr congo", "democratic republic of the congo", "sao tome and principe",
        "western sahara", "eswatini", "republic of the congo"
    ) or country in (
        "algeria angola benin botswana burundi cameroon chad comoros congo djibouti eritrea "
        "ethiopia gabon gambia ghana guinea kenya lesotho liberia libya madagascar malawi mali "
        "mauritania mauritius morocco mozambique namibia niger nigeria rwanda senegal seychelles "
        "somalia sudan tanzania togo tunisia uganda zambia zimbabwe bahrain iran iraq israel "
        "jordan kuwait lebanon oman palestine qatar syria turkey yemen"
    ).split():
        return "FAIL"
    if not country or mode not in ("remote", "hybrid", "onsite", "on site"):
        return "UNKNOWN"
    if country in ("india", "in"):
        city = norm(job.get("city"))
        if mode != "remote":
            if not city:
                return "UNKNOWN"
            return "PASS" if city in ("bengaluru", "bangalore") else "FAIL"
    if mode == "remote":
        allowed = job.get("remote_eligible_countries")
        if allowed:
            if not isinstance(allowed, (list, tuple, set)):
                return "UNKNOWN"
            if not {"india", "in", "worldwide", "global"} & set(map(norm, allowed)):
                return "FAIL"
        elif country not in ("india", "in"):
            return "UNKNOWN"
        return "PASS"
    sponsor = norm(job.get("sponsorship"))
    if sponsor in ("no", "unavailable", "not offered", "denied", "none"):
        return "FAIL"
    if region not in ("europe", "western") and country not in (
        "us", "usa", "united states", "united states of america", "canada", "uk", "united kingdom",
        "australia", "new zealand", "czech republic", "san marino", "north macedonia"
    ) and country not in (
        "ireland germany france netherlands belgium italy spain portugal switzerland austria sweden "
        "denmark finland norway poland greece iceland estonia latvia lithuania romania croatia "
        "czechia hungary luxembourg malta slovakia slovenia bulgaria serbia ukraine"
    ).split():
        return "UNKNOWN"
    return "PASS" if sponsor == "confirmed" else "UNKNOWN"


def assess_job(job, cfg):
    gates, flags = {}, []
    exclusions = cfg["exclusions"]

    def check(key, result):
        gates[key] = {"result": result}

    check("geography", geography(job, flags))
    hours = job.get("us_working_hours")
    international = norm(job.get("country")) not in ("india", "in")
    if hours is True:
        flags.append("US_HOURS_REVIEW")
        check("hours", "PASS" if job.get("hours_ist") and job.get("hours_user_confirmed") is True else "UNKNOWN")
    elif international and norm(job.get("work_mode")) == "remote" and hours is not False:
        check("hours", "UNKNOWN")

    years = job.get("min_years")
    maximum = cfg.get("experience", {}).get("accepted_up_to_years", 2)
    check("experience", "PASS" if type(years) in (int, float) and 0 <= years <= maximum else "UNKNOWN")
    kind = norm(job.get("employment_type")).upper().replace(" ", "_")
    accepted = cfg.get("employment", {}).get("accepted", ("FULL_TIME", "PART_TIME", "CONTRACT", "CONTRACT_TO_HIRE"))
    if job.get("freelance") is True or kind in ("INTERNSHIP", "FREELANCE_GIG", "FREELANCE", "INTERN"):
        check("employment", "FAIL")
    elif kind not in accepted or (kind.startswith("CONTRACT") and job.get("freelance") is not False):
        check("employment", "UNKNOWN")
    else:
        check("employment", "PASS")
    role = job.get("primary_role_excluded")
    check("role", "FAIL" if role is True else "PASS" if role is False else "UNKNOWN")
    for field, group in (("industries", "industries"), ("company_type", "company_types"),
                         ("description_flags", "schedule_keywords")):
        value = job.get(field)
        keywords = list(exclusions[group])
        if field == "description_flags":
            keywords.extend(["six day", "seven day", "7 day", "7 days", "6 days", "6 day", "night shift"])
        items = value if isinstance(value, list) else [value]
        hit = any(re.search(r"\b" + re.escape(norm(word)) + r"\b", norm(item))
                  for item in items for word in keywords)
        missing = value is None or value == "" or norm(value) in ("unknown", "unverified")
        check(field, "FAIL" if hit else "UNKNOWN" if missing else "PASS")
    results = {gate["result"] for gate in gates.values()}
    overall = next(x for x in ("FAIL", "UNKNOWN", "PASS") if x in results)
    return {"overall": overall, "gates": gates, "flags": flags}
