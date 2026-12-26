"""Validate and render approved daily aggregates without reading private sources."""
import html
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


LOCAL_TZ = ZoneInfo("America/Toronto")
CATEGORIES = ("development", "publication", "automation", "unclassified")
KEYS = {"schema_version", "project_id", "generated_at", "checked_at", "timezone",
        "scope", "report_basis", "uncommitted_work", "window_start", "window_end", "days"}
SCOPES = {
    "working-default-branch": "Working default-branch history",
    "working-all-branches": "Working branch histories, deduplicated",
}
BASES = {"hub-assisted-baseline": "Baseline only; source export not yet established",
         "owner-approved-export": "Owner-approved source export"}
CHART_DAYS = 28
CHART_COLORS = {"development": "#67e6a8", "publication": "#79b8ff",
                "automation": "#ffd66b", "unclassified": "#9fa8b5"}


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError("Working report timestamps must be strings")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("Invalid working report timestamp") from None
    if parsed.tzinfo is None:
        raise ValueError("Working report timestamps require a timezone")
    return parsed.astimezone(timezone.utc)


def calendar_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Working report dates must use YYYY-MM-DD")
    return date.fromisoformat(value)


def validate(report, project_ids, now=None):
    now = now or datetime.now(timezone.utc)
    if not isinstance(report, dict) or set(report) != KEYS:
        raise ValueError("Working report must use the documented aggregate-only field allowlist")
    if report["schema_version"] != "1.0" or report["project_id"] not in project_ids:
        raise ValueError("Working report needs a registered project and schema 1.0")
    if report["timezone"] != "America/Toronto":
        raise ValueError("Working report dates use America/Toronto")
    if report["scope"] not in SCOPES or report["report_basis"] not in BASES:
        raise ValueError("Working report scope and basis must be explicit")
    if report["uncommitted_work"] not in {"present", "absent", "not_checked"}:
        raise ValueError("Uncommitted work must be described without exposing files")
    checked, generated = timestamp(report["checked_at"]), timestamp(report["generated_at"])
    if checked > generated or generated > now + timedelta(minutes=5):
        raise ValueError("Working report check/export times are inconsistent or in the future")
    start, end = calendar_date(report["window_start"]), calendar_date(report["window_end"])
    if not 1 <= (end - start).days <= 56 or end > checked.astimezone(LOCAL_TZ).date() + timedelta(days=1):
        raise ValueError("Working report window must cover 1-56 checked local dates")
    days = report["days"]
    if not isinstance(days, list) or len(days) != (end - start).days:
        raise ValueError("Every date needs an explicit row; missing dates are not zero")
    for offset, row in enumerate(days):
        if not isinstance(row, dict) or set(row) != {"date", *CATEGORIES}:
            raise ValueError("Daily rows permit only a date and four aggregate counts")
        if calendar_date(row["date"]) != start + timedelta(days=offset):
            raise ValueError("Daily rows must be complete, unique, and ascending")
        if any(type(row[key]) is not int or not 0 <= row[key] <= 1000000 for key in CATEGORIES):
            raise ValueError("Daily counts must be nonnegative integers, not estimates or booleans")


def project_registry(projects):
    # Archives retain their separate public-content view; this lens covers software work.
    return {project.project_id: {"name": project.display_name, "href": project.project_page_href}
            for project in projects}


def load_reports(root: Path, registry, now=None):
    reports = {}
    for path in sorted((root / "data/activity").glob("*.json")):
        report = read_report(path)
        validate(report, registry, now)
        if path.stem != report["project_id"]:
            raise ValueError("Working report filename must match its registered project id")
        reports[path.stem] = report
    return reports


def read_report(path):
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON field in working report")
            result[key] = value
        return result
    return json.loads(path.read_text(), object_pairs_hook=unique_keys)


def totals(report):
    return {key: sum(row[key] for row in report["days"]) for key in CATEGORIES}


