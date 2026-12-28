#!/usr/bin/env python3
"""Build the dependency-free SecPaper site data from repository caches."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import itertools
import json
import re
import unicodedata
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "papers" / "index.jsonl"
WEEKLY_ROOT = ROOT / "weekly"
VIEWPOINTS_PATH = ROOT / "industry" / "viewpoints.json"
VIEWPOINT_SOURCES_PATH = ROOT / "industry" / "sources.json"
GRAPH_PATH = ROOT / "papers" / "academic_graph.json"
TAXONOMY_PATH = ROOT / "papers" / "topic_taxonomy.json"
ENTITY_REGISTRY_PATH = ROOT / "papers" / "entity_registry.json"
EASYCATCH_PATH = ROOT / "papers" / "easycatch.json"
OUTPUT_PATH = ROOT / "site" / "data.js"
README_PATH = ROOT / "README.md"
README_DISTRIBUTION_START = "<!-- secpaper-distribution:start -->"
README_DISTRIBUTION_END = "<!-- secpaper-distribution:end -->"

# Easycatch is authored from the paper during close reading. This field hash only
# detects when the structured reading notes changed and need a paper-level review.
EASYCATCH_SOURCE_FIELDS = ("question", "method", "method_example", "evidence", "limitations")


def easycatch_source_hash(details: dict[str, Any]) -> str:
    source = {key: details.get(key, "") for key in EASYCATCH_SOURCE_FIELDS}
    return hashlib.sha256(json.dumps(source, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def validated_easycatch(paper_id: str, details: dict[str, Any], entries: dict) -> list[str]:
    entry = entries.get(paper_id)
    if not isinstance(entry, dict):
        raise ValueError(f"{paper_id}: missing Easycatch; follow skills/secpaper-easycatch/SKILL.md")
    version = entry.get("skill_version")
    if type(version) is not int or not 1 <= version <= 5:
        raise ValueError(f"{paper_id}: unsupported Easycatch skill_version {version!r}")
    paragraphs = entry.get("paragraphs")
    expected = 3 if version == 5 else 2
    if (not isinstance(paragraphs, list) or len(paragraphs) != expected
            or any(not isinstance(p, str) or not p.strip() for p in paragraphs)):
        count = "three" if version == 5 else "two"
        raise ValueError(f"{paper_id}: Easycatch requires {count} nonempty paragraphs")
    if version == 5:
        turns = entry.get("dialogue")
        speakers = {"主持人", "小林", "研究员"}
        if not isinstance(turns, list) or not turns:
            raise ValueError(f"{paper_id}: Easycatch v5 requires dialogue")
        seen = set()
        for i, turn in enumerate(turns, start=1):
            if (not isinstance(turn, dict) or not isinstance(turn.get("speaker"), str)
                    or turn["speaker"] not in speakers | {"图表"}
                    or not isinstance(turn.get("text"), str) or not turn["text"].strip()):
                raise ValueError(f"{paper_id}: invalid Easycatch dialogue turn {i}")
            seen.add(turn["speaker"])
        if not speakers <= seen:
            raise ValueError(f"{paper_id}: incomplete Easycatch dialogue, missing {sorted(speakers - seen)}")
    elif "dialogue" in entry:
        raise ValueError(f"{paper_id}: Easycatch dialogue requires skill_version 5")
    if entry.get("source_sha256") != easycatch_source_hash(details):
        raise ValueError(
            f"{paper_id}: stale Easycatch; return to the paper and review changed reading fields "
            "before updating its text and hash"
        )
    if not isinstance(entry.get("revision"), int) or entry["revision"] < 1:
        raise ValueError(f"{paper_id}: Easycatch requires a positive revision")
    return paragraphs

FIELD_ALIASES = {
    "方向": "direction",
    "关键词": "keywords",
    "名词解释": "glossary",
    "作者与单位": "author_affiliations",
    "单位与作者": "author_affiliations",
    "出处与状态": "venue_status",
    "公开或更新时间": "public_date",
    "标识符": "original_links",
    "原文链接": "original_links",
    "列表导读": "intro",
    "证据出处": "evidence_links",
    "核心问题": "question",
    "方法与贡献": "method",
    "方法示例": "method_example",
    "实验与证据": "evidence",
    "局限与风险": "limitations",
    "实践关系": "practice",
    "推荐理由": "recommendation",
    "事实与主张边界": "claim_boundary",
}

TOP_VENUE_GROUPS = {
    "security": {
        "label": "网络与信息安全",
        "signals": ("usenix security", "ieee s&p", "ieee symposium on security and privacy",
                    "acm ccs", "computer and communications security", "ndss"),
    },
    "software": {
        "label": "软件工程与系统",
        "signals": ("icse", "fse", "ase", "issta"),
    },
    "ai": {
        "label": "人工智能",
        "signals": ("neurips", "icml", "aaai", "ijcai", "acl", "cvpr"),
    },
}

# Canonical conference-series labels used by the visitor-facing source chart.
# Eligible full-paper track qualifiers remain in ``venues`` for paper details.
# Workshop records remain internal and never inherit the parent conference label.
VENUE_SERIES_PATTERNS = (
    ("USENIX Security", (r"\busenix security\b",)),
    ("IEEE S&P", (r"\bieee s&p\b", r"\bieee symposium on security and privacy\b")),
    ("CCS", (r"\bacm ccs\b", r"\bcomputer and communications security\b", r"\bccs\b")),
    ("NDSS", (r"\bndss\b",)),
    ("ICSE", (r"\bicse\b",)),
    ("FSE", (r"\bfse\b",)),
    ("ASE", (r"\base\b",)),
    ("ISSTA", (r"\bissta\b",)),
    ("NeurIPS", (r"\bneurips\b", r"\bneural information processing systems\b")),
    ("ICML", (r"\bicml\b",)),
    ("AAAI", (r"\baaai\b",)),
    ("IJCAI", (r"\bijcai\b",)),
    ("ACL", (r"\bacl\b",)),
    ("CVPR", (r"\bcvpr\b",)),
)


def normalize_title(value: str) -> str:
    value = value.casefold().replace("’", "'").replace("–", "-").replace("—", "-")
    return " ".join(re.findall(r"[\w]+", value, flags=re.UNICODE))


def venue_series_name(venues: list[str]) -> str:
    """Collapse tracks and aliases into one conference-series display label."""
    primary = str((venues or ["其他 / 未标注"])[0] or "其他 / 未标注").strip()
    normalized = primary.casefold()
    if re.search(r"\b(?:workshop|findings|short paper|demo)\b", normalized):
        return re.sub(r"\s+(?:19|20)\d{2}\b", "", primary).strip()
    for label, patterns in VENUE_SERIES_PATTERNS:
        if any(re.search(pattern, normalized) for pattern in patterns):
            return label
    return re.sub(r"\s+(?:19|20)\d{2}\b", "", primary).strip()


def text_only(value: str) -> str:
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"\*\*([^*]+)\*\*", r"\1", value)
    value = value.replace("`", "")
    return re.sub(r"\s+", " ", value).strip()


def extract_links(value: str) -> list[dict[str, str]]:
    links = [
        {"label": text_only(label), "url": url}
        for label, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", value)
    ]
    if links:
        return links
    return [
        {"label": "原文", "url": url}
        for url in re.findall(r"https?://[^\s；]+", value)
    ]


def parse_glossary(value: str | list[str], source: str) -> list[dict[str, str]]:
    entries = []
    seen_terms = set()
    raw_entries = value if isinstance(value, list) else value.split("；")
    for raw_entry in raw_entries:
        raw_entry = raw_entry.strip()
        if not raw_entry:
            continue
        term, separator, definition = raw_entry.partition("：")
        if not separator or not term.strip() or not definition.strip():
            raise ValueError(f"{source}: glossary entry must use '术语：解释': {raw_entry!r}")
        normalized_term = term.strip().casefold()
        if normalized_term in seen_terms:
            raise ValueError(f"{source}: duplicate glossary term {term.strip()!r}")
        seen_terms.add(normalized_term)
        entries.append({"term": term.strip(), "definition": definition.strip()})
    if not 1 <= len(entries) <= 5:
        raise ValueError(f"{source}: glossary must contain 1-5 entries, found {len(entries)}")
    return entries


def validate_public_date(value: str, source: str) -> None:
    """Keep discovery notes separate from the public version timeline."""
    entry_pattern = re.compile(
        r"^\d{4}(?:-\d{2}(?:-\d{2})?)?(?: \d{2}:\d{2})? "
        r"(?:预印版本|正式发表)$"
    )
    entries = [entry.strip() for entry in value.split("；") if entry.strip()]
    if not entries or any(not entry_pattern.fullmatch(entry) for entry in entries):
        raise ValueError(
            f"{source}: public date must use '时间 预印版本' or "
            f"'时间 正式发表': {value!r}"
        )


def card_publication_date(
    public_timeline: str,
    status: str,
    venues: list[str],
) -> dict[str, str]:
    """Choose a public-facing paper date without exposing ingestion metadata."""
    entries = re.findall(
        r"(\d{4}(?:-\d{2}(?:-\d{2})?)?(?: \d{2}:\d{2})?) "
        r"(预印版本|正式发表)",
        public_timeline,
    )
    status_text = status.casefold()
    is_accepted = "accepted" in status_text or "prepublication" in status_text
    preferred_label = "正式发表" if is_accepted else "预印版本"
    preferred = [date_value for date_value, label in entries if label == preferred_label]
    if preferred:
        return {"value": preferred[-1], "label": preferred_label}

    if is_accepted:
        venue_year = re.search(r"\b((?:19|20)\d{2})\b", " ".join(venues))
        if venue_year:
            return {"value": venue_year.group(1), "label": "接收年份"}

    fallback = [date_value for date_value, label in entries if label == "预印版本"]
    return {
        "value": fallback[-1] if fallback else "",
        "label": "预印版本" if fallback else "",
    }


def load_index() -> list[dict[str, Any]]:
    papers = []
    for line_number, raw in enumerate(INDEX_PATH.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            papers.append(json.loads(raw))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{INDEX_PATH}:{line_number}: {exc}") from exc
    return papers


def parse_weekly_cache() -> dict[str, dict[str, Any]]:
    cached: dict[str, dict[str, Any]] = {}
    heading = re.compile(r"^###\s+\d+\.\s+(.+?)\s*$", re.MULTILINE)
    section_boundary = re.compile(r"^ {0,3}#{1,3}(?:[ \t]|$)")
    field_line = re.compile(r"^-\s+\*\*(.+?)\*\*：\s*(.*)$")
    list_item = re.compile(r"^\s{2,}-\s+(.+?)\s*$")

    for path in sorted([*WEEKLY_ROOT.glob("*/*.md"), *(ROOT / "foundations").glob("*.md")]):
        content = path.read_text(encoding="utf-8")
        matches = list(heading.finditer(content))
        for index, match in enumerate(matches):
            title = text_only(match.group(1))
            end = matches[index + 1].start() if index + 1 < len(matches) else len(content)
            block = content[match.end():end]
            fields: dict[str, Any] = {
                "cache_path": path.relative_to(ROOT).as_posix(),
                "week": path.stem,
            }
            current_key = ""
            for raw_line in block.splitlines():
                # The last paper can be followed by unnumbered weekly sections.
                if section_boundary.match(raw_line):
                    break
                found = field_line.match(raw_line)
                if found:
                    label, value = found.groups()
                    current_key = FIELD_ALIASES.get(label.strip(), "")
                    if current_key:
                        fields[current_key] = (
                            extract_links(value)
                            if current_key in ("original_links", "evidence_links")
                            else text_only(value)
                        )
                elif current_key and (item := list_item.match(raw_line)):
                    item_text = text_only(item.group(1))
                    if current_key == "glossary":
                        existing = fields.get(current_key)
                        fields[current_key] = [
                            *(existing if isinstance(existing, list) else []),
                            item_text,
                        ]
                    else:
                        existing = fields.get(current_key, "")
                        fields[current_key] = "；".join(filter(None, (existing, item_text)))
                elif current_key and raw_line.strip() and not raw_line.startswith(("#", "-", "|")):
                    if isinstance(fields.get(current_key), str):
                        fields[current_key] += " " + text_only(raw_line)
            if fields.get("glossary"):
                fields["glossary"] = parse_glossary(
                    fields["glossary"],
                    f"{path.relative_to(ROOT)}: {title}",
                )
            validate_public_date(
                fields.get("public_date", ""),
                f"{path.relative_to(ROOT)}: {title}",
            )
            cached[normalize_title(title)] = fields
    return cached


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def choose_theme(paper: dict[str, Any], taxonomy: dict[str, Any]) -> tuple[str, str]:
    domains = {item["id"]: item for item in taxonomy["domains"]}
    override = taxonomy.get("primary_domain_overrides", {}).get(paper["id"])
    if override:
        if override not in domains:
            raise ValueError(f"{TAXONOMY_PATH}: unknown domain {override!r} for {paper['id']}")
        return override, domains[override]["label"]

    topic_set = set(paper.get("topics", []))
    matches = [
        domain for domain in taxonomy["domains"]
        if topic_set & set(domain.get("signals", []))
    ]
    if len(matches) != 1:
        raise ValueError(
            f"{paper['id']}: primary domain is ambiguous or missing; "
            f"add it to primary_domain_overrides"
        )
    return matches[0]["id"], matches[0]["label"]


def iso_week(date_value: str) -> str:
    date = dt.date.fromisoformat(date_value)
    year, week, _ = date.isocalendar()
    return f"{year}-W{week:02d}"


def normalize_person_name(value: str) -> str:
    value = re.sub(r"\([^)]*\)", "", value)
    value = "".join(
        char for char in unicodedata.normalize("NFKD", value)
        if not unicodedata.combining(char)
    )
    return "".join(char for char in normalize_title(value) if char.isalnum())


def registry_lookup(registry: dict[str, Any], section: str) -> dict[str, dict[str, Any]]:
    records = registry.get(section, {})
    # Canonical source keys must win over display-name and alias collisions. This
    # lets an existing exact-name entity remain stable when a same-name scholar
    # is added under a qualified key and selected via a paper-level override.
    lookup: dict[str, dict[str, Any]] = dict(records)
    for record in records.values():
        for alias in [record.get("display_name", ""), *(record.get("aliases") or [])]:
            if alias:
                lookup.setdefault(alias, record)
    return lookup


def institution_roots(registry: dict[str, Any]) -> dict[str, dict[str, Any]]:
    records = {item["id"]: item for item in registry.get("institutions", {}).values()}
    roots = {}
    for institution_id, item in records.items():
        seen = {institution_id}
        current = item
        while current.get("parent_id"):
            parent_id = current["parent_id"]
            if parent_id not in records or parent_id in seen:
                raise ValueError(f"Invalid institution parent chain: {institution_id} -> {parent_id}")
            if not re.match(r"^https?://", current.get("parent_source", "")):
                raise ValueError(f"Institution parent needs evidence: {current['id']}")
            parent = records[parent_id]
            if current.get("country_code") != parent.get("country_code"):
                raise ValueError(f"Cross-country institution merge requires separate geography: {institution_id}")
            seen.add(parent_id)
            current = parent
        roots[institution_id] = current
    return roots


def validate_entity_registry(registry: dict[str, Any]) -> None:
    """Fail closed on incomplete or unsupported public entity metadata."""
    for source_name, record in registry.get("institutions", {}).items():
        missing = {"id", "display_name", "language"} - set(record)
        if missing:
            raise ValueError(
                f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: institution "
                f"{source_name!r} missing {sorted(missing)}"
            )
    for source_name, record in registry.get("scholars", {}).items():
        missing = {"id", "display_name", "publication_name", "language"} - set(record)
        if missing:
            raise ValueError(
                f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: scholar "
                f"{source_name!r} missing {sorted(missing)}"
            )
        for field in ("homepage", "source"):
            value = record.get(field, "")
            if value and not re.match(r"^https?://", value):
                raise ValueError(
                    f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: scholar "
                    f"{source_name!r} has invalid {field} URL"
                )
        if (
            str(record["language"]).startswith("zh")
            and record["display_name"] != record["publication_name"]
            and not record.get("source")
        ):
            raise ValueError(
                f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: translated scholar "
                f"{source_name!r} requires a verification source"
            )
    institution_roots(registry)
    scholars = registry.get("scholars", {})
    for paper_id, overrides in registry.get("paper_scholar_overrides", {}).items():
        if not isinstance(overrides, dict):
            raise ValueError(
                f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: scholar overrides for "
                f"{paper_id!r} must be an object"
            )
        for publication_name, scholar_key in overrides.items():
            if scholar_key not in scholars:
                raise ValueError(
                    f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: scholar override "
                    f"{paper_id!r}/{publication_name!r} references unknown key {scholar_key!r}"
                )
            if normalize_person_name(scholars[scholar_key]["publication_name"]) != normalize_person_name(publication_name):
                raise ValueError(
                    f"{ENTITY_REGISTRY_PATH.relative_to(ROOT)}: scholar override "
                    f"{paper_id!r}/{publication_name!r} has a mismatched publication name"
                )


def parse_affiliations(
    value: str,
    registry: dict[str, Any],
    paper_authors: list[str] | None = None,
    paper_id: str = "",
) -> list[dict[str, Any]]:
    """Parse, normalize and validate the institution-first weekly format."""
    rows = []
    institution_lookup = registry_lookup(registry, "institutions")
    scholar_lookup = registry_lookup(registry, "scholars")
    scholar_overrides = registry.get("paper_scholar_overrides", {}).get(paper_id, {})
    paper_author_keys = {normalize_person_name(item) for item in (paper_authors or [])}
    for raw in re.split(r"[；\n]+", value or ""):
        raw = raw.strip()
        if not raw or "：" not in raw:
            continue
        institution, author_text = raw.split("：", 1)
        institution = institution.strip()
        institution_record = institution_lookup.get(institution)
        if not institution_record:
            raise ValueError(
                f"Unregistered institution {institution!r}; "
                f"add a verified entry to {ENTITY_REGISTRY_PATH.relative_to(ROOT)}"
            )
        source_authors = [
            item.strip()
            for item in re.split(r"[、,]", author_text)
            if item.strip()
        ]
        authors = []
        for source_author in source_authors:
            override_key = scholar_overrides.get(source_author)
            record = (
                registry.get("scholars", {}).get(override_key, {})
                if override_key
                else scholar_lookup.get(source_author, {})
            )
            publication_name = record.get("publication_name") or source_author
            if paper_author_keys and normalize_person_name(publication_name) not in paper_author_keys:
                # A canonical display name can resolve to another verified spelling
                # of the same stable entity after affiliation text is normalized.
                matched_name = next((
                    item["publication_name"]
                    for item in registry.get("scholars", {}).values()
                    if record.get("id") and item.get("id") == record["id"]
                    and normalize_person_name(item["publication_name"]) in paper_author_keys
                ), None)
                if not matched_name:
                    raise ValueError(
                        f"Affiliation author {source_author!r} does not match the paper author list"
                    )
                publication_name = matched_name
            authors.append({
                "id": record.get("id") or f"scholar:{normalize_person_name(source_author)}",
                "name": record.get("display_name") or source_author,
                "publication_name": publication_name,
                "homepage": record.get("homepage", ""),
                "profile_source": record.get("source", ""),
            })
        if authors:
            rows.append({
                "institution_id": institution_record["id"],
                "institution": institution_record["display_name"],
                "authors": authors,
            })
    return rows


def format_affiliations(rows: list[dict[str, Any]]) -> str:
    return "；".join(
        f"{row['institution']}：{'、'.join(author['name'] for author in row['authors'])}"
        for row in rows
    )


def accepted_venue_group(paper: dict[str, Any]) -> str | None:
    if paper.get("status") != "accepted" or paper.get("ccf_exclusion"):
        return None
    catalog = load_json(ROOT / "papers" / "ccf_a_sources.json")
    for venue in matching_ccf_venues(paper, catalog):
        if venue['kind'] == 'conference':
            return {'software_systems': 'software'}.get(venue.get('group'), venue.get('group'))
    return None


def publication_year(paper: dict[str, Any]) -> int:
    venue_text = " ".join(paper.get("venues") or [])
    match = re.search(r"\b((?:19|20)\d{2})\b", venue_text)
    if match:
        return int(match.group(1))
    return int(str(paper.get("first_seen", dt.date.today().isoformat()))[:4])


def build_academic_graph(
    papers: list[dict[str, Any]],
    registry: dict[str, Any],
) -> dict[str, Any]:
    roots = institution_roots(registry)
    country_codes = {item["id"]: item.get("country_code", "")
                     for item in registry.get("institutions", {}).values()}
    institutions: dict[str, dict[str, Any]] = {}
    scholars: dict[str, dict[str, Any]] = {}
    collaborations: dict[tuple[str, str], dict[str, Any]] = {}
    publications = []

    for paper in papers:
        affiliations = parse_affiliations(
            paper.get("details", {}).get("author_affiliations", ""),
            registry,
            paper.get("authors", []),
            paper.get("id", ""),
        )
        if not affiliations:
            continue
        affiliations = [
            {**row, "source_institution": row["institution"],
             "institution_id": roots[row["institution_id"]]["id"],
             "institution": roots[row["institution_id"]]["display_name"]}
            for row in affiliations
        ]
        year = publication_year(paper)
        venue_group = accepted_venue_group(paper)
        affiliated_author_ids = list(dict.fromkeys(
            author["id"] for row in affiliations for author in row["authors"]
        ))
        author_id_by_publication_name = {
            normalize_person_name(author["publication_name"]): author["id"]
            for row in affiliations
            for author in row["authors"]
        }
        publication_author_ids = list(dict.fromkeys(
            author_id_by_publication_name[normalize_person_name(author)]
            for author in paper.get("authors", [])
            if normalize_person_name(author) in author_id_by_publication_name
        ))
        publication_author_ids.extend(
            author_id for author_id in affiliated_author_ids
            if author_id not in publication_author_ids
        )
        publication = {
            "id": paper["id"],
            "title": paper["title"],
            "year": year,
            "venue": (paper.get("venues") or [""])[0],
            "venue_group": venue_group,
            "status": paper.get("status", ""),
            "first_seen": paper.get("first_seen", ""),
            "url": paper.get("primary_url") or ((paper.get("urls") or [""])[0]),
            "institutions": list(dict.fromkeys(
                row["institution_id"] for row in affiliations
            )),
            "authors": publication_author_ids,
        }
        publications.append(publication)

        scored_institutions: set[str] = set()
        scored_scholars: set[str] = set()
        for row in affiliations:
            institution_id = row["institution_id"]
            institution_name = row["institution"]
            entry = institutions.setdefault(institution_id, {
                "id": institution_id,
                "name": institution_name,
                "country_code": country_codes.get(institution_id, ""),
                "affiliation_names": set(),
                "papers": set(),
                "scholars": set(),
                "annual_scores": {},
            })
            entry["affiliation_names"].add(row["source_institution"])
            entry["papers"].add(paper["id"])
            entry["scholars"].update(author["name"] for author in row["authors"])
            if venue_group and institution_id not in scored_institutions:
                annual = entry["annual_scores"].setdefault(str(year), {
                    "security": 0,
                    "software": 0,
                    "ai": 0,
                    "total": 0,
                })
                annual[venue_group] += 1
                annual["total"] += 1
                scored_institutions.add(institution_id)

            for author in row["authors"]:
                author_id = author["id"]
                scholar = scholars.setdefault(author_id, {
                    "id": author_id,
                    "name": author["name"],
                    "publication_name": author["publication_name"],
                    "homepage": author["homepage"],
                    "profile_source": author["profile_source"],
                    "institutions": set(),
                    "papers": set(),
                    "annual_scores": {},
                })
                if author["homepage"] and not scholar["homepage"]:
                    scholar["homepage"] = author["homepage"]
                    scholar["profile_source"] = author["profile_source"]
                scholar["institutions"].add(institution_name)
                scholar["papers"].add(paper["id"])
                if venue_group and author_id not in scored_scholars:
                    annual = scholar["annual_scores"].setdefault(str(year), {
                        "security": 0,
                        "software": 0,
                        "ai": 0,
                        "total": 0,
                    })
                    annual[venue_group] += 1
                    annual["total"] += 1
                    scored_scholars.add(author_id)

        institution_ids = sorted({row["institution_id"] for row in affiliations})
        for left, right in itertools.combinations(institution_ids, 2):
            edge = collaborations.setdefault((left, right), {
                "source": left,
                "target": right,
                "papers": [],
            })
            edge["papers"].append({
                "id": paper["id"],
                "year": year,
                "venue_group": venue_group,
            })

    publication_lookup = {item["id"]: item for item in publications}

    def finalize_node(node: dict[str, Any], collection_key: str) -> dict[str, Any]:
        annual_scores = node["annual_scores"]
        result = {
            **node,
            collection_key: sorted(node[collection_key]),
            "papers": sorted(node["papers"]),
            "verified_score": sum(item["total"] for item in annual_scores.values()),
        }
        if "affiliation_names" in node:
            result["affiliation_names"] = sorted(node["affiliation_names"])
        if collection_key == "institutions":
            recent_papers = sorted(
                (publication_lookup[paper_id] for paper_id in node["papers"]),
                key=lambda item: (item.get("first_seen", ""), item["year"], item["title"]),
                reverse=True,
            )[:3]
            result["recent_papers"] = [
                {
                    "id": paper["id"],
                    "title": paper["title"],
                    "year": paper["year"],
                    "venue": paper["venue"],
                    "url": paper["url"],
                }
                for paper in recent_papers
            ]
        return result

    institution_rows = [
        finalize_node(node, "scholars")
        for node in institutions.values()
    ]
    scholar_rows = [
        finalize_node(node, "institutions")
        for node in scholars.values()
    ]
    institution_rows.sort(key=lambda item: (-item["verified_score"], -len(item["papers"]), item["name"]))
    scholar_rows.sort(key=lambda item: (-item["verified_score"], -len(item["papers"]), item["name"]))
    collaboration_rows = [
        {**edge, "weight": len(edge["papers"])}
        for edge in collaborations.values()
    ]
    collaboration_rows.sort(key=lambda item: (-item["weight"], item["source"], item["target"]))

    years = sorted(
        {str(item["year"]) for item in publications},
        reverse=True,
    )
    return {
        "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "coverage": {
            "basis": "SecPaper 已收录且周报中具有可解析“单位与作者”字段的论文",
            "score_definition": "年度评价分数为库内经正式接收核验的网络与信息安全、软件工程与系统、人工智能领域 CCF-A 会议论文数；当前是已核验下界，不代表单位完整产出。",
            "indexed_papers": len(papers),
            "papers_with_affiliations": len(publications),
            "scored_top_venue_papers": sum(1 for item in publications if item["venue_group"]),
        },
        "categories": [
            {"id": group_id, "label": group["label"]}
            for group_id, group in TOP_VENUE_GROUPS.items()
        ],
        "years": years,
        "institutions": institution_rows,
        "scholars": scholar_rows,
        "collaborations": collaboration_rows,
        "publications": publications,
    }


def matching_ccf_venues(paper, catalog):
    aliases = {
        alias.casefold(): venue
        for venue in catalog['venues'] if venue['rank'] == 'A'
        for alias in venue['aliases']
    }
    matches = []
    for raw in paper.get('venues', []):
        # Remove the year, but retain all track qualifiers for exact matching.
        name = re.sub(r"\b(?:19|20)\d{2}\b\s*", "", raw.strip()).strip().casefold()
        if name in aliases:
            matches.append(aliases[name])
    return matches


def validate_ccf_selections(papers, catalog=None):
    """Return eligible public IDs; historical records receive the same gate."""
    catalog = catalog or load_json(ROOT / "papers" / "ccf_a_sources.json")
    eligible_ids = set()
    for paper in papers:
        exclusion = paper.get('ccf_exclusion')
        if exclusion is not None:
            if not (
                isinstance(exclusion, dict)
                and exclusion.get('edition') == catalog['edition']
                and exclusion.get('reason') in {
                    'awaiting-ccf-a-publication', 'workshop', 'non-a-venue'
                }
                and exclusion.get('note', '').strip()
                and exclusion.get('source', '').startswith('https://')
                and exclusion.get('venues') == paper.get('venues')
                and exclusion.get('status') == paper.get('status')
            ):
                raise ValueError(f"{paper['id']}: stale or incomplete CCF exclusion; review source/status")
            continue
        if paper.get('status') != 'accepted':
            raise ValueError(f"{paper['id']}: public reading requires formal CCF A publication")
        matches = matching_ccf_venues(paper, catalog)
        if not matches:
            raise ValueError(f"{paper['id']}: venue missing from reviewed CCF A catalog; verify rank and full-paper track")
        if paper.get('ccf_publication_type') not in {'full-paper', 'journal-article'}:
            raise ValueError(f"{paper['id']}: verify full-paper/journal-article publication type")
        kind = 'conference' if paper['ccf_publication_type'] == 'full-paper' else 'journal'
        if not any(v['kind'] == kind for v in matches):
            raise ValueError(f"{paper['id']}: publication type does not match CCF venue")
        eligible_ids.add(paper['id'])
    return eligible_ids


def years_before(end, years):
    try:
        return end.replace(year=end.year - years)
    except ValueError:  # February 29 in a non-leap target year.
        return end.replace(year=end.year - years, day=28)


def validate_weekly_selection(week, window, papers, policy, catalog):
    """Check the actual venues and dates against each group's search record."""
    if week < policy["effective_week"]:
        return
    groups = policy["groups"]
    by_venue = {venue: name for name, spec in groups.items() for venue in spec["venues"]}
    search = window.get("group_search")
    if not isinstance(search, dict) or set(search) != set(groups):
        raise ValueError(f"{week}: missing or invalid group_search")
    start, end = (dt.date.fromisoformat(window[key]) for key in ("start", "end"))
    year1, year2 = years_before(end, 1), years_before(end, 2)
    actual = {name: [0, 0, 0] for name in groups}
    seen = set()
    for paper in papers:
        if paper["id"] in seen:
            raise ValueError(f"{week}: duplicate selection {paper['id']}")
        seen.add(paper["id"])
        matches = matching_ccf_venues(paper, catalog)
        if (paper.get("ccf_publication_type") != "full-paper" or len(matches) != 1
                or matches[0]["kind"] != "conference" or matches[0]["id"] not in by_venue):
            raise ValueError(f"{week}: {paper['id']} needs one of the 21 weekly conferences")
        group = by_venue[matches[0]["id"]]
        selection = paper.get("weekly_selection", {})
        tier = 0
        if selection.get("kind") == "supplement":
            published = selection["published_at"]
            date = dt.date.fromisoformat(published if len(published) == 10 else published + "-01")
            if len(published) == 7 and any(
                boundary.day > 1 and boundary.isoformat()[:7] == published
                for boundary in (year2, year1, start)
            ):
                raise ValueError(f"{week}: {paper['id']} needs an exact date at a search boundary")
            if not year2 <= date < start:
                raise ValueError(f"{week}: {paper['id']} outside supplement range")
            tier = 1 if date >= year1 else 2
        actual[group][tier] += 1

    for group, spec in groups.items():
        record = search[group]
        counts = record.get("eligible") if isinstance(record, dict) else None
        if (not isinstance(counts, list) or not 1 <= len(counts) <= 3
                or any(type(n) is not int or n < 0 for n in counts)):
            raise ValueError(f"{week}: invalid eligible counts for {group}")
        remaining = spec["quota"]
        expected = [0, 0, 0]
        for tier, count in enumerate(counts):
            if not remaining:
                raise ValueError(f"{week}: {group} expanded after filling quota")
            expected[tier] = min(remaining, count)
            remaining -= expected[tier]
        if actual[group] != expected:
            raise ValueError(f"{week}: {group} selected {actual[group]}, expected {expected}")
        reason = record.get("shortfall", "")
        if remaining and (len(counts) != 3 or not isinstance(reason, str) or not reason.strip()):
            raise ValueError(f"{week}: {group} must exhaust both years and explain shortfall")
        if not remaining and reason:
            raise ValueError(f"{week}: {group} has no shortfall")


