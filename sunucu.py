# Panoyu bilgisayarinizda kucuk bir yerel adresten acar.
# Tarayici eski surumu hafizada tutmasin diye her istekte dosyayi yeniden yollar.
import http.server, socketserver, webbrowser, os, sys, threading
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Isleyici(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, must-revalidate')
        self.send_header('Expires', '0')
        super().end_headers()
    def log_message(self, *a): pass
sayfa = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
for port in range(8770, 8790):
    try:
        srv = socketserver.TCPServer(('127.0.0.1', port), Isleyici); break
    except OSError:
        continue
else:
    print('Bos port bulunamadi.'); input(); sys.exit(1)
adres = f'http://localhost:{port}/{sayfa}'
print('Pano acildi:', adres)
print('Isiniz bitince bu pencereyi kapatin.')
threading.Timer(0.6, lambda: webbrowser.open(adres)).start()
srv.serve_forever()
