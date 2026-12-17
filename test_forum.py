import test_site as t
from core import connect


class Forum(t.Site):
    def test_forum(self):
        name = t.s.uid()
        self.post("/auth", action="register", name=name, pw=t.s.uid())
        self.token()
        self.assertEqual(self.c.get("/forum").status_code, 200)
        self.assertIn("Шахматы", self.c.get("/club?q=шахматы").text)
        db = connect()
        self.addCleanup(db.close)
        v = db.execute("select * from releases limit 1").fetchone()
        r = self.post(
            "/forum",
            section="Баги",
            game=v["game"],
            v=v["id"],
            body="<script>bad()</script>",
            steps="click",
            title="bug",
        )
        self.assertEqual(r.status_code, 302)
        self.assertIn("&lt;script&gt;", self.c.get(r.location).text)
        self.assertEqual(self.post(r.location, action="manage").status_code, 403)
        self.assertEqual(
            self.post(r.location, action="reply", body="hello").status_code, 302
        )
        db.execute("update users set role='Moderator' where name=?", (name,))
        db.commit()
        self.assertEqual(
            self.post(
                r.location,
                action="manage",
                title="bug",
                section="Баги",
                status="FIXED",
                fix=v["id"],
                locked="1",
            ).status_code,
            302,
        )
        self.assertIn("FIXED", self.c.get(r.location).text)
        for word in ["f.u uCk", "х у\u200bй", "п1здa"]:
            self.assertEqual(
                self.post(r.location, action="reply", body=word).status_code, 400
            )
        self.assertEqual(
            self.post(r.location, action="reply", body="hello").status_code, 403
        )