READING_FIELDS = ("question", "method", "method_example", "evidence", "limitations",
                  "practice", "recommendation")


def validate_reader_card(paper_id, details, entry):
    if entry.get("skill_version") != 5:
        raise ValueError(f"{paper_id}: new weekly paper requires EasyCatch v5")
    for key in ("intro", *READING_FIELDS):
        value = details.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{paper_id}: missing card field {key}")
    if details["intro"] in [details[k] for k in READING_FIELDS] + entry["paragraphs"]:
        raise ValueError(f"{paper_id}: write a distinct list introduction")
    if not entry["paragraphs"][1].rstrip().endswith(("？", "?")):
        raise ValueError(f"{paper_id}: EasyCatch needs a standalone central question")
    sources = {link["url"].split("#")[0] for link in details.get("original_links", [])}
    evidence = details.get("evidence_links", [])
    if not evidence or any(
        not link.get("label", "").strip()
        or not re.search(r"#page=[1-9]\d*$", link.get("url", ""))
        or link["url"].split("#")[0] not in sources
        for link in evidence
    ):
        raise ValueError(f"{paper_id}: link supporting evidence to the verified PDF")


def build_payload() -> dict[str, Any]:
    papers = load_index()
    catalog = load_json(ROOT / "papers" / "ccf_a_sources.json")
    policy = load_json(ROOT / "papers" / "weekly_conferences.json")
    eligible_ids = validate_ccf_selections(papers, catalog)
    cache = parse_weekly_cache()
    taxonomy = load_json(TAXONOMY_PATH)
    registry = load_json(ENTITY_REGISTRY_PATH)
    validate_entity_registry(registry)
    easycatch = load_json(EASYCATCH_PATH)
    if easycatch.get("schema_version") != 1 or not isinstance(easycatch.get("papers"), dict):
        raise ValueError("Invalid Easycatch source schema")
    easycatch_entries = easycatch["papers"]
    orphan_ids = set(easycatch_entries) - {paper["id"] for paper in papers}
    if orphan_ids:
        raise ValueError(f"Easycatch contains unknown paper IDs: {sorted(orphan_ids)}")
    week_counts: dict[str, int] = {}
    theme_counts: dict[str, dict[str, Any]] = {}
    known_topics = set(taxonomy["topics"])

    for paper in papers:
        unknown_topics = set(paper.get("topics", [])) - known_topics
        if unknown_topics:
            raise ValueError(
                f"{paper['id']}: unknown controlled topics {sorted(unknown_topics)}; "
                f"update {TAXONOMY_PATH.relative_to(ROOT)} before ingesting"
            )
        note_path = (paper.get("reading_notes") or paper.get("weekly_notes") or [""])[-1]
        week = Path(note_path).stem if note_path else iso_week(paper["first_seen"])
        theme_id, theme_label = choose_theme(paper, taxonomy)
        details = cache.get(normalize_title(paper["title"]), {})
        if not details.get("glossary"):
            raise ValueError(
                f"{paper['id']}: cached weekly entry must include 1-5 glossary explanations"
            )
        if details.get("author_affiliations"):
            details["author_affiliations"] = format_affiliations(
                parse_affiliations(
                    details["author_affiliations"],
                    registry,
                    paper.get("authors", []),
                    paper.get("id", ""),
                )
            )

        paper["collection"] = paper.get("collection", "weekly")
        paper["week"] = week
        paper["theme"] = theme_id
        paper["theme_label"] = theme_label
        paper["cached"] = bool(details)
        details["easycatch"] = validated_easycatch(paper["id"], details, easycatch_entries)
        entry = easycatch_entries[paper["id"]]
        if (paper["collection"] == "weekly" and paper["id"] in eligible_ids
                and week >= policy["effective_week"]):
            validate_reader_card(paper["id"], details, entry)
        if entry["skill_version"] == 5:
            details["easycatch_dialogue"] = entry["dialogue"]
        paper["details"] = details
        paper["primary_url"] = (paper.get("urls") or [""])[0]
        paper["card_date"] = card_publication_date(
            details.get("public_date", ""),
            paper.get("status", ""),
            paper.get("venues") or [],
        )
        paper["venue_series"] = venue_series_name(paper.get("venues") or [])

        if paper["id"] not in eligible_ids:
            continue
        if paper["collection"] != "foundation":
            week_counts[week] = week_counts.get(week, 0) + 1
        theme = theme_counts.setdefault(theme_id, {"id": theme_id, "label": theme_label, "count": 0})
        theme["count"] += 1

    papers.sort(key=lambda item: (item["first_seen"], item["title"]), reverse=True)
    windows_path = ROOT / "papers" / "weekly_windows.json"
    windows = load_json(windows_path) if windows_path.exists() else {}
    for paper in papers:
        if paper["collection"] == "foundation":
            continue
        if not re.fullmatch(r"\d{4}-W\d{2}", paper["week"]):
            raise ValueError(f"{paper['id']}: invalid weekly issue {paper['week']}")
        if paper["week"] >= "2026-W45" and paper["week"] not in windows:
            raise ValueError(f"{paper['id']}: declare {paper['week']} in papers/weekly_windows.json")
    for week, window in windows.items():
        week_counts.setdefault(week, 0)
        for paper in papers:
            if paper["week"] != week or paper["collection"] == "foundation":
                continue
            selection = paper.get("weekly_selection", {})
            if selection.get("kind") == "supplement":
                # Reading week and publication date are separate facts. Older
                # formal papers can fill an issue without inventing a new event.
                published = selection.get("published_at", "")
                end = dt.date.fromisoformat(window["end"])
                earliest = years_before(end, 2)
                try:
                    date = dt.date.fromisoformat(published if len(published) == 10 else published + "-01")
                except (ValueError, TypeError):
                    raise ValueError(f"{paper['id']}: supplement needs a verified publication date")
                if not (
                    selection.get("week") == week
                    and "accepted" in paper.get("status", "")
                    and earliest <= date < dt.date.fromisoformat(window["start"])
                    and published == paper["card_date"]["value"]
                    and paper["card_date"]["label"] == "正式发表"
                    and selection.get("source", "").startswith("https://")
                    and selection["source"] in paper.get("urls", [])
                ):
                    raise ValueError(f"{paper['id']}: invalid verified supplement for {week}")
                continue
            events = [e for e in paper.get("discovery_events", []) if e.get("week") == week]
            if not events or not all(window["start"] <= e.get("date", "") <= window["end"] and e.get("source", "").startswith("https://") and e.get("kind") in {"first-public", "accepted", "published", "substantive-update"} for e in events):
                raise ValueError(f"{paper['id']}: missing verified in-window discovery event for {week}")
            for event in events:
                if event["kind"] == "substantive-update" and not (event.get("change", "").strip() and event.get("version", "").strip()):
                    raise ValueError(f"{paper['id']}: substantive update needs a version and concrete change")
                if event["kind"] in {"accepted", "published"} and "accepted" not in paper.get("status", ""):
                    raise ValueError(f"{paper['id']}: formal event requires verified accepted status")
        selected = [p for p in papers if p["week"] == week
                    and p["collection"] != "foundation" and p["id"] in eligible_ids]
        validate_weekly_selection(week, window, selected, policy, catalog)
    # Validate retained historical evidence above, then export only eligible papers.
    papers = [paper for paper in papers if paper["id"] in eligible_ids]
    weeks = [
        {"id": week, "label": week, "count": count}
        for week, count in sorted(week_counts.items(), reverse=True) if count
    ]
    themes = sorted(theme_counts.values(), key=lambda item: (-item["count"], item["label"]))
    viewpoints = load_json(VIEWPOINTS_PATH)
    viewpoint_sources = load_json(VIEWPOINT_SOURCES_PATH)
    required_viewpoint_fields = {
        "id", "title", "source", "source_type", "content_type", "published_at",
        "url", "topics", "summary", "highlights", "evidence_basis", "limitations",
        "commercial_interest",
    }
    for item in viewpoints:
        missing = required_viewpoint_fields - set(item)
        if missing:
            raise ValueError(f"{VIEWPOINTS_PATH}: {item.get('id', '<unknown>')} missing {sorted(missing)}")
    viewpoints.sort(key=lambda item: (item["published_at"], item["id"]), reverse=True)
    academic = build_academic_graph(papers, registry)

    return {
        "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "counts": {
            "papers": len(papers),
            "weeks": len(weeks),
            "themes": len(themes),
            "viewpoints": len(viewpoints),
            "cached": sum(1 for paper in papers if paper["cached"]),
        },
        "weeks": weeks,
        "themes": themes,
        "papers": papers,
        "viewpoints": viewpoints,
        "viewpoint_sources": viewpoint_sources,
        "academic": academic,
        "taxonomy": {
            "version": taxonomy["version"],
            "facets": taxonomy["facets"],
            "topics": taxonomy["topics"],
        },
    }


