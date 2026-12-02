#!/usr/bin/env python3
"""Build an offline learning dashboard and record evidence-based stopping points.

Only explicit bookmarks are treated as learner activity. Indexing a local path,
provider record, or queued video never makes it active or establishes mastery.
"""

from __future__ import annotations

import argparse
import copy
from datetime import date, datetime
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "learning/bookmarks.json"
TEMPLATE = ROOT / "learning/dashboard.template.html"
OUTPUT = ROOT / "learning/dashboard.html"
SPECIALIZATIONS = ROOT / "learning/specializations.json"
LOCATION_FIELDS = {
    "course", "module", "chapter", "section", "printed_page", "pdf_page",
    "timestamp", "duration", "exercise", "lesson", "line", "description",
}
MEDIA = {"video", "book", "reading", "practice", "course", "paper", "project"}
STATUSES = {"in-progress", "ready-to-resume", "position-needed", "completed", "planned"}


def today() -> str:
    return datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()


def plain(value: str) -> str:
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    return re.sub(r"[*`_]", "", value).strip()


def title(path: Path) -> str:
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            return plain(line[2:])
    return path.stem.replace("-", " ")


def domain_for(path: str, heading: str = "") -> str:
    """Mathematics navigation; no readiness or mastery inference."""
    return "mathematics"


def safe_url(value: str | None) -> str | None:
    if not value:
        return None
    parts = urlsplit(value)
    if parts.scheme not in {"https", "http"} or not parts.netloc:
        raise ValueError("Resume URLs must be full http(s) URLs; use record for local files.")
    return value


def specialization_index(catalog: dict, root: Path = ROOT) -> dict:
    """Validate curated membership; never infer a parent from similar titles."""
    if catalog.get("schema_version") != 1:
        raise ValueError("Unsupported specialization schema version")
    groups, courses, urls = {}, {}, set()
    for group in catalog["specializations"]:
        if group["id"] in groups or group["scope"] not in {"full-path", "single-course"}:
            raise ValueError("Duplicate specialization or invalid selection scope")
        groups[group["id"]] = group
        safe_url(group["url"])
        date.fromisoformat(group["verified_on"])
        if not group["domains"] or len(set(group["domains"])) != len(group["domains"]):
            raise ValueError("Specialization needs distinct domains")
        if group["course_count"] < len(group["courses"]):
            raise ValueError("Invalid specialization course count")
        if group["scope"] == "full-path" and len(group["courses"]) != group["course_count"]:
            raise ValueError("Full paths must list all constituent courses")
        if group["scope"] == "single-course" and len(group["courses"]) != 1:
            raise ValueError("Single-course selection must list exactly one course")
        orders = set()
        for course in group["courses"]:
            if course["id"] in courses or course["url"] in urls or course["order"] in orders:
                raise ValueError("Duplicate course membership, URL or sequence position")
            if not 1 <= course["order"] <= group["course_count"]:
                raise ValueError("Invalid course sequence position")
            safe_url(course["url"])
            courses[course["id"]] = (group, course)
            urls.add(course["url"])
            orders.add(course["order"])
        for reference in [group["record"], *[c["record"] for c in group["courses"]]]:
            target = (root / reference.split("#")[0]).resolve()
            if not target.is_relative_to(root.resolve()) or not target.is_file():
                raise ValueError(f"Missing specialization source: {reference}")
    classified = {g["record"] for g in groups.values()} | {
        c["record"] for _, c in courses.values()
    } | set(catalog.get("unaffiliated_course_records", []))
    for path in (root / "external-courses").glob("*.md"):
        # Inspect the provider identity at the top, not incidental later links.
        if "repository-boundary-redirect" not in path.read_text() and re.search(r"coursera\.org/(?:learn|specializations)/", path.read_text()[:700]):
            relative = path.relative_to(root).as_posix()
            if relative not in classified:
                raise ValueError(f"Classify specialization membership before building: {relative}")
    return {"groups": groups, "courses": courses}


