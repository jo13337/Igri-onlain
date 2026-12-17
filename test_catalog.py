from test_site import Site, s


class Catalog(Site):
    def test_catalog(self):
        import json, hashlib

        rows = json.loads(self.c.get("/games-list.js").text[10:-1])
        self.assertGreaterEqual(len(rows), 4)
        for row in rows[:4]:
            self.assertEqual(self.c.get(row["details"]).status_code, 200)
            self.assertEqual(
                self.c.get(row["thumb"], buffered=True).mimetype, "image/jpeg"
            )
            res = self.c.get(row["file"], follow_redirects=True, buffered=True)
            self.assertIn("sandbox", res.headers["Content-Security-Policy"])
            self.assertEqual(
                res.data,
                self.c.get(row["file"].replace("play", "download"), buffered=True).data,
            )