def write_site_data(payload: dict[str, Any], output: Path) -> dict[str, int]:
    """Emit a small catalog and content-addressed lazy assets; source data stays intact."""
    output.parent.mkdir(parents=True, exist_ok=True)
    asset_dir = output.parent / "data"
    asset_dir.mkdir(exist_ok=True)
    sizes: dict[str, int] = {}

    def asset(value: Any, kind: str) -> str:
        encoded = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        name = f"{kind}-{hashlib.sha256(encoded).hexdigest()[:20]}.json"
        path = asset_dir / name
        if not path.exists() or path.read_bytes() != encoded:
            path.write_bytes(encoded)
        sizes[kind] = sizes.get(kind, 0) + len(encoded)
        return f"data/{name}"

    academic = {key: value for key, value in payload["academic"].items() if key != "generated_at"}
    catalog = {**payload, "counts": {**payload["counts"], "institutions": len(academic["institutions"])}}
    history = json.loads((ROOT / "assets" / "traffic-history.json").read_text(encoding="utf-8"))
    catalog["counts"]["visits"] = sum(history.values())
    catalog["academic"] = {key: academic[key] for key in ("coverage", "categories", "years")}
    catalog["scholar_names"] = [
        {key: scholar[key] for key in ("id", "name", "publication_name")}
        for scholar in academic["scholars"]
    ]
    catalog["paper_authors"] = {paper["id"]: paper["authors"] for paper in academic["publications"]}
    catalog["assets"] = {"academic": asset(academic, "academic"), "search": {}}
    catalog["papers"] = []
    search_weeks: dict[str, dict[str, str]] = {}
    for paper in payload["papers"]:
        details = paper["details"]
        search_weeks.setdefault(paper["week"], {})[paper["id"]] = json.dumps(paper, ensure_ascii=False, separators=(",", ":"))
        catalog["papers"].append({
            **paper,
            "details": {key: details[key] for key in ("intro", "question", "recommendation", "keywords", "venue_status") if key in details},
            "details_url": asset(details, "paper"),
        })
    for week, text in search_weeks.items():
        catalog["assets"]["search"][week] = asset(text, "search")
    serialized = json.dumps(catalog, ensure_ascii=False, separators=(",", ":"))
    output.write_text(
        "/* Generated by scripts/build_site.py. Do not edit by hand. */\n"
        f"window.SECPAPER_DATA={serialized};\n", encoding="utf-8",
    )
    sizes["catalog"] = output.stat().st_size
    return sizes


