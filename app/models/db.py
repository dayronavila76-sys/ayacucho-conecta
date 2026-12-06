import sqlite3
from contextlib import closing
from pathlib import Path
DB = Path(__file__).resolve().parents[2] / 'ayacucho.db'
ATRACTIVOS = [('Plaza Mayor','Cultura e historia',0,2),('Pampa de Ayacucho','Cultura e historia',10,3),('Complejo Arqueológico de Wari','Cultura e historia',15,3),('Templo de Santo Domingo','Cultura e historia',5,2),('Museo de Sitio Wari','Cultura e historia',10,2),('Mirador de Acuchimay','Naturaleza',0,2),('Aguas Turquesas de Millpu','Naturaleza',20,5),('Bosque de Puyas de Raimondi','Naturaleza',10,4),('Mercado Central','Gastronomía',25,2),('Barrio de Santa Ana','Cultura e historia',0,2),('Quinua','Cultura e historia',5,3),('Cangallo','Aventura',30,5)]
def iniciar(db=DB):
    with closing(sqlite3.connect(db)) as c, c:
        c.executescript('''CREATE TABLE IF NOT EXISTS atractivos(id INTEGER PRIMARY KEY,nombre TEXT,interes TEXT,costo REAL,duracion INTEGER);
        CREATE TABLE IF NOT EXISTS itinerarios(id INTEGER PRIMARY KEY,dias INTEGER,presupuesto REAL,intereses TEXT,costo_estimado REAL,creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS itinerario_detalle(itinerario_id INTEGER REFERENCES itinerarios(id),atractivo_id INTEGER REFERENCES atractivos(id),dia INTEGER);
        CREATE TABLE IF NOT EXISTS agencias(id INTEGER PRIMARY KEY,nombre TEXT,tarifa REAL,contacto TEXT,verificada INTEGER);''')
        if not c.execute('SELECT COUNT(*) FROM atractivos').fetchone()[0]:
            c.executemany('INSERT INTO atractivos(nombre,interes,costo,duracion) VALUES (?,?,?,?)',ATRACTIVOS)
        if not c.execute('SELECT COUNT(*) FROM agencias').fetchone()[0]:
            c.executemany('INSERT INTO agencias(nombre,tarifa,contacto,verificada) VALUES (?,?,?,?)',[('Operador demostrativo A',90,'',0),('Operador demostrativo B',110,'',0),('Operador demostrativo C',150,'',0)])
def consultar(sql,params=(),db=DB):
    with closing(sqlite3.connect(db)) as c:
        c.row_factory=sqlite3.Row
        return [dict(r) for r in c.execute(sql,params)]
def guardar(dias,presupuesto,intereses,items,db=DB):
    with closing(sqlite3.connect(db)) as c,c:
        cur=c.execute('INSERT INTO itinerarios(dias,presupuesto,intereses,costo_estimado) VALUES (?,?,?,?)',(dias,presupuesto,','.join(intereses),sum(a['costo'] for a in items)))
        ident=cur.lastrowid
        c.executemany('INSERT INTO itinerario_detalle VALUES (?,?,?)',[(ident,a['id'],a['dia']) for a in items])
        return ident
