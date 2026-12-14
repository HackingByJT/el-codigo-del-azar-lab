# El código del azar · Laboratorio reproducible

Corte histórico global confirmado por el autor el **12 de diciembre de 2026**. Las temporadas de cada prueba figuran en [fuentes.csv](fuentes.csv) y [Muestras.md](Muestras.md). El corte editorial no acredita un día de descarga ni una hora de disponibilidad de precios.

## Una cuenta completa sin descargar datos

Desde la raíz, con Python 3.12, ejecutar `python verificar.py`. Solo requiere la biblioteca estándar. El programa calcula las siete probabilidades del 6/46 por combinaciones, pondera los premios base y añade el valor esperado del reparto para cada volumen de ventas. Contrasta los cinco resultados con [Fondo.csv](Fase-3C/Fondo.csv). Con 1.400.000 boletos, el cobro medio teórico es 2,140605 dólares por boleto de dos dólares, antes de gastos e impuestos. No es una garantía de beneficio. También verifica las muestras, el puente de selecciones, las franjas, los dictámenes y el escenario combinado.

## Repetir una simulación original

En Linux o macOS, desde una copia de trabajo, ejecutar

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python Figuras/liquidez.py
cd Fase-3C
python modelo.py
```

El primer cálculo da un 71,45 % de interrupciones al comenzar con cuatro unidades. El segundo genera Laboratorio-3C.xlsx sin descargar insumos. En la hoja Fondo se pueden cotejar las cinco filas con el CSV. La primera media simulada es aproximadamente 2,433323. La media teórica de esa fila es 2,431484. Para repetir exactamente una simulación hay que conservar el orden de llamadas al generador.

## Dónde buscar

- [3A](Fase-3A/) y [3B](Fase-3B/) reúnen descripción e inferencia. [3C](Fase-3C/) y [3D](Fase-3D/) cubren los sorteos y matrices. [3E](Fase-3E/) y [3F](Fase-3F/) recogen modelos, escenarios internacionales y cruces.
- [4A](Fase-4A/) replica resultados. [4B](Fase-4B/) separa las pruebas temporales. [4C](Fase-4C/) estudia calendario y búsquedas múltiples. [4D](Fase-4D/) calcula el riesgo.
- [4E](Fase-4E/Dictamen.csv) conserva H01–H46 con su nivel, uso, hoja y filas. Consultar también Recursos.csv y Fórmulas.csv. Las afirmaciones D y E no están aprobadas como conclusiones. [4F](Fase-4F/) consolida las referencias. Las páginas de informes anteriores no equivalen a la edición de 224 páginas.
- [Figuras](Figuras/) incluye rutinas gráficas y datos agregados del Atlas C. [Parámetros](Parametros.md) recoge las semillas y reglas financieras. [Muestras](Muestras.md) presenta el diagnóstico de las exclusiones y el calendario.

## Alcance de la reproducción y derechos

Los CSV usan coma de separación, punto decimal y codificación UTF-8. En 3A la primera fila contiene el título. Los resultados proceden de hojas analíticas congeladas y conservan la precisión de cálculo. Para los análisis revisados de MLB usar 4C y 4D, no mezclar con la muestra inicial. Los textos de informes y fragmentos gráficos corresponden a las etapas de investigación. Se retiraron firmas y prosa con observaciones de terceros. Los cálculos conservan los parámetros de las reglas analizadas.

El inventario de 4F registra 95 entradas, con repeticiones por fase. Conserva las URL y las huellas originales. Una huella puede corresponder al extracto procesado, en particular ma.csv y na.csv. Se marca NO para redistribuir todos los insumos de terceros. No se encontró una autorización de redistribución documentada en el expediente. Verificar las condiciones vigentes con cada titular, también para usos comerciales de resultados derivados. No se otorga una licencia nueva.

Se excluyen originales externos, cuotas, calendarios, archivos por partido, selecciones y saldos diarios reconstruibles, filas de sorteos, extractos de evidencia, libros Excel completos, bases SQLite, manuscritos y PDF. Los códigos de descarga y los enlaces no conceden permiso de publicación. Mantener las descargas y cualquier credencial fuera del repositorio. Al ejecutar los programas se pueden generar nuevos archivos restringidos. Usar una copia privada y revisar los archivos antes de publicar.

La reproducción completa depende de recuperar las versiones de origen. Usar las URL y colocar los archivos en los directorios indicados por cada programa. Comprobar las huellas de fuentes.csv, fuentes.tsv y datos.sha256. Los archivos pueden haber cambiado. Los scripts históricos de preparación pueden requerir la base de fase 2 o el ZIP privado de fase 3. No se incluyen estos contenedores ni se garantiza su reconstrucción desde las descargas actuales. Los informes pueden requerir fuentes DejaVu. Los datos consolidados de 4A alimentan 4C y 4D. Los scripts de 4E requieren los Excel originales regenerados. La ejecución completa de las doce fases no se ha validado en un entorno limpio.

Para comprobar la integridad del paquete original antes de generar archivos, usar `sha256sum -c SHA256SUMS` desde la raíz. Trabajar siempre en una copia desechable. consolidar.py reemplaza Maestra.sqlite por defecto.

## Licencia

Código bajo licencia Apache 2.0 (ver `LICENSE`). Los datos crudos de
terceros no se redistribuyen: `fuentes.csv` enlaza cada fuente original con
su período, corte y estado de licencia.
