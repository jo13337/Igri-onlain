"""Issue a short-lived second factor from the host computer."""

import hashlib
import secrets
import time

from server import app
from core import connect, g, one, run


def issue(name):
    user = one("select id from users where name=? and role='Owner'", name)
    if not user:
        raise ValueError("Указанный аккаунт владельца не найден.")
    code = secrets.token_hex(8)
    run("delete from remote_codes where user=? or expires<=?", user["id"], time.time())
    run(
        "insert into remote_codes values(?,?,?)",
        hashlib.sha256(code.encode()).hexdigest(),
        user["id"],
        time.time() + 600,
    )
    return code


if __name__ == "__main__":
    with app.app_context():
        with connect() as db:
            g.db = db
            db.execute("begin immediate")
            code = issue(input("Логин владельца: ").strip())
        print("Одноразовый код (10 минут):", code)