def render_chart(project_id, name, report, checked_text, state):
    escape = html.escape
    end = calendar_date(report["window_end"])
    start = end - timedelta(days=CHART_DAYS)
    report_start = calendar_date(report["window_start"])
    # Anchor to the source window, never the rendering date; uncovered dates are N/A.
    days = {calendar_date(row["date"]): row for row in report["days"]
            if max(start, report_start) <= calendar_date(row["date"]) < end}
    daily_totals = {day: sum(row[key] for key in CATEGORIES) for day, row in days.items()}
    peak = max(daily_totals.values(), default=0)
    checked_day = timestamp(report["checked_at"]).astimezone(LOCAL_TZ).date()
    period = f'{start.isoformat()} through {(end - timedelta(days=1)).isoformat()}'
    label = (f'{name}: 28-day working commit chart, {period}, America/Toronto; '
             f'{len(days)} of 28 dates reported; {sum(daily_totals.values())} reported commits. '
             'Uncovered dates are N/A, not zero. Counts are not hours or effort.')
    bars, descriptions = [], []
    for offset in range(CHART_DAYS):
        day = start + timedelta(days=offset)
        x = 40 + offset * 23
        row = days.get(day)
        if row is None:
            description = f'{day.isoformat()}: N/A, outside report coverage'
            bars.append(f'<g data-date="{day.isoformat()}" data-total="N/A">'
                        f'<title>{escape(description)}</title>'
                        f'<rect x="{x}" y="22" width="17" height="100" fill="none" '
                        'stroke="currentColor" stroke-opacity="0.25" stroke-dasharray="2 3" /></g>')
        else:
            total = daily_totals[day]
            partial = day == checked_day
            breakdown = "; ".join(f'{row[key]} {key}' for key in CATEGORIES)
            description = (f'{day.isoformat()}: {total} reported commits; {breakdown}'
                           + ('; partial through recorded check time' if partial else ''))
            segments = []
            y = 122.0
            for key in CATEGORIES:
                height = row[key] / max(peak, 1) * 100
                y -= height
                segments.append(f'<rect data-category="{key}" data-count="{row[key]}" '
                                f'x="{x}" y="{y:.3f}" width="17" height="{height:.3f}" '
                                f'fill="{CHART_COLORS[key]}" />')
            bars.append(f'<g data-date="{day.isoformat()}" data-total="{total}" '
                        f'data-partial="{str(partial).lower()}"><title>{escape(description)}</title>'
                        + ''.join(segments) + '</g>')
        descriptions.append(description)
    legend = ''.join(f'<span class="activityLegendItem"><span class="activityLegendSwatch" '
                     f'style="background: {CHART_COLORS[key]}" aria-hidden="true"></span>'
                     f'{"Classified development" if key == "development" else key.capitalize()}</span>'
                     for key in CATEGORIES)
    return f'''<figure data-working-chart="{escape(project_id)}" style="margin: 20px 0">
        <figcaption><strong>{escape(name)}: 28-day working commits</strong><br>
        Graph window: {escape(period)} (America/Toronto); {len(days)} of 28 dates reported.
        Chart subtotal: {sum(daily_totals.values())} reported commits within this graph window only.<br>
        Source checked: {escape(checked_text)}. {escape(state)}.</figcaption>
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 155" width="700" height="155"
             style="display: block; width: 100%; height: auto" role="img" aria-label="{escape(label)}">
            <title>{escape(label)}</title><desc>{escape('. '.join(descriptions))}</desc>
            <path d="M36 22H684 M36 122H684" fill="none" stroke="currentColor" stroke-opacity="0.25" />
            <g fill="currentColor" font-size="11" font-family="sans-serif">
                <text x="30" y="26" text-anchor="end">{peak}</text>
                <text x="30" y="126" text-anchor="end">0</text>
                <text x="40" y="147">{start.isoformat()}</text>
                <text x="678" y="147" text-anchor="end">{(end - timedelta(days=1)).isoformat()}</text>
            </g>{''.join(bars)}
        </svg>
        <div class="activityLegend">{legend}</div>
        <p>Each bar stacks reported commit categories; vertical scales are per project (peak {peak}).
        Dashed slots are N/A, not zero. Unclassified counts are not a code or effort measure.
        Current-day counts are partial through the recorded check time, not live.
        Exact daily counts are in the details below.</p>
    </figure>'''


