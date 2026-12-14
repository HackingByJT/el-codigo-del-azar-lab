# Registro de simulaciones

NumPy default_rng. Las cifras son por escenario o grupo indicado. Las semillas identifican secuencias de cálculo, no fechas de corte.

| Programa | Semilla | Réplicas y unidad |
|---|---:|---|
| 3B pruebas.py | 20261213 | 1.000.000 binomiales por juego para repeticiones |
| 3C modelo.py | 31213 | 100.000 repartos por volumen, reutilizados para escenarios de costos |
| 3E modelo.py | 31213 | 20.000 trayectorias por liga para logística y 5.000 remuestreos por fechas para precisión |
| 3F deportes.py | 313 | 5.000 remuestreos por grupos temporales |
| 4A auditoria.py | 40401 | 50.000 sorteos por volumen y 5.000 remuestreos deportivos por días |
| 4B prueba.py | 41326 | 20.000 remuestreos por semanas para cada contraste MLB |
| 4C validar.py | 41213 | 30.000 máximos sobre 68 variantes por tamaño de bloque, una y dos semanas |
| 4D riesgo.py | 41413 | 10.000 trayectorias por serie y bloque de 1, 5 o 10 fechas, compartidas entre reglas. Después 100.000 sorteos por volumen para WinFall |
| Figuras/liquidez.py y atlas.py | 5109 | Misma simulación de 10.000 trayectorias por capital inicial de 4, 8, 12, 16 o 20 durante 30 turnos |

En 3A, 3D, 4E y 4F no se identificó un sorteo aleatorio independiente.

## Atlas B · Cash WinFall

En 4D se simulan 200.000 boletos uniformes de 6 entre 46, dentro de 1,2, 1,4, 1,6, 1,8 y 2,2 millones. Fondo fijo de 2.443.383 USD. Al efectivo se restan 400.000 USD y el gasto por boleto. La tasa se aplica después, solo sobre el beneficio positivo. Los pares de gasto y tasa son (0, 0 %), (0,05, 0 %), (0,05, 25 %) y (0,15, 35 %). La media ajustada pondera las medias condicionales por la probabilidad teórica de tres casos excluyentes, sin ganador de seis, ganador solo fuera del grupo o ganador dentro del grupo. Ver WinFall.csv. La simulación de 3C usa su propia secuencia.

## Atlas C · Calibración

Football-Data E0 y SP1 de 2025–26, columnas previas B365H, B365D y B365A. Dividir cada inverso por la suma de los tres. Ordenar de forma estable por desenlace y formar cinco grupos de 76 partidos por liga. Wilson con z = 1,96. H, D y A representan local, empate y visitante. La hora exacta no se acredita en este análisis.

## Atlas D · Once trayectorias y 5.444 señales

Las selecciones llegan de extraer.py. Por partido y modelo se elige el lado con mayor p × o − 1, donde o es la cuota decimal. El umbral se supera estrictamente, antes del gasto. Se trabaja con 100 unidades por trayectoria y c = 0,01 por unidad apostada.

- Premier League y LaLiga 2024–25, Bet365 previa de Football-Data, 5 %. Modelo logístico multiclase de 3E con C = 1. Ajuste en 2023–24 a partir de la diferencia Elo dividida por 200 y la diferencia de balances de goles por equipo suavizados con diez partidos.
- NBA 2025–26, media de cuotas del archivo de archangel0x01, 5 %. Elo de 3E con ventaja local de 35, escala 400 y K = 20.
- MLB 2023–2025, etiqueta ESPN BET del archivo. MLB 2026, DraftKings. Moneyline de cierre según el archivo de Kaggle. Umbral del 15 %. Elo y Bayes de 4C emplean la temporada anterior para ajuste, con resultados suspendidos diferidos.

Elo parte de puntuaciones iguales. La probabilidad local es 1 / (1 + 10 elevado a −(diferencia + 35)/400) para MLB y NBA. Se suman al local K × (resultado − probabilidad) y al visitante la cantidad opuesta. Bayes usa la diferencia Elo sin ventaja para formar cinco bandas con límites −100, −30, 30 y 100. En cada banda estima (victorias locales + 1)/(partidos + 2) en el ajuste. El Atlas D emplea K = 20 y α = 1.

La regla fija compromete una unidad por selección. Si el saldo no cubre todas las selecciones de la fecha con sus gastos, la cuenta fija se detiene. La fraccionada calcula cada posición sobre el mismo capital al inicio de la jornada. En el escenario base de riesgo.py se usa

`f = min(0.01, max(0, 0.25 * (p*o - 1 - c) / (o - 1 - c)))`

**f mide solo la apuesta. El tope del 1 % excluye el gasto.** La exposición es f × (1 + c). En estrés se usa la probabilidad reducida por el error y la cuota ajustada por el recorte de la ganancia. El cálculo preliminar de 3E no sustituye la regla final de 4D. Los 5.444 registros pueden incluir el mismo partido para distintos modelos.
