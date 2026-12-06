# Ayacucho Conecta
Prototipo académico reconstruido a partir del informe del curso Diseño de Productos y Servicios. Revisar y adaptar en equipo antes de entregar. No es una plataforma turística comercial.

## Ejecutar en Windows
1. Instalar Python 3.11 o posterior y VS Code. Abrir esta carpeta en VS Code.
2. En la terminal: `python -m pip install -r requirements.txt` (si python no funciona, usar `py`).
3. Ejecutar `python main.py` y abrir http://localhost:8000 en Chrome o Edge.
4. Para detener, Ctrl+C. La base ayacucho.db se crea automáticamente.

## Código
- main.py: servidor HTTP local y rutas GET/POST.
- app/models/db.py: tablas SQLite, catálogo inicial y persistencia con cierre de conexiones.
- app/controllers/plan.py: validación, combinaciones de atractivos, presupuesto y llamada a IA.
- app/models/ia.py: generación reproducible de 120 ejemplos sintéticos y Random Forest. Las tres variables son cobertura de días, relación costo/presupuesto y afinidad de categorías. La probabilidad no equivale a afinidad ni garantiza satisfacción.
- app/views: HTML, CSS, JS, manifest y service worker.
- tests/test_pmv.py: pruebas de backend con base temporal.

## Pruebas
`python -m unittest discover -s tests -v`
`python -m app.models.ia`
Los logs adjuntos corresponden a esta reconstrucción, no a las pruebas históricas del informe. La PoC evalúa 36 muestras retenidas de 120; los resultados pueden variar según versión de dependencias. El modelo de la aplicación se entrena con los 120 ejemplos después de la evaluación separada. No es validación con turistas reales.

## Alcance y pendientes
Los atractivos son lugares reales, pero sus costos y duraciones son datos demostrativos tomados o adaptados del informe, no tarifas comprobadas. Solo se calculan entradas, no transporte, alojamiento ni alimentación. La ruta es una secuencia esquemática, no una ruta geográfica optimizada. Se propone una visita por día. El directorio contiene agencias ficticias sin contactos: no se debe mostrar como verificado. Para cumplir la prueba con datos reales, reemplazar los registros por información comprobada y documentar fuente y fecha. En una base nueva, editar ATRACTIVOS y las filas de agencias en db.py antes de iniciar. En una base existente, hacer respaldo y actualizar filas con SQLite; no borrar datos sin respaldo. Habilitar contacto únicamente con URL HTTPS oficial comprobada y verificación documentada. El PDF se guarda usando el diálogo de impresión del navegador. El modo offline recupera el último itinerario y la interfaz previamente almacenada; no calcula rutas nuevas sin servidor. No se ha certificado WCAG ni probado en todos los navegadores. El servidor es para uso local, no producción.

Ver docs/guion_video.md para grabar. No atribuirse pruebas o trabajo que no se haya realizado; explicar y documentar las modificaciones propias y la asistencia recibida según las reglas del curso.
