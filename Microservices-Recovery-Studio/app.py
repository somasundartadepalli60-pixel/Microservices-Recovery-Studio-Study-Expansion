"""Local HTTP application with bounded requests and isolated experiment history."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json, sqlite3, secrets, re
from http.cookies import SimpleCookie
from engine import simulate
ROOT=Path(__file__).resolve().parent
DB=ROOT/'experiments.sqlite3'
def connect():
    db=sqlite3.connect(DB)
    db.execute('CREATE TABLE IF NOT EXISTS experiments(id INTEGER PRIMARY KEY, owner TEXT NOT NULL, result TEXT NOT NULL)')
    return db
class Handler(BaseHTTPRequestHandler):
    def session(self):
        cookie=SimpleCookie()
        try: cookie.load(self.headers.get('Cookie',''))
        except Exception: pass
        value=cookie.get('lab')
        return value.value if value and re.fullmatch('[a-f0-9]{64}',value.value) else secrets.token_hex(32)
    def send(self,status,data,kind='application/json',owner=None):
        if kind=='application/json': data=json.dumps(data,allow_nan=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Security-Policy',"default-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        if owner: self.send_header('Set-Cookie',f'lab={owner}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        owner=self.session()
        assets={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','text/javascript'),'/style.css':('style.css','text/css')}
        if self.path in assets:
            name,kind=assets[self.path]; return self.send(200,(ROOT/'static'/name).read_bytes(),kind,owner)
        if self.path=='/api/history':
            with connect() as db: rows=db.execute('SELECT id,result FROM experiments WHERE owner=? ORDER BY id DESC LIMIT 30',(owner,)).fetchall()
            return self.send(200,[dict(id=i,result=json.loads(r)) for i,r in rows],owner=owner)
        self.send(404,{'error':'Not found'})
    def do_POST(self):
        owner=self.session()
        if self.headers.get('Origin') not in (None,'http://127.0.0.1:8000','http://localhost:8000'): return self.send(403,{'error':'Invalid origin'})
        if self.path!='/api/run': return self.send(404,{'error':'Not found'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=16384: raise ValueError('Invalid request size')
            result=simulate(json.loads(self.rfile.read(size)))
            with connect() as db: db.execute('INSERT INTO experiments(owner,result) VALUES (?,?)',(owner,json.dumps(result)))
            self.send(200,result,owner=owner)
        except (ValueError,TypeError) as exc: self.send(400,{'error':str(exc)},owner=owner)
# Extend the established server with an isolated experiment workbench.
from study.http import attach
from study_modes import MODES as STUDY_MODES
import os as _study_os

Handler = attach(Handler, STUDY_MODES, ROOT,
                 Path(_study_os.environ.get('STUDY_DB', str(ROOT / 'studies.sqlite3'))))

if __name__=='__main__':
    print('Open http://127.0.0.1:8000'); ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
