import unittest

from parse_sublime_dump import parse_dump
from sync_library import merge


class NewsletterTitleTests(unittest.TestCase):
    url = "http://links.example.com/s/vb/Example_123/27"

    def sync(self, title, state):
        dump = f"1. **{title}** (link)\nSource: {self.url}\n"
        return merge(state, parse_dump(dump, "Everything I'm Reading"), "2026-12-12")

    def test_url_titles_use_domain_and_keep_original_link(self):
        for title in (
            self.url,
            self.url.removeprefix("http://"),
            self.url.replace("http:", "https:") + "?utm_source=email",
        ):
            with self.subTest(title=title):
                item, = self.sync(title, {"items": []})
                self.assertEqual(item["title"], "links.example.com")
                self.assertEqual(item["url"], self.url)

    def test_real_title_survives_duplicate_with_url_title(self):
        state = {"items": []}
        title = "On Background — The Race for Creator Talent"
        self.sync(title, state)
        self.assertEqual(self.sync(self.url, state), [])
        self.assertEqual(state["items"][0]["title"], title)


if __name__ == "__main__":
    unittest.main()
