"""How the data of a module is distributed over the metadata.

Every dimension has a fixed, ordered list of categories, so that a category keeps
its colour on every page. Two kinds of dimension:

conversation   each conversation has one value. Counted: conversations,
               recording hours, linguistic tokens.
speaker        a conversation has several speakers, so it cannot be split by these.
               Counted: speakers, speaking time (sum of the durations of their
               units; overlapping speech counts for each), tokens they produced.
"""
import re

NA, NOT_COLLECTED, OTHER = "Not available", "Not collected", "Other"

NORTH = {"piemonte", "valle-d-aosta", "lombardia", "trentino-alto-adige", "veneto",
         "friuli-venezia-giulia", "liguria", "emilia-romagna"}
CENTRE = {"toscana", "umbria", "marche", "lazio"}
SOUTH = {"abruzzo", "molise", "campania", "puglia", "basilicata", "calabria", "sicilia", "sardegna"}


def present(value):
    return (value or "").strip() not in ("", "_", "N/A", "unknown")


def number(value):
    m = re.search(r"\d+", value or "")
    return int(m[0]) if m else None


def conversation_type(v):
    return {"semistructured-interview": "Semi-structured interview", "free-conversation": "Free conversation",
            "office-hours": "Office hours", "lecture": "Lecture", "exam": "Exam"}.get(v.split(":")[0], OTHER)


def year(v):
    n = number(v)
    return NA if n is None else "Up to 2019" if n <= 2019 else "2020–2022" if n <= 2022 else "2023 onwards"


def size(v):
    n = number(v)
    return NA if n is None else "1" if n <= 1 else str(n) if n < 5 else "5 or more"


def languages(v):
    found = {x.strip() for x in v.split(";")}
    dialect, other = "dialect" in found, "other" in found
    return ("Dialect and other" if dialect and other else "With dialect" if dialect
            else "With another language" if other else "Italian only")


def age(v):
    if v.startswith("over"):
        return "Over 60"
    n = number(v)
    return NA if n is None else "Up to 25" if n <= 25 else "26–40" if n <= 40 else "41–60" if n <= 60 else "Over 60"


def occupation(v):
    return {"0-Students": "Students", "2-Professionals": "Professionals", "0-Retired": "Retired",
            "5-Service-Workers": "Service workers", "3-Technicians": "Technicians",
            "0-Unemployed": "Unemployed"}.get(v, OTHER)


def study(v):
    return {"primary-school": "Primary or middle school", "middle-school": "Primary or middle school",
            "liceo-diploma": "Upper secondary diploma", "technical-vocational-diploma": "Upper secondary diploma",
            "university-degree-ongoing": "University ongoing", "university-degree": "Degree or PhD",
            "phd": "Degree or PhD", "foreign-diploma": "Foreign diploma"}.get(v, NA)


def area(v):
    region = v.split(":")[0].strip().lower()
    if region == "estero":
        return "Abroad"
    if region in NORTH:
        return "North"
    if region in CENTRE:
        return "Centre"
    if region in SOUTH:
        return "South and islands"
    # some releases give the country itself for people born abroad
    return "Abroad"


# key: (title, kind, metadata column, mapping, categories in colour order, ordered?)
DIMENSIONS = {
    "type": ("Type of interaction", "conversation", "type", conversation_type,
             ["Semi-structured interview", "Free conversation", "Office hours", "Lecture", "Exam"], False),
    "year": ("Year of collection", "conversation", "year", year,
             ["Up to 2019", "2020–2022", "2023 onwards"], True),
    "size": ("Speakers per conversation", "conversation", "participants-number", size,
             ["1", "2", "3", "4", "5 or more"], True),
    "point": ("Collection point", "conversation", "collection-point",
              lambda v: {"BO": "Bologna", "TO": "Turin"}.get(v, "Elsewhere"),
              ["Bologna", "Turin", "Elsewhere"], False),
    "macro-region": ("Macro-region of collection", "conversation", "macro-region",
                     lambda v: {"north": "North", "nord": "North", "centre": "Centre",
                                "south": "South and islands"}.get(v, NA),
                     ["North", "Centre", "South and islands"], False),
    "languages": ("Languages in the conversation", "conversation", "languages", languages,
                  ["Italian only", "With dialect", "With another language", "Dialect and other"], False),
    "community": ("Community", "conversation", "community", str.capitalize,
                  ["Moroccan", "Romanian", "Peruvian", "Bengali", "Chinese", "Ukrainian"], False),
    "gender": ("Gender", "speaker", "gender", lambda v: {"F": "F", "M": "M"}.get(v, NA), ["F", "M"], False),
    "age": ("Age", "speaker", "age-range", age, ["Up to 25", "26–40", "41–60", "Over 60"], True),
    "occupation": ("Occupation", "speaker", "occupation", occupation,
                   ["Students", "Professionals", "Retired", "Service workers", "Technicians", "Unemployed"], False),
    "study": ("Level of education", "speaker", "study-level", study,
              ["Primary or middle school", "Upper secondary diploma", "University ongoing",
               "Degree or PhD", "Foreign diploma"], False),
    "birth-area": ("Area of birth", "speaker", "birth-region", area,
                   ["North", "Centre", "South and islands", "Abroad"], False),
    "school-area": ("Area of schooling", "speaker", "school-region", area,
                    ["North", "Centre", "South and islands", "Abroad"], False),
}


def categorise(dimension, row):
    _, _, column, mapping, _, _ = DIMENSIONS[dimension]
    if column not in row:
        return NOT_COLLECTED
    return mapping(row[column].strip()) if present(row[column]) else NA


def balance(conversations, participants, usage, seconds_of):
    """usage: {(conversation, speaker): [speaking seconds, tokens]}."""
    out = {}
    people = {p["code"]: p for p in participants}
    for key, (_, kind, column, *_) in DIMENSIONS.items():
        rows = conversations if kind == "conversation" else participants
        if not rows or column not in rows[0]:
            continue
        cells = {}

        def cell(category):
            return cells.setdefault(category, [0, 0.0, 0])  # count, seconds, tokens

        if kind == "conversation":
            tokens = {}
            for (code, _), (_, n) in usage.items():
                tokens[code] = tokens.get(code, 0) + n
            for row in conversations:
                c = cell(categorise(key, row))
                c[0] += 1
                c[1] += seconds_of(row.get("duration", ""))
                c[2] += tokens.get(row["code"], 0)
        else:
            from_speaker = {code: categorise(key, row) for code, row in people.items()
                            if set(code) != {"?"} and code != "environment"}
            for category in from_speaker.values():
                cell(category)[0] += 1
            for (_, speaker), (spoken, n) in usage.items():
                if speaker == "environment":
                    continue
                c = cell(from_speaker.get(speaker, NA))
                c[1] += spoken
                c[2] += n
        out[key] = {k: [v[0], round(v[1]), v[2]] for k, v in cells.items()}
    return out
