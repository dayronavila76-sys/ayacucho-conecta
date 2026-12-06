from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json,sqlite3
from urllib.parse import urlparse,parse_qs
from app.models import db
from app.controllers.plan import generar
VIEWS=Path(__file__).resolve().parent/'app'/'views'
class Servidor(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(VIEWS),**kwargs)
    def responder(self,obj,status=200):
        data=json.dumps(obj,ensure_ascii=False,allow_nan=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        if self.path!='/api/itinerarios': return self.responder({'error':'Ruta no encontrada'},404)
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=10000: raise ValueError('Solicitud inválida')
            d=json.loads(self.rfile.read(n));
            if not isinstance(d,dict): raise ValueError('Solicitud inválida')
            self.responder(generar(d))
        except (ValueError,TypeError) as e: self.responder({'error':str(e)},400)
        except sqlite3.Error: self.responder({'error':'No se pudo guardar el itinerario.'},500)
    def do_GET(self):
        u=urlparse(self.path)
        if u.path=='/api/agencias':
            try:
                tarifa=float(parse_qs(u.query).get('max',['1000'])[0]); self.responder(db.consultar('SELECT * FROM agencias WHERE tarifa<=? ORDER BY tarifa',(tarifa,)))
            except ValueError: self.responder({'error':'Tarifa inválida'},400)
        else: super().do_GET()
if __name__=='__main__':
    db.iniciar(); print('Ayacucho Conecta: http://localhost:8000'); ThreadingHTTPServer(('127.0.0.1',8000),Servidor).serve_forever()
