import unittest, tempfile, os, re

tmp = tempfile.TemporaryDirectory()
os.environ["SITE_DATA"] = tmp.name
import server as s


class Site(unittest.TestCase):
    def setUp(self):
        self.c = s.app.test_client()
        self.c.environ_base["REMOTE_ADDR"] = s.uid()
        self.token()

    def token(self):
        self.key = re.search('name=csrf value="(.*?)"', self.c.get("/auth").text)[1]

    def post(self, path, **fields):
        return self.c.post(path, data=dict(csrf=self.key, **fields))


class Basics(Site):
    def test_public_directory(self):
        r = self.c.get("/host-info", headers={"Origin": "https://jo13337.github.io"})
        self.assertEqual(r.headers["Access-Control-Allow-Origin"], "*")
        self.assertNotIn("Set-Cookie", r.headers)
        self.assertEqual(set(r.json), {"service", "protocol", "games", "topics"})
        self.assertNotIn("Access-Control-Allow-Origin", self.c.get("/auth").headers)

    def test_public_listener(self):
        from werkzeug.test import Client

        c = Client(s.public_app)
        self.assertEqual(c.get("/admin").status_code, 302)
        self.assertEqual(c.get("/forum").status_code, 200)

    def test_tunnel(self):
        url = "https://example.trycloudflare.com"
        r = self.c.get("/auth", base_url=url)
        self.assertIn("Secure", r.headers["Set-Cookie"])
        self.assertEqual(self.c.get("/admin", base_url=url).status_code, 302)
        self.assertEqual(
            self.c.post(
                "/auth", base_url=url, headers={"Origin": "https://bad.example"}
            ).status_code,
            403,
        )

    def test_remote_owner(self):
        from core import connect, g
        from remote_admin import issue

        name, pw = s.uid(), s.uid()
        self.post("/auth", action="register", name=name, pw=pw)
        from contextlib import closing

        with closing(connect()) as db, db:
            db.execute("update users set role='Owner' where name=?", (name,))
            with s.app.app_context():
                g.db = db
                code = issue(name)
        url = "https://unit.trycloudflare.com"
        c = s.app.test_client()

        def attempt(value):
            csrf = re.search(
                'name=csrf value="(.*?)"', c.get("/auth", base_url=url).text
            )[1]
            return c.post(
                "/auth",
                base_url=url,
                headers={"Origin": url},
                data=dict(csrf=csrf, action="in", name=name, pw=pw, remote_code=value),
            )

        self.assertEqual(attempt("").status_code, 403)
        self.assertEqual(attempt(code).location, "/admin")
        self.assertEqual(c.get("/admin", base_url=url).status_code, 200)
        c = s.app.test_client()
        self.assertEqual(attempt(code).status_code, 403)
        self.assertEqual(
            c.get("/", base_url=url).location, "https://jo13337.github.io/Igri-onlain/"
        )
        self.assertEqual(
            c.get("/catalog", base_url=url, buffered=True).status_code, 200
        )

    def test_museum(self):
        self.assertIn("classic.css", self.c.get("/?design=classic").text)
        self.assertNotIn("Домашняя страничка,", self.c.get("/classic.css").text)
        self.assertIn("Модем", self.c.get("/dial-up").text)

    def test_auth(self):
        self.assertEqual(self.c.post("/auth").status_code, 403)
        cred = dict(name=s.uid(), pw=s.uid())
        for a in ["register", "out", "in"]:
            self.assertEqual(self.post("/auth", action=a, **cred).status_code, 302)
            self.token()
        self.assertIn(cred["name"], self.c.get("/auth").text)
        self.assertEqual(self.c.get("/data/site.sqlite").status_code, 404)


import atexit, logging

atexit.register(logging.shutdown)