def with_specializations(data: dict, catalog: dict, root: Path = ROOT) -> dict:
    """Attach grouping metadata without modifying any learner evidence or dates."""
    result = copy.deepcopy(data)
    index = specialization_index(catalog, root)
    domain_ids = {d["id"] for d in data["domains"]}
    for group in index["groups"].values():
        if set(group["domains"]) - domain_ids:
            raise ValueError("Unknown specialization domain")
        if any(c["domain"] not in domain_ids for c in group["courses"]):
            raise ValueError("Unknown course domain")
    for bookmark in result["bookmarks"]:
        course_id = bookmark.get("course_id")
        supporting_id = bookmark.get("supporting_specialization_id")
        if course_id:
            if course_id not in index["courses"] or supporting_id:
                raise ValueError(f"Invalid course membership: {bookmark['id']}")
            group, course = index["courses"][course_id]
            bookmark.update({"specialization_id": group["id"], "specialization_title": group["title"],
                             "course_title": course["title"], "course_order": course["order"],
                             "course_count": group["course_count"], "domains": group["domains"]})
        elif supporting_id:
            if supporting_id not in index["groups"]:
                raise ValueError(f"Unknown supporting specialization: {supporting_id}")
            group = index["groups"][supporting_id]
            bookmark.update({"specialization_id": group["id"], "specialization_title": group["title"],
                             "domains": group["domains"]})
    result["specializations"] = []
    for original in catalog["specializations"]:
        group = copy.deepcopy(original)
        stops = [b for b in result["bookmarks"] if b.get("specialization_id") == group["id"]]
        for course in group["courses"]:
            course["bookmark_ids"] = [b["id"] for b in stops if b.get("course_id") == course["id"]]
        group["tracked_course_count"] = sum(bool(c["bookmark_ids"]) for c in group["courses"])
        group["activity_recorded"] = any(b.get("course_id") and b["status"] != "planned" for b in stops)
        group["supporting_bookmark_ids"] = [b["id"] for b in stops if b.get("supporting_specialization_id")]
        result["specializations"].append(group)
    result["specialization_provenance"] = catalog.get("source_check", {})
    return result


def validate(data: dict, root: Path = ROOT) -> None:
    if data.get("schema_version") != 1:
        raise ValueError("Unsupported bookmark schema version")
    domains = {d["id"] for d in data["domains"]}
    seen = set()
    for item in data["bookmarks"]:
        if item["id"] in seen:
            raise ValueError(f"Duplicate bookmark: {item['id']}")
        seen.add(item["id"])
        if item["domain"] not in domains or item["medium"] not in MEDIA:
            raise ValueError(f"Invalid domain or medium: {item['id']}")
        if item["status"] not in STATUSES:
            raise ValueError(f"Invalid status: {item['id']}")
        safe_url(item.get("url"))
        date.fromisoformat(item["reported_on"])
        for field in ("position_observed_on", "activity_on"):
            if item.get(field):
                date.fromisoformat(item[field])
        if set(item.get("location", {})) - LOCATION_FIELDS:
            raise ValueError(f"Invalid location fields: {item['id']}")
        for reference in [item["record"], *item.get("paths", []), *item.get("evidence_files", [])]:
            target = (root / reference.split("#")[0]).resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                raise ValueError(f"Missing or out-of-repo source: {reference}")
    for recommendation in data["recommendations"]:
        if recommendation["bookmark_id"] not in seen:
            raise ValueError("Recommendation references an unknown bookmark")


def apply_report(data: dict, bookmark_id: str, report: dict) -> dict:
    """Append a check-in; omitted location fields preserve last-known evidence."""
    result = copy.deepcopy(data)
    item = next((b for b in result["bookmarks"] if b["id"] == bookmark_id), None)
    if not item:
        raise ValueError(f"Unknown bookmark: {bookmark_id}")
    reported_on = report.get("reported_on", today())
    date.fromisoformat(reported_on)
    if reported_on < item["reported_on"]:
        raise ValueError("Backdated reports must be added to history without replacing current state")
    event = {"bookmark_id": bookmark_id, "reported_on": reported_on,
             "previous_location": copy.deepcopy(item.get("location", {})), **report}
    if "url" in report:
        safe_url(report["url"])
        if report["url"] != item.get("url"):
            # A new lesson URL must never inherit the previous lecture timestamp.
            item["location"] = {}
            item["location_dates"] = {}
            item["position_observed_on"] = None
        item["url"] = report["url"]
    if "location" in report:
        if set(report["location"]) - LOCATION_FIELDS:
            raise ValueError("Unknown location field")
        current = item.setdefault("location", {})
        dates = item.setdefault("location_dates", {})
        for key in current:
            dates.setdefault(key, item.get("position_observed_on"))
        # Coarser position changes invalidate unreported finer positions.
        hierarchy = {
            "course": LOCATION_FIELDS - {"course"},
            "module": LOCATION_FIELDS - {"course", "module"},
            "chapter": {"section", "printed_page", "pdf_page", "exercise", "line"},
            "section": {"printed_page", "pdf_page", "line"},
            "lesson": {"timestamp", "duration"},
        }
        for field, invalidated in hierarchy.items():
            if field in report["location"] and current.get(field) != report["location"][field]:
                for key in invalidated:
                    current.pop(key, None)
                    dates.pop(key, None)
        current.update(report["location"])
        dates.update({key: reported_on for key in report["location"]})
        item["position_observed_on"] = reported_on
    for key in ("status", "note", "activity_on"):
        if key in report:
            item[key] = report[key]
    item["reported_on"] = reported_on
    result["focus_bookmark_id"] = bookmark_id
    result.setdefault("history", []).append(event)
    return result


