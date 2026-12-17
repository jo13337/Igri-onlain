from core import app, os, uid
import catalog, editor, community

if __name__ == "__main__":
    from waitress import serve

    serve(
        app,
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8080")),
        max_request_body_size=67108864,
    )
