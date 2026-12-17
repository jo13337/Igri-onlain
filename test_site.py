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
