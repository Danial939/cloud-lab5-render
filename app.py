"""Small WSGI application for lab 5."""
import json
import os
from wsgiref.simple_server import make_server

VERSION = "2.0"
MESSAGE = "Приложение обновлено: второй релиз на Render."

def application(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    if environ.get("REQUEST_METHOD", "GET") not in ("GET", "HEAD"):
        status, content_type, body = "405 Method Not Allowed", "text/plain; charset=utf-8", "Метод не поддерживается"
    elif path == "/":
        status, content_type = "200 OK", "text/html; charset=utf-8"
        body = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Лабораторная №5 — Render</title>
<style>body{{margin:0;background:#f5f6fa;color:#192139;font:16px system-ui,sans-serif}}main{{max-width:680px;margin:12vh auto;padding:32px;background:white;border-radius:12px;border:1px solid #e1e4ec}}h1{{font-size:30px}}.version{{color:#5146a6;font-weight:bold}}a{{color:#5146a6}}@media(max-width:740px){{main{{margin:24px;padding:24px}}}}</style></head>
<body><main><p class="version">Версия {VERSION}</p><h1>Технологии облачных вычислений</h1><h2>Лабораторная работа №5</h2><p>{MESSAGE}</p><p>Демонстрационное Python-приложение для модели PaaS.</p><p><a href="/health">Проверить состояние приложения (JSON)</a></p></main></body></html>"""
    elif path == "/health":
        status, content_type = "200 OK", "application/json; charset=utf-8"
        body = json.dumps({"status": "ok", "version": VERSION}, ensure_ascii=False)
    else:
        status, content_type, body = "404 Not Found", "text/plain; charset=utf-8", "Страница не найдена"
    data = body.encode("utf-8")
    headers = [("Content-Type", content_type), ("Content-Length", str(len(data))), ("Cache-Control", "no-store")]
    if status.startswith("405"):
        headers.append(("Allow", "GET, HEAD"))
    start_response(status, headers)
    return [b"" if environ.get("REQUEST_METHOD") == "HEAD" else data]

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    with make_server("0.0.0.0", port, application) as server:
        print(f"Lab 5 version {VERSION}: listening on port {port}", flush=True)
        server.serve_forever()