def inventory(root: Path, bookmarks: list[dict]) -> tuple[list, list]:
    tracked_records = {b["record"].split("#")[0] for b in bookmarks}
    paths = []
    files = set((root / "notes").rglob("README.md"))
    # Include named branch roadmaps, without indexing individual notes/solutions.
    for folder in ("graduate-quantum-materials", "materials-science-engineering", "semiconductors", "mechanical-analysis-design"):
        for path in (root / "notes" / folder).glob("*.md"):
            if path.stem not in {"learner-work", "sources", "textbooks", "mit-ocw"}:
                files.add(path)
    for path in sorted(files):
        if "repository-boundary-redirect" in path.read_text():
            continue
        name = title(path)
        rel = path.relative_to(root).as_posix()
        paths.append({"title": name, "record": rel, "domain": domain_for(rel, name),
                      "tracked": any(rel in b.get("paths", []) for b in bookmarks)})
    resources = []
    for path in sorted((root / "external-courses").glob("*.md")):
        if "repository-boundary-redirect" in path.read_text():
            continue
        name = title(path)
        rel = path.relative_to(root).as_posix()
        text = path.read_text()
        match = re.search(r"https?://[^\s)>]+", text)
        url = match.group(0) if match else None
        resources.append({"title": name, "record": rel, "domain": domain_for(rel, name),
                          "kind": "Provider record", "url": url,
                          "tracked": rel in tracked_records})
    for folder in sorted((root / "videos/youtube").glob("*")):
        record = folder / "record.json"
        if not record.exists():
            continue
        obj = json.loads(record.read_text())
        # Preserve a source excerpt when provider-specific video schema varies.
        name = obj.get("title") or (obj.get("metadata") or {}).get("title") or folder.name
        rel = (folder / "notes.md").relative_to(root).as_posix()
        if not (root / rel).exists():
            rel = record.relative_to(root).as_posix()
        resources.append({"title": name, "record": rel, "domain": domain_for(rel, name),
                          "kind": "Video record", "url": f"https://www.youtube.com/watch?v={folder.name}",
                          "tracked": rel in tracked_records})
    for bookmark in bookmarks:
        if bookmark["record"].split("#")[0] not in {r["record"] for r in resources}:
            resources.append({"title": bookmark["title"], "record": bookmark["record"],
                              "domain": bookmark["domain"], "kind": bookmark["medium"].title(),
                              "url": bookmark.get("url"), "tracked": True})
    return paths, resources


def build(data: dict | None = None, *, root: Path = ROOT, output: Path = OUTPUT) -> dict:
    data = copy.deepcopy(data if data is not None else json.loads((root / "learning/bookmarks.json").read_text()))
    validate(data, root)
    catalog = json.loads((root / "learning/specializations.json").read_text())
    data = with_specializations(data, catalog, root)
    paths, resources = inventory(root, data["bookmarks"])
    grouped_records = {g["record"] for g in data["specializations"] if g["scope"] == "full-path"}
    course_records = {c["record"] for g in data["specializations"] for c in g["courses"]}
    for resource in resources:
        memberships = [g for g in data["specializations"] if resource["record"] == g["record"]
                       or any(resource["record"] == c["record"] for c in g["courses"])]
        if memberships:
            resource["specialization_ids"] = [g["id"] for g in memberships]
            resource["domains"] = sorted({d for g in memberships for d in g["domains"]})
        resource["grouped"] = resource["record"] in grouped_records | course_records
    data.update({"generated_on": today(), "paths": paths, "resources": resources})
    # JSON in an HTML script element must escape '<', including </script>.
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    template = (root / "learning/dashboard.template.html").read_text()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(template.replace("@@DATA@@", payload).replace("@@DATE@@", html.escape(data["generated_on"])))
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build", help="Rebuild the self-contained offline HTML")
    record = sub.add_parser("record", help="Log a reported stop, then rebuild HTML")
    record.add_argument("bookmark_id")
    record.add_argument("--url")
    record.add_argument("--date", default=today())
    record.add_argument("--status", choices=sorted(STATUSES))
    record.add_argument("--note", required=True)
    for field in sorted(LOCATION_FIELDS):
        record.add_argument("--" + field.replace("_", "-"))
    args = parser.parse_args()
    data = json.loads(DATA.read_text())
    if args.command == "record":
        report = {"reported_on": args.date, "note": args.note}
        if args.url is not None:
            report["url"] = args.url
        if args.status:
            report["status"] = args.status
        location = {key: getattr(args, key) for key in LOCATION_FIELDS if getattr(args, key) is not None}
        if location:
            report["location"] = location
        data = apply_report(data, args.bookmark_id, report)
        validate(data)
        temporary = DATA.with_suffix(".tmp")
        temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        temporary.replace(DATA)
    result = build(data)
    print(f"Built {OUTPUT}: {len(result['bookmarks'])} bookmarks, {len(result['paths'])} paths, {len(result['resources'])} source records")


if __name__ == "__main__":
    main()
