from test_site import s
from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server
from threading import Thread
import logging

logging.getLogger("werkzeug").setLevel(logging.ERROR)
http = make_server("127.0.0.1", 0, s.app, threaded=True)
Thread(target=http.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome", headless=True)
    page = b.new_page()
    page.on("pageerror", lambda err: print("JS ERROR", str(err)[:150]))
    page.on("requestfailed", lambda req: print("failed", req.url[:75], req.failure))
    base = "http://127.0.0.1:" + str(http.server_port)
    for w in [380, 1280]:
        page.set_viewport_size(dict(width=w, height=800))
        page.goto(base)
        print(
            w,
            page.locator("#games .game").count(),
            page.evaluate("document.documentElement.scrollWidth"),
        )
        assert page.locator("#games .game").count() == 4
        page.locator('#games a[href^="/game"]').first.click(timeout=3000, force=True)
        print(page.url, page.evaluate("document.documentElement.scrollWidth"))
    for url in ["/auth", "/forum", "/404"]:
        page.goto(base + url)
        print(url, page.title())
    page.goto(base)
    for row in page.evaluate("GAMES"):
        page.goto(base + row["file"], wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(700)
        print(row["title"], page.title(), page.locator("canvas").count())
    b.close()
http.shutdown()
