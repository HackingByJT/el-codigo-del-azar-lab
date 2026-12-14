# Cinco muestras y corrección del calendario

Página 91 original, actual 92. La hoja Cobertura de 4B registra 6.849 partidos de prueba, de los cuales 5.728 tenían precios utilizables. Los 1.121 restantes se excluyen de la comparación con el mercado. Siguen contando para la evaluación predictiva completa allí donde se calcula.

| Muestra | Fuente del resultado | Referencia | Prueba | Con cuota | Sin cruce válido |
|---|---|---|---:|---:|---:|
| MLB 2026 | MLB Stats API | DraftKings, exploratoria | 2.429 | 2.427 | 2 |
| MLB 2023 | MLB Stats API | ESPN BET según el archivo | 2.430 | 1.321 | 1.109 |
| NBA 2023–24 | Fixture Download | Media NBA | 1.230 | 1.220 | 10 |
| Premier 2025–26 | Football-Data E0 | Bet365 previa | 380 | 380 | 0 |
| LaLiga 2025–26 | Football-Data SP1 | Bet365 previa | 380 | 380 | 0 |

Las cuotas de béisbol y baloncesto proceden de los archivos de archangel0x01 en Kaggle. La etiqueta histórica no prueba la disponibilidad comercial. En 2026 la prueba principal con ESPN BET quedó sin resultado. La adenda de 4B separó la exploración con DraftKings.

Se reprodujeron las etapas de prueba.py con los insumos locales. En MLB 2023, 1.050 encuentros no tuvieron pareja por equipos y marcador en el extracto filtrado y otros 59 no coincidieron en fecha. En NBA 10 no tuvieron pareja por equipos y marcador. En MLB 2026 se descartaron dos por ambigüedad de identificadores. La tolerancia es un día en NBA y cero en MLB. Ninguna baja adicional provino del filtro de cuotas superiores a uno. Son causas del cruce observado, sin inferir por qué un proveedor omitió un partido. Ver Fase-4B/exclusiones.csv y cruces.py, que imprime faltantes acumulados por etapa.

**MLB 2025** ya había generado el hallazgo inicial. El protocolo de 4B la reserva como ajuste para 2026 y excluye volver a contarla como prueba independiente. Se vuelve a estudiar retrospectivamente en 4C.

## Páginas originales 99–101, actuales 101–103

Se volvió a calcular 2024–2025, primero con la fecha inicial y luego con la de reanudación. El código incorpora el resultado solo en fechas posteriores a su disponibilidad. Se mantuvieron los mismos 2.392 cruces y precios, con el mismo filtro estricto del 15 %. Se compararon las decisiones por identificador y lado, además de los totales.

| Modelo | Antes | Salen | Entran | Cambian de lado | Después |
|---|---:|---:|---:|---:|---:|
| Bayes | 668 | 25 | 9 | 0 | 652 |
| Elo | 673 | 0 | 0 | 0 | 673 |

**Las 16 selecciones de Bayes son una reducción neta.** Cambiaron las frecuencias de ajuste por banda y las probabilidades. En ambos modelos las probabilidades difirieron en los 2.392 partidos con tolerancia absoluta de 1e−12. En Elo ninguna decisión cruzó el umbral ni cambió de lado. El saldo de la muestra común se mantuvo en +40,939 unidades. La adición posterior de 38 partidos es otra operación. Aporta siete selecciones Elo y deja 680 con saldo +35,821.

Para repetir la comparación en una copia privada, ejecutar desde Fase-4C el archivo efecto.py con datos/MLB2024.json, datos/MLB2025.json, datos/F_Cruces.csv y Auditoria.xlsx de validar.py. El script recalcula ambas versiones y contrasta la corregida con las probabilidades guardadas. Los agregados están en cambios.csv y Puente 2025.csv. Desde Fase-4B, cruces.py utiliza los extractos ma.csv y na.csv de extraer.py y los calendarios de datos/.