def render(projects, root: Path, now=None):
    now = now or datetime.now(timezone.utc)
    registry = project_registry(projects)
    reports = load_reports(root, registry, now)
    escape = html.escape
    rows, details, charts = [], [], []
    for key, project in registry.items():
        name = escape(project["name"])
        link = f'<a href="{escape(project["href"], quote=True)}">{name}</a>'
        report = reports.get(key)
        if not report:
            rows.append(f'<tr><td>{link}</td><td>Awaiting source report</td><td>N/A</td>'
                        '<td>Unknown, not zero</td><td>Not reported</td></tr>')
            charts.append(f'<figure data-working-chart="{escape(key)}" style="margin: 20px 0">'
                          f'<figcaption><strong>{name}: 28-day working commits</strong></figcaption>'
                          '<p>N/A: no approved report. Graph window and counts are unknown, not zero; '
                          'no bars inferred.</p></figure>')
            continue
        counts = totals(report)
        checked = timestamp(report["checked_at"])
        checked_text = checked.astimezone(LOCAL_TZ).strftime("%B %-d, %Y at %-I:%M %p")
        stale = now - checked > timedelta(hours=48)
        state = BASES[report["report_basis"]] + ("; report over 48 hours old" if stale else "")
        charts.append(render_chart(key, project["name"], report, checked_text, state))
        last_day = calendar_date(report["window_end"]) - timedelta(days=1)
        period = f'{report["window_start"]} through {last_day.isoformat()}'
        breakdown = (f'{counts["development"]} classified development; {counts["publication"]} publication; '
                     f'{counts["automation"]} automation; {counts["unclassified"]} unclassified')
        rows.append(f'<tr><td>{link}<br>{escape(SCOPES[report["scope"]])}</td>'
                    f'<td>{escape(period)}</td><td>{sum(counts.values())}</td>'
                    f'<td>{escape(breakdown)}</td><td>{escape(checked_text)}<br>{escape(state)}</td></tr>')
        daily = "".join('<tr><td>' + row["date"] + '</td>' +
                        ''.join(f'<td>{row[category]}</td>' for category in CATEGORIES) + '</tr>'
                        for row in reversed(report["days"]))
        details.append(f'''<details class="workingActivityDetails" data-working-project="{escape(key)}">
            <summary>{name}: daily working activity ({escape(period)})</summary>
            <p>{escape(state)}. Uncommitted work: {escape(report["uncommitted_work"].replace("_", " "))}.
            Current-day counts are partial through the recorded check time. Zero classified development
            does not mean no coding when unclassified commits remain. No daily row implies a release.</p>
            <div class="repositoryTable"><table><caption>{name}: daily commit categories, America/Toronto</caption>
            <thead><tr><th scope="col">Date</th><th scope="col">Classified development</th>
            <th scope="col">Publication</th><th scope="col">Automation</th><th scope="col">Unclassified</th></tr></thead>
            <tbody>{daily}</tbody></table></div>
            <p><a href="data/activity/{escape(key)}.json">Approved aggregate report</a></p>
        </details>''')
    context = ("<p>Star Swarm is an independent parallel comparison with Aurora, developed using Claude and Firstmate. "
               "Firstmate is its development platform, not a separate project or activity series. "
               "Star Swarm and Aurora keep separate histories, releases, and work reports.</p>"
               if "star-swarm" in registry else "")
    return f'''<section class="panel" id="working-activity">
            <h2>Working Activity</h2>
            <p>Privacy-safe daily summaries of working histories, separate from public default-branch commits
            and released snapshots. Reports can cover committed local/private project work.
            They do not count uncommitted edits, hours, effort, or release readiness. Never add these totals
            to the public charts: the same work may appear in both views.</p>
            {context}
            <p>Each row has its own fixed reporting window. Missing reports are unknown, not zero.
            Unclassified commits can include code, content, publication, and automated backups;
            they are not all coding. The hub never advances source report times during rendering.</p>
            <h3>28-Day Working-Volume Charts</h3>
            <p>Each graph ends on its report's last covered date, not today. Short reports leave N/A slots;
            longer reports show only their final 28 days. Table totals below cover each full report window.
            These commit counts are not code volume or effort, and must not be added to public graph totals.</p>
            {''.join(charts)}
            <div class="repositoryTable"><table><caption>Working-history coverage and reported commit counts</caption>
            <thead><tr><th scope="col">Project / scope</th><th scope="col">Reported window</th>
            <th scope="col">Working commits</th><th scope="col">Classification</th>
            <th scope="col">Report checked / coverage</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
            {''.join(details)}
            <p><a href="WORKING-ACTIVITY-INTERFACE.md">Privacy and export interface</a> ·
            <a href="REPOSITORY-HANDOFFS.md">One-at-a-time setup queue</a></p>
        </section>'''


def main():
    import argparse
    import render_index
    import render_project_suite_overview
    parser = argparse.ArgumentParser(description="Validate approved aggregate working reports without reading source histories")
    parser.add_argument("--check-file", type=Path, help="Check a prepared report before publishing it")
    args = parser.parse_args()
    coding, _ = render_index.classify_projects(render_project_suite_overview.load_projects())
    registry = project_registry(coding)
    try:
        if args.check_file:
            report = read_report(args.check_file)
            validate(report, registry)
            print(f'Valid working report: {report["project_id"]}; {sum(totals(report).values())} aggregate commits')
        else:
            reports = load_reports(render_index.ROOT, registry)
            print(f"Validated {len(reports)} working reports; {len(registry) - len(reports)} awaiting source reports")
    except (ValueError, TypeError, KeyError, OSError):
        raise SystemExit("Working report validation failed; check the documented allowlist, dates, coverage, and counts. No report published.") from None


if __name__ == "__main__":
    main()
