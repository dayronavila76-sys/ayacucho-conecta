import math
from itertools import combinations
from app.models import db
CATEGORIAS=['Cultura e historia','Naturaleza','Gastronomía','Aventura']
def generar(datos,archivo=db.DB):
    dias=datos.get('dias'); presupuesto=datos.get('presupuesto'); intereses=datos.get('intereses'); cantidad=datos.get('cantidad',1)
    if type(dias)!=int or not 1<=dias<=14: raise ValueError('Ingresa entre 1 y 14 días.')
    if type(presupuesto) not in (int,float) or not math.isfinite(presupuesto) or presupuesto<=0: raise ValueError('Ingresa un presupuesto positivo.')
    if not isinstance(intereses,list) or not intereses or any(i not in CATEGORIAS for i in intereses): raise ValueError('Selecciona al menos un interés válido.')
    if type(cantidad)!=int or not 1<=cantidad<=6: raise ValueError('Selecciona entre 1 y 6 opciones.')
    catalogo=db.consultar('SELECT * FROM atractivos ORDER BY id',db=archivo)
    candidatos=[a for a in catalogo if a['interes'] in intereses and a['costo']<=presupuesto]
    # Una visita por día; se generan combinaciones distintas y se respetan costos de entradas.
    opciones=[]
    for n in range(min(dias,len(candidatos)),0,-1):
        for grupo in combinations(candidatos,n):
            costo=sum(a['costo'] for a in grupo)
            if costo<=presupuesto:
                items=[dict(a,dia=i+1) for i,a in enumerate(grupo)]
                afinidad=len(set(a['interes'] for a in items))/len(set(intereses))
                from app.models.ia import predecir
                pred=predecir(n/dias,costo/presupuesto,afinidad)
                opciones.append(dict(items=items,costo=costo,saldo=round(presupuesto-costo,2),afinidad=round(afinidad*100,1),**pred))
                if len(opciones)>=cantidad: break
        if len(opciones)>=cantidad: break
    if not opciones: raise ValueError('No hay atractivos que coincidan con las preferencias y el presupuesto.')
    for op in opciones: op['id']=db.guardar(dias,presupuesto,intereses,op['items'],archivo)
    return opciones
