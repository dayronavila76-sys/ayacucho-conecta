# Prueba de concepto reproducible: registros sintéticos, no turistas reales.
import random
from functools import lru_cache
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix

def datos():
    r=random.Random(42); x=[]; y=[]
    for _ in range(120):
        cobertura=r.uniform(0.15,1); proporcion=r.uniform(0,1.4); afinidad=r.uniform(0.3,1)
        etiqueta=int(cobertura>=0.55 and proporcion<=1 and afinidad>=0.6)
        if r.random()<0.08: etiqueta=1-etiqueta
        x.append([cobertura,proporcion,afinidad]); y.append(etiqueta)
    return x,y
@lru_cache(maxsize=1)
def modelo():
    x,y=datos(); m=RandomForestClassifier(n_estimators=50,max_depth=5,random_state=42); m.fit(x,y); return m

def evaluar():
    x,y=datos(); a,b,c,d=train_test_split(x,y,test_size=.3,random_state=42,stratify=y)
    for m in [RandomForestClassifier(n_estimators=50,max_depth=5,random_state=42),DecisionTreeClassifier(random_state=42),LogisticRegression(max_iter=1000)]:
        m.fit(a,c); p=m.predict(b)
        print(type(m).__name__, 'exactitud:',round(accuracy_score(d,p)*100,2),'precision:',round(precision_score(d,p,zero_division=0)*100,2),'recall:',round(recall_score(d,p,zero_division=0)*100,2),'F1:',round(f1_score(d,p,zero_division=0)*100,2)); print(confusion_matrix(d,p))

def predecir(cobertura,proporcion,afinidad):
    m=modelo(); fila=[[cobertura,proporcion,afinidad]]
    return {'clasificacion':'Adecuado' if m.predict(fila)[0] else 'No adecuado','confianza':round(float(m.predict_proba(fila)[0][1])*100,1)}
if __name__=='__main__': evaluar()
