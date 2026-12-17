from server import app, connect, g, account, one
from getpass import getpass

with app.app_context():
    g.db = connect()
    if one("select 1 from users where role='Owner'"):
        raise SystemExit("Owner already exists")
    name = input("Owner name: ")
    pw = getpass("Password (10+): ")
    if pw != getpass("Repeat: "):
        raise SystemExit("Mismatch")
    account(name, pw, "Owner")
    g.db.commit()