def readme_distribution_block(payload: dict[str, Any]) -> str:
    publications = payload["academic"]["publications"]
    counts = {"security": 0, "software": 0, "ai": 0, "other": 0}
    for paper in publications:
        group = paper.get("venue_group")
        counts[group if group in counts else "other"] += 1
    top_venue_total = counts["security"] + counts["software"] + counts["ai"]
    coverage_total = payload["academic"]["coverage"]["scored_top_venue_papers"]
    if top_venue_total != coverage_total:
        raise ValueError("README distribution and homepage top-venue total disagree")
    return "\n".join([
        README_DISTRIBUTION_START,
        "### 论文收录分布",
        "",
        f"首页按论文领域统计，共收录 **{len(publications)} 篇**；其中 **{coverage_total} 篇**纳入顶会统计。",
        "",
        f'- **安全四大**：{counts["security"]} 篇',
        f'- **软件工程**：{counts["software"]} 篇',
        f'- **人工智能**：{counts["ai"]} 篇',
        f'- **其他 CCF-A 来源**：{counts["other"]} 篇',
        README_DISTRIBUTION_END,
    ])


def sync_readme_distribution(payload: dict[str, Any], *, check: bool) -> None:
    source = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(README_DISTRIBUTION_START) + r".*?" + re.escape(README_DISTRIBUTION_END),
        flags=re.DOTALL,
    )
    match = pattern.search(source)
    if not match:
        raise ValueError("README is missing the paper distribution markers")
    expected = readme_distribution_block(payload)
    if match.group() == expected:
        return
    if check:
        raise ValueError("README paper distribution is stale; run scripts/build_site.py")
    README_PATH.write_text(source[:match.start()] + expected + source[match.end():], encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT_PATH)
    parser.add_argument("--check", action="store_true", help="validate inputs without writing generated files")
    args = parser.parse_args()

    payload = build_payload()
    sync_readme_distribution(payload, check=args.check)
    if args.check:
        print(
            f"Validated {payload['counts']['papers']} papers, "
            f"{payload['counts']['themes']} domains and "
            f"{payload['counts']['viewpoints']} viewpoints."
        )
        return
    GRAPH_PATH.write_text(
        json.dumps(payload["academic"], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    sizes = write_site_data(payload, args.output)
    print("Data bytes: " + ", ".join(f"{key}={value}" for key, value in sizes.items()))
    print(
        f"Built {args.output.relative_to(ROOT)}: "
        f"{payload['counts']['papers']} papers, "
        f"{payload['counts']['cached']} cached summaries, "
        f"{payload['counts']['viewpoints']} viewpoints, "
        f"{len(payload['academic']['institutions'])} institutions."
    )


if __name__ == "__main__":
    main()
