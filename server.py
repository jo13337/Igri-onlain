from core import app, os, uid, root, data
import catalog, editor, community, hub, desk, library

from migrations import migrate

migrate()

if __name__ == "__main__":
    from waitress import create_server
    import threading, time
    from host import lock, active

    with lock("worker"):
        if not active("supervisor"):
            (root / ".stop").unlink(missing_ok=True)
        srv = create_server(
            app,
            host=os.getenv("HOST", "127.0.0.1"),
            port=int(os.getenv("PORT", "8080")),
            max_request_body_size=67108864,
        )

        def shutdown():
            while not (root / ".stop").exists():
                time.sleep(0.4)
            srv.task_dispatcher.shutdown(cancel_pending=False, timeout=20)
            srv.close()

        threading.Thread(target=shutdown, daemon=True).start()
        srv.run()
