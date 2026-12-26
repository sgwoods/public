import copy
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import working_activity as activity


class WorkingActivityTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "data/activity").mkdir(parents=True)
        counts = (10, 43, 24, 1, 14, 5, 3, 30, 36, 33, 23, 22, 17, 26, 36, 20, 23, 25)
        self.report = {
            "schema_version": "1.0", "project_id": "ai-briefing",
            "generated_at": "2026-10-22T18:12:10Z", "checked_at": "2026-10-22T18:12:10Z",
            "timezone": "America/Toronto", "scope": "working-default-branch",
            "report_basis": "hub-assisted-baseline", "uncommitted_work": "not_checked",
            "window_start": "2026-10-05", "window_end": "2026-10-23",
            "days": [{"date": (date(2026, 10, 5) + timedelta(days=index)).isoformat(),
                      "development": 0, "publication": 0, "automation": 0, "unclassified": count}
                     for index, count in enumerate(counts)],
        }
        (self.root / "data/activity/ai-briefing.json").write_text(json.dumps(self.report))
        self.now = datetime(2026, 10, 22, 19, tzinfo=timezone.utc)
        self.projects = [SimpleNamespace(project_id="ai-briefing", display_name="AI Briefing", project_page_href="ai-briefing.html"),
                         SimpleNamespace(project_id="confidential-project", display_name="Rental portal", project_page_href="confidential-project.html"),
                         SimpleNamespace(project_id="financial-planner", display_name="Personal planning", project_page_href="financial-planner.html")]
        self.registry = activity.project_registry(self.projects)

    def save_report(self, report):
        (self.root / f'data/activity/{report["project_id"]}.json').write_text(json.dumps(report))

    def svg_charts(self, page):
        return [ET.fromstring(svg) for svg in re.findall(r'<svg\b.*?</svg>', page, re.DOTALL)]

    def chart_days(self, chart):
        return {node.attrib["data-date"]: node for node in chart.iter() if "data-date" in node.attrib}

    def test_baseline_is_unclassified_not_development_or_released_work(self):
        activity.validate(self.report, self.registry, self.now)
        self.assertEqual(activity.totals(self.report), {"development": 0, "publication": 0, "automation": 0, "unclassified": 391})
        self.assertEqual(len(self.report["days"]), 18)
        page = activity.render(self.projects, self.root, self.now)
        self.assertIn("391 unclassified", page)
        self.assertIn("Baseline only; source export not yet established", page)
        self.assertIn("Zero classified development", page)
        self.assertIn("Awaiting source report", page)
        self.assertIn("Unknown, not zero", page)

    def test_private_source_fields_are_rejected_at_every_level(self):
        for key in ("source_commit", "repo_url", "branch", "commit_message", "files", "token"):
            for daily in (False, True):
                with self.subTest(key=key, daily=daily):
                    report = copy.deepcopy(self.report)
                    target = report["days"][0] if daily else report
                    target[key] = "must not be published"
                    with self.assertRaises(ValueError):
                        activity.validate(report, self.registry, self.now)

    def test_count_and_coverage_failures_never_become_zero(self):
        for value in (-1, True, "2", None):
            report = copy.deepcopy(self.report)
            report["days"][0]["development"] = value
            with self.assertRaises(ValueError):
                activity.validate(report, self.registry, self.now)
        for mutation in (lambda report: report["days"].pop(),
                         lambda report: report["days"].reverse(),
                         lambda report: report["days"].__setitem__(1, report["days"][0])):
            report = copy.deepcopy(self.report)
            mutation(report)
            with self.assertRaises(ValueError):
                activity.validate(report, self.registry, self.now)

    def test_firstmate_tooling_is_not_a_separate_work_series(self):
        report = copy.deepcopy(self.report)
        report["project_id"] = "firstmate"
        with self.assertRaises(ValueError):
            activity.validate(report, self.registry, self.now)
        self.assertNotIn("firstmate", self.registry)
        self.assertNotIn("Firstmate contributions", activity.render(self.projects, self.root, self.now))

    def test_star_swarm_and_aurora_remain_independent_projects(self):
        projects = self.projects + [
            SimpleNamespace(project_id="star-swarm", display_name="Star Swarm", project_page_href="star-swarm.html"),
            SimpleNamespace(project_id="aurora-galactica", display_name="Aurora", project_page_href="aurora-galactica.html"),
        ]
        registry = activity.project_registry(projects)
        self.assertNotIn("firstmate", registry)
        self.assertNotEqual(registry["star-swarm"]["href"], registry["aurora-galactica"]["href"])
        for key, daily_count in (("star-swarm", 1), ("aurora-galactica", 2)):
            report = copy.deepcopy(self.report)
            report["project_id"] = key
            for row in report["days"]:
                row["unclassified"] = daily_count
            (self.root / f"data/activity/{key}.json").write_text(json.dumps(report))
        reports = activity.load_reports(self.root, registry, self.now)
        self.assertEqual(activity.totals(reports["star-swarm"])["unclassified"], 18)
        self.assertEqual(activity.totals(reports["aurora-galactica"])["unclassified"], 36)
        self.assertEqual(activity.totals(reports["ai-briefing"])["unclassified"], 391)
        page = activity.render(projects, self.root, self.now)
        self.assertIn("independent parallel comparison with Aurora", page)
        self.assertIn("separate histories, releases, and work reports", page)

    def test_owner_export_can_replace_and_classify_a_baseline(self):
        report = copy.deepcopy(self.report)
        report["report_basis"] = "owner-approved-export"
        report["uncommitted_work"] = "present"
        report["days"][0].update(development=6, publication=2, automation=2, unclassified=0)
        activity.validate(report, self.registry, self.now)
        (self.root / "data/activity/ai-briefing.json").write_text(json.dumps(report))
        page = activity.render(self.projects, self.root, self.now)
        self.assertIn("6 classified development; 2 publication; 2 automation; 381 unclassified", page)
        self.assertIn("Owner-approved source export", page)
        self.assertNotIn("Baseline only", page)

    def test_future_naive_or_wrong_zone_reports_fail(self):
        for field, value in [("checked_at", "2099-01-01T00:00:00Z"),
                             ("generated_at", "2026-10-22T18:00:00"),
                             ("timezone", "UTC"), ("window_end", "2026-10-24")]:
            report = copy.deepcopy(self.report)
            report[field] = value
            with self.assertRaises(ValueError):
                activity.validate(report, self.registry, self.now)
        with self.assertRaisesRegex(ValueError, "^Invalid working report timestamp$"):
            activity.timestamp("do not echo this private value")

    def test_report_ages_without_rewriting_its_source_times(self):
        page = activity.render(self.projects, self.root, datetime(2026, 11, 1, tzinfo=timezone.utc))
        self.assertIn("report over 48 hours old", page)
        self.assertEqual(self.report["checked_at"], "2026-10-22T18:12:10Z")
        self.assertIn("October 22, 2026", page)

    def test_stale_threshold_is_over_48_hours_from_source_check_not_export(self):
        checked = activity.timestamp(self.report["checked_at"])
        self.report["generated_at"] = (checked + timedelta(hours=24)).isoformat()
        self.save_report(self.report)
        path = self.root / "data/activity/ai-briefing.json"
        original = path.read_bytes()
        for age, stale in ((timedelta(hours=47, minutes=59), False),
                           (timedelta(hours=48), False),
                           (timedelta(hours=48, seconds=1), True)):
            with self.subTest(age=age):
                page = activity.render(self.projects, self.root, checked + age)
                figure = re.search(r'<figure\b.*?</figure>', page, re.DOTALL).group()
                self.assertEqual("report over 48 hours old" in page, stale)
                self.assertEqual("report over 48 hours old" in figure, stale)
                self.assertIn("Source checked: October 22, 2026 at 2:12 PM", figure)
                self.assertIn("Graph window: 2026-09-25 through 2026-10-22", figure)
                self.assertEqual(path.read_bytes(), original)

    def test_rental_and_personal_finance_have_distinct_missing_rows(self):
        page = activity.render(self.projects, self.root, self.now)
        self.assertIn('href="confidential-project.html">Rental portal', page)
        self.assertIn('href="financial-planner.html">Personal planning', page)
        self.assertEqual(page.count("Awaiting source report"), 2)

    def test_svg_has_28_ordered_date_slots_and_exact_reported_counts(self):
        page = activity.render(self.projects, self.root, self.now)
        chart, = self.svg_charts(page)
        self.assertEqual(chart.attrib["role"], "img")
        self.assertIn("AI Briefing: 28-day working commit chart", chart.attrib["aria-label"])
        self.assertIn("America/Toronto; 18 of 28 dates reported; 391 reported commits", chart.attrib["aria-label"])
        days = self.chart_days(chart)
        expected_dates = [(date(2026, 9, 25) + timedelta(days=offset)).isoformat() for offset in range(28)]
        self.assertEqual(list(days), expected_dates)
        self.assertEqual(sum(int(node.attrib["data-total"]) for node in days.values()
                             if node.attrib["data-total"] != "N/A"), 391)
        for row in self.report["days"]:
            node = days[row["date"]]
            self.assertEqual(int(node.attrib["data-total"]), row["unclassified"])
            segments = {child.attrib["data-category"]: child for child in node
                        if "data-category" in child.attrib}
            self.assertEqual(set(segments), set(activity.CATEGORIES))
            for category, segment in segments.items():
                self.assertEqual(int(segment.attrib["data-count"]), row[category])
                self.assertAlmostEqual(float(segment.attrib["height"]), row[category] / 43 * 100, places=3)
                self.assertEqual(int(segment.attrib["x"]), 40 + expected_dates.index(row["date"]) * 23)
        self.assertEqual(days["2026-10-22"].attrib["data-partial"], "true")
        self.assertEqual(days["2026-10-21"].attrib["data-partial"], "false")
        self.assertIn("partial through recorded check time", ''.join(days["2026-10-22"].itertext()))
        self.assertIn("Graph window: 2026-09-25 through 2026-10-22", page)
        self.assertIn("Chart subtotal: 391", page)
        self.assertIn("must not be added to public graph totals", page)
        self.assertIn("not a code or effort measure", page)

    def test_category_segments_stack_from_baseline_using_counts(self):
        self.report["days"][0].update(development=6, publication=2, automation=2, unclassified=3)
        self.save_report(self.report)
        chart, = self.svg_charts(activity.render(self.projects, self.root, self.now))
        node = self.chart_days(chart)["2026-10-05"]
        self.assertEqual(node.attrib["data-total"], "13")
        y = 122.0
        for segment in node:
            if "data-category" not in segment.attrib:
                continue
            category = segment.attrib["data-category"]
            count = self.report["days"][0][category]
            height = count / 43 * 100
            y -= height
            self.assertEqual(int(segment.attrib["data-count"]), count)
            self.assertAlmostEqual(float(segment.attrib["height"]), height, places=3)
            self.assertAlmostEqual(float(segment.attrib["y"]), y, places=3)

    def test_fully_reported_zero_window_is_not_missing_or_invalid_geometry(self):
        end = date(2026, 10, 23)
        self.report["window_start"] = (end - timedelta(days=28)).isoformat()
        self.report["days"] = [
            {"date": (end - timedelta(days=28 - offset)).isoformat(),
             **dict.fromkeys(activity.CATEGORIES, 0)} for offset in range(28)]
        self.save_report(self.report)
        page = activity.render(self.projects, self.root, self.now)
        chart, = self.svg_charts(page)
        self.assertIn("28 of 28 dates reported; 0 reported commits", chart.attrib["aria-label"])
        for node in self.chart_days(chart).values():
            self.assertEqual(node.attrib["data-total"], "0")
            for segment in node:
                if "data-count" in segment.attrib:
                    self.assertEqual(segment.attrib["height"], "0.000")
                    self.assertEqual(segment.attrib["y"], "122.000")

    def test_zero_counts_are_distinct_from_uncovered_dates_and_missing_reports(self):
        self.report["days"][0]["unclassified"] = 0
        self.save_report(self.report)
        page = activity.render(self.projects, self.root, self.now)
        chart, = self.svg_charts(page)
        days = self.chart_days(chart)
        self.assertEqual(days["2026-10-05"].attrib["data-total"], "0")
        self.assertEqual(days["2026-09-25"].attrib["data-total"], "N/A")
        missing = days["2026-09-25"]
        self.assertIn("N/A, outside report coverage", ''.join(missing.itertext()))
        self.assertFalse(any("data-count" in child.attrib for child in missing))
        for project in self.projects:
            self.assertIn(f'data-working-chart="{project.project_id}"', page)
        self.assertEqual(page.count("N/A: no approved report."), 2)
        self.assertEqual(len(self.svg_charts(page)), 1)

    def test_chart_uses_only_last_28_days_while_table_keeps_own_report_window(self):
        end = date(2026, 10, 23)
        self.report["window_start"] = (end - timedelta(days=56)).isoformat()
        self.report["days"] = [
            {"date": (end - timedelta(days=56 - offset)).isoformat(),
             "development": 1 if offset >= 28 else 1000,
             "publication": 2 if offset >= 28 else 0, "automation": 0, "unclassified": 0}
            for offset in range(56)]
        self.save_report(self.report)
        other = copy.deepcopy(self.report)
        other.update(project_id="confidential-project", window_start="2026-10-01", window_end="2026-10-02")
        other["days"] = [{"date": "2026-10-01", "development": 7, "publication": 0,
                          "automation": 0, "unclassified": 0}]
        self.save_report(other)
        page = activity.render(self.projects, self.root, self.now)
        first, second = self.svg_charts(page)
        self.assertEqual(sum(int(node.attrib["data-total"]) for node in self.chart_days(first).values()), 84)
        self.assertEqual(self.chart_days(second)["2026-10-01"].attrib["data-total"], "7")
        self.assertEqual(list(self.chart_days(second))[-1], "2026-10-01")
        self.assertIn("Chart subtotal: 84", page)
        self.assertIn("Chart subtotal: 7", page)
        self.assertIn("<td>28084</td>", page)
        self.assertIn("Table totals below cover each full report window", page)

    def test_every_passed_project_is_shown_even_when_all_reports_are_missing(self):
        (self.root / "data/activity/ai-briefing.json").unlink()
        extra = SimpleNamespace(project_id="approved-example", display_name="Approved example",
                                project_page_href="approved-example.html")
        projects = self.projects + [extra]
        page = activity.render(projects, self.root, self.now)
        self.assertEqual(len(self.svg_charts(page)), 0)
        self.assertEqual(page.count("Awaiting source report"), len(projects))
        self.assertEqual(page.count("N/A: no approved report."), len(projects))
        for project in projects:
            self.assertIn(f'data-working-chart="{project.project_id}"', page)
            self.assertIn(project.display_name, page)

    def test_stale_chart_preserves_window_source_check_time_and_report_bytes(self):
        path = self.root / "data/activity/ai-briefing.json"
        original = path.read_bytes()
        current = activity.render(self.projects, self.root, self.now)
        stale = activity.render(self.projects, self.root, self.now + timedelta(days=30))
        self.assertEqual(ET.tostring(self.svg_charts(current)[0]), ET.tostring(self.svg_charts(stale)[0]))
        figure = re.search(r'<figure\b.*?</figure>', stale, re.DOTALL).group()
        self.assertIn("report over 48 hours old", figure)
        self.assertIn("Source checked: October 22, 2026 at 2:12 PM", figure)
        self.assertIn("Graph window: 2026-09-25 through 2026-10-22", figure)
        self.assertEqual(path.read_bytes(), original)

    def test_chart_and_missing_project_metadata_are_html_escaped(self):
        name = 'Approved <script>alert("x")</script> & example'
        key = 'approved-"<&'
        projects = [SimpleNamespace(project_id=key, display_name=name,
                                    project_page_href='example.html?x="quoted"&y=<tag>')]
        report = copy.deepcopy(self.report)
        report["project_id"] = key
        (self.root / "data/activity/ai-briefing.json").unlink()
        self.save_report(report)
        page = activity.render(projects, self.root, self.now)
        chart, = self.svg_charts(page)
        self.assertIn(name, chart.attrib["aria-label"])
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt; &amp; example", page)
        self.assertIn('data-working-chart="approved-&quot;&lt;&amp;"', page)
        self.assertIn('href="example.html?x=&quot;quoted&quot;&amp;y=&lt;tag&gt;"', page)
        (self.root / f"data/activity/{key}.json").unlink()
        missing = activity.render(projects, self.root, self.now)
        self.assertNotIn("<script>", missing)
        self.assertIn('data-working-chart="approved-&quot;&lt;&amp;"', missing)
        self.assertIn("N/A: no approved report.", missing)

    def test_unknown_ids_duplicate_keys_and_mismatched_filenames_fail(self):
        report = copy.deepcopy(self.report)
        report["project_id"] = "kanban-web-migration"
        with self.assertRaises(ValueError):
            activity.validate(report, self.registry, self.now)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data/activity").mkdir(parents=True)
            path = root / "data/activity/other.json"
            path.write_text(json.dumps(self.report))
            with self.assertRaises(ValueError):
                activity.load_reports(root, self.registry, self.now)
            path.write_text('{"project_id":"hidden", "project_id":"ai-briefing"}')
            with self.assertRaisesRegex(ValueError, "Duplicate JSON field"):
                activity.read_report(path)


if __name__ == "__main__":
    unittest.main()
