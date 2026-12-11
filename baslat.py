#!/usr/bin/env python3
"""Mini Craft'ı localhost üzerinde sunup varsayılan tarayıcıda açar."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import webbrowser


HOST = "127.0.0.1"
PORT = 47329
URL = f"http://localhost:{PORT}/"


def main():
    server = ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
    print(f"Mini Craft açılıyor: {URL}")
    print("Sunucuyu durdurmak için Ctrl+C tuşlarına basın.")
    webbrowser.open(URL)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nSunucu kapatılıyor...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
