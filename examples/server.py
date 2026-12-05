"""Runnable reference demo, not a GiNZA server. Python standard library only."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import webbrowser

WEB = Path(__file__).resolve().parents[1] / 'web'
VERSION = '0.1.0'
ASSETS = {'/': ('index.html','text/html; charset=utf-8'), '/favicon.ico': ('favicon.ico','image/x-icon'),
          '/static/favicon.png': ('favicon.png','image/png'),
          '/static/bootstrap.min.css': ('bootstrap.min.css','text/css; charset=utf-8'),
          '/static/nlp4j.css': ('nlp4j.css','text/css; charset=utf-8'),
          '/static/nlp4j.js': ('nlp4j.js','text/javascript; charset=utf-8'),
          '/static/app.js': ('app.js','text/javascript; charset=utf-8')}

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def send_bytes(self, status, body, kind):
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(body)
    def send_json(self, status, data):
        self.send_bytes(status, json.dumps(data, ensure_ascii=False).encode('utf-8'), 'application/json; charset=utf-8')
    def do_GET(self):
        path = urlparse(self.path).path
        if path == '/api/v1/info':
            return self.send_json(200, {'name':'nlp4j-web-ui-demo','version':VERSION,'status':'ready'})
        if path in ASSETS:
            name, kind = ASSETS[path]
            try: body = (WEB / name).read_bytes()
            except OSError: return self.send_json(404, {'error':'Asset unavailable'})
            return self.send_bytes(200, body, kind)
        self.send_json(404, {'error':'Not found'})
    def do_POST(self):
        if urlparse(self.path).path != '/api/v1/analyze':
            return self.send_json(404, {'error':'Not found'})
        if self.headers.get_content_type() != 'application/json':
            return self.send_json(415, {'error':'Expected application/json'})
        try:
            size = int(self.headers.get('Content-Length','-1'))
            if size < 0: raise ValueError()
            if size > 4*1024*1024: return self.send_json(413, {'error':'Request too large'})
            data = json.loads(self.rfile.read(size).decode('utf-8'))
            text = data.get('text') if isinstance(data, dict) else None
            if not isinstance(text,str): raise ValueError()
            text.encode('utf-8')
        except (ValueError, UnicodeError):
            return self.send_json(400, {'error':'Expected JSON object with string text'})
        self.send_json(200, {'text':text,'length':len(text),'demo':True})

def parse_args(argv=None):
    p = argparse.ArgumentParser(description='NLP4J | Example Server', formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    p.add_argument('--host', default='127.0.0.1', help='IPv4 bind address')
    p.add_argument('-p','--port',type=int,default=8080,help='Server port')
    p.add_argument('--open-browser',action='store_true',help='Open Web UI')
    p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args(argv)
    if not 1 <= a.port <= 65535: p.error('port must be between 1 and 65535')
    return a

def main():
    a=parse_args()
    with ThreadingHTTPServer((a.host,a.port),Handler) as server:
        base=f'http://{"127.0.0.1" if a.host=="0.0.0.0" else a.host}:{server.server_port}'
        print(f'NLP4J | Example Server {VERSION}\nHost    : {a.host}\nPort    : {server.server_port}\n\nWeb UI  : {base}/\nREST API: {base}/api/v1/analyze\nStatus  : Ready\nPress Ctrl+C to stop.',flush=True)
        if a.host not in ('127.0.0.1','localhost'): print('Warning: no authentication; restrict network access.',flush=True)
        if a.open_browser:
            try:
                if not webbrowser.open(base+'/'): print('Open the Web UI URL manually.')
            except Exception: print('Open the Web UI URL manually.')
        try: server.serve_forever()
        except KeyboardInterrupt: pass
if __name__ == '__main__': main()
