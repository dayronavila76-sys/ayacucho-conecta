import unittest,tempfile,sqlite3
from pathlib import Path
from app.models import db
from app.controllers.plan import generar
class Pruebas(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.archivo=Path(self.tmp.name)/'test.db';db.iniciar(self.archivo);self.datos=dict(dias=3,presupuesto=300,intereses=['Cultura e historia'])
    def tearDown(self):self.tmp.cleanup()
    def test_01_generar_y_guardar(self):
        r=generar(self.datos,self.archivo)[0];self.assertEqual(r['costo'],25);self.assertEqual(len(db.consultar('SELECT * FROM itinerarios',db=self.archivo)),1)
    def test_02_dias_invalidos(self):
        for dias in [0,15]:
            with self.assertRaises(ValueError):generar(dict(self.datos,dias=dias),self.archivo)
    def test_03_presupuesto_invalido(self):
        for p in [0,-5,'abc']:
            with self.assertRaises(ValueError):generar(dict(self.datos,presupuesto=p),self.archivo)
    def test_04_sin_intereses(self):
        with self.assertRaises(ValueError):generar(dict(self.datos,intereses=[]),self.archivo)
        self.assertEqual(db.consultar('SELECT * FROM itinerarios',db=self.archivo),[])
    def test_05_presupuesto_insuficiente(self):
        with self.assertRaises(ValueError):generar(dict(self.datos,presupuesto=1,intereses=['Aventura']),self.archivo)
    def test_06_error_bd(self):
        with self.assertRaises(sqlite3.Error):generar(self.datos,self.archivo/'inexistente.db')
    def test_07_varias_opciones(self):
        r=generar(dict(self.datos,cantidad=6,intereses=['Cultura e historia','Naturaleza']),self.archivo);self.assertEqual(len(r),6);self.assertEqual(len({tuple(a['id'] for a in o['items']) for o in r}),6)
    def test_08_ia(self):
        r=generar(self.datos,self.archivo)[0];self.assertIn(r['clasificacion'],['Adecuado','No adecuado']);self.assertTrue(0<=r['confianza']<=100)
    def test_09_agencias(self):
        r=db.consultar('SELECT * FROM agencias WHERE tarifa<=?',(115,),self.archivo);self.assertEqual(len(r),2);self.assertTrue(all(not a['verificada'] for a in r))
if __name__=='__main__':unittest.main()
