import json
from pathlib import Path
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET

from scripts.build_study_pages import PLAN, SITE_URL, build


class StudyPagesTest(unittest.TestCase):
    def test_published_entries_match_directory_and_sitemap(self):
        plan = json.loads(PLAN.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            site = Path(directory)
            build(site, SITE_URL)
            study = site / "study"
            index = (study / "index.html").read_text()
            articles = {p.parent.relative_to(study).as_posix() + "/"
                        for p in study.glob("*/*/*/index.html")}
            self.assertEqual(len(articles), 2 * len(plan["entries"]))
            self.assertEqual(set(re.findall(r'<a [^>]*href="([^"]+)"', index)), articles)
            urls = {el.text for el in ET.parse(site / "sitemap.xml").findall(".//{*}loc")}
            self.assertEqual(urls, {f"{SITE_URL}/study/{route}" for route in articles | {""}})
            for route in articles:
                page = (study / route / "index.html").read_text()
                self.assertIn(f'rel="canonical" href="{SITE_URL}/study/{route}"', page)
                for link in re.findall(r'<a [^>]*href="([^"]+)"', page.split("</nav>")[0]):
                    self.assertTrue((study / route / link / "index.html").is_file(), route)
