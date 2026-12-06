# Guion de demostración (15–16 minutos)
Grabar pantalla a 1080p, audio claro, etiquetas de episodio. Mostrar resultados de ejecución, no solo leer. A 2x, 15 minutos son 7:30.

## Episodio 1 · 0:00–1:00
Mostrar carátula UTP, título, integrantes y navegador. Decir: «Ayacucho Conecta busca reducir la incertidumbre de los turistas al organizar su visita. Presentamos las modalidades con agencia y por mi cuenta, la evolución del prototipo, código y pruebas».

## Episodio 2 · 1:00–4:00
Mostrar pantallas y explicar diseño centrado en personas: formulario etiquetado, elección de modalidad, paleta carmesí y azul, diseño adaptable. MVP1: preferencias, itinerario y validaciones. MVP2: clasificación y varias propuestas. MVP3: secuencia de ruta, exportación, respaldo offline y directorio. Son funcionalidades de una sola versión consolidada, no tres releases históricos. Mostrar el informe como antecedente sin afirmar que las capturas antiguas son de este código.

## Episodio 3 · 4:00–8:00
Abrir VS Code. main.py: inicia http.server, recibe JSON y devuelve respuestas. db.py: iniciar crea tablas; consultar recupera filas; guardar registra cabecera y detalle en una transacción. plan.py: validar días 1–14, presupuesto positivo, intereses y cantidad; filtrar catálogo, combinar visitas y calcular saldo; invocar predecir y guardar. ia.py: datos sintéticos, separación entrenamiento/prueba, comparación de 3 modelos y clasificación binaria. Mostrar HTML/CSS/JS, fetch, localStorage y sw.js. Mostrar tests/test_pmv.py. Explicar diferencia entre afinidad (categorías cubiertas) y probabilidad del modelo.

## Episodio 4 · 8:00–13:00
HU01: 3 días, S/300, Cultura e historia, 1 opción. En catálogo inicial se obtiene Plaza Mayor, Pampa y Wari por S/25 de entradas; saldo S/275. Mostrar ID.
HU02: probar 0 días, 15 días, presupuesto 0 y desmarcar intereses. Mostrar alertas y no generar registros.
HU03: 3 días, S/350, Cultura e historia y Naturaleza. Mostrar etiqueta y probabilidad, sin afirmar precisión clínica o comercial.
HU04: 6 opciones con los mismos datos. Comparar atractivos y costos.
HU05: descargar TXT, abrirlo, usar Imprimir / Guardar PDF. Esperar que el service worker se instale, activar Offline en DevTools Network, recargar y pulsar Ver último itinerario guardado. Volver a Online. Mostrar que la consulta funciona sin servidor pero no la generación nueva.
HU06: Con agencia, tarifa máxima 115. Mostrar dos operadores de ejemplo y explicar que contacto permanece deshabilitado hasta verificar una agencia real. Antes de grabar la versión evaluable, sustituir catálogo y agencias por datos reales con fuente. Si no se cuenta con ellos, declarar la limitación y no simular verificación.

## Episodio 5 · 13:00–15:30
Terminal: python -m unittest discover -s tests -v. Mostrar resultados reales. Las seis primeras pruebas cubren generación, días, presupuesto, intereses, falta de opciones y fallo de BD. Las tres adicionales cubren alternativas, IA y filtro. Ejecutar python -m app.models.ia y explicar exactitud, precisión, recall y F1 del experimento actual, no repetir automáticamente 85.83% del informe. Cerrar con limitaciones y mejora continua PDCA. No afirmar auditoría de accesibilidad sin realizarla.

Reparto sugerido: integrante 1 episodios 1–2; integrante 2 episodio 3; integrante 3 HU01–HU04; integrante 4 HU05–HU06 y episodio 5. Ajustar tiempos con ensayo.
