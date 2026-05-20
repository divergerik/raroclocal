
<!-- CLASIFICACIÓN: USO INTERNO — Manual operativo para gestores financieros internos. Referenciable en respuestas al usuario. -->

# [KNOWLEDGE_BASE] - BASE DE CONOCIMIENTO CENTRAL      #


## 1. Fundamentos de RAROC

### 1.1 Definición de RAROC (Risk-Adjusted Return on Capital) <a name="definicion"></a>
El RAROC  o rentabilidad ajustada al riesgo es un indicador que permite medir la rentabilidad y la exposición al riesgo y que sirve como apoyo en la toma de decisiones para generar valor. Se obtiene como el cociente entre el resultado ajustado al riesgo y los requerimientos de capital asociados a una unidad operativa (cliente/unidad/operación). 

### 1.2 Propósito de RAROC en Banca March <a name="proposito"></a>

En Banca March, el RAROC es el marco que se ha fijado a la hora de **sancionar riesgos y operaciones** para **complementar la toma de decisiones**. Se solicita para ello la métrica y el informe asociado del cliente. De este modo, permite evaluar la relación rentabilidad-riesgo de una unidad operativa con respecto a su consumo de capital asociado. Además, permite dotar de **objetividad** el cálculo a la hora de **fijar un precio en las operaciones de activo** en base a la experiencia y contabilidad del banco, evaluando cuándo la operación está acorde con la rentabilidad exigida por los accionistas. 

### 1.3 Fórmula general del RAROC <a name="formula"></a>

La fórmula abreviada del RAROC es: `RAROC = Margen neto ajustado al riesgo / Requerimiento de capital regulatorio`.

La fórmula detallada de cálculo del RAROC es: `RAROC = (Margen - Coste de financiación - Coste estándar - Pérdidas por insolvencia)/(Requerimientos de capital (crédito) + Requerimientos de capital (operacional))`.

## 2. Componentes principales de la fórmula <a name="componentes"></a>



Por tanto, el RAROC obtenido es el nivel mínimo exigible a las operaciones y clientes que, cubriendo los diferentes costes de financiación, insolvencia y gastos generales, permite la generación de valor añadido. 

### 2.1 Numerador del RAROC: resultados ajustados al riesgo <a name="numerador"></a>
- **Margen**. Ingresos obtenidos por intereses y comisiones. 
- **Coste de financiación**. Coste asociado a la financiación de la operación de activo presentada (fijado por el Área Financiera), que incluye el coste asociado al tipo de interés (el Euríbor plazo) y el coste de liquidez, que viene recogido en los precios FTP actualizados anualmente. Además, hay otros costes financieros añadidos como el coste del aval de instituciones (ICO, FEI, SGR, …), el coste de cobertura de tipo fijo en operaciones a tipo fijo (fijado por Tesorería), impuesto AJDs en hipotecas, etc. Por tanto, el margen financiero se define como `margen financiero = margen - coste de financiación`.
- **Coste estándar o de estructura**. Coste operativo del banco a nivel operación (modelo desarrollado por Control de Gestión). Es un coste unitario en euros fijado por producto. Por tanto, el margen de explotación viene dado por `margen de explotación = margen financiero - coste estándar`.
- **Pérdidas por insolvencia**. Coste por riesgo de crédito asociado a la dotación de provisiones que conlleva la operación (fijado por la Circular 6/2021 de Banco de España), en base a la previsión de la situación de impago que se pueda dar. Además, si la operación está sujeta a riesgo país se incluye en este coste una prima de riesgo adicional en forma de dotación extraordinaria.  De este modo, se obtiene la siguiente equivalencia: `resultados ajustados al riesgo = margen de explotación - pérdidas por insolvencia`.

Así pues, el precio propuesto deberá cubrir los diferentes costes asociados a la operación o unidad operativa. 

### 2.2 Denominador del RAROC: consumo de capital <a name="denominador"></a>
El denominador del RAROC son los requerimientos de capital por riesgo de crédito y por riesgo operacional. Se trata de ver cuánta rentabilidad le estamos sacando a la unidad operativa tras la imputación de costes con respecto al consumo de capital. La normativa (CRR) establece unas ponderaciones (*Risk Weights*) en función de las características de la contraparte de la operación y de las garantías aportadas, de modo que cada operación de activo tiene un consumo de capital asociado. Adicionalmente, el porcentaje de requerimientos de capital regulatorio que han definido los supervisores (el Banco Central Europeo y el Banco de España) para Banca March es del 18%. 

Los requerimientos de capital por riesgo de crédito vienen dados por la siguiente fórmula: `Requerimiento de Capital (crédito) = [Exposición - Valor garantías (financieras)]*Ponderación por riesgo (%)*18%`. Por otro lado, los requerimientos de capital por riesgo operacional se calculan a través de la siguiente equivalencia: `Requerimiento de Capital (operacional) = 15% * Margen Bruto * 18%`. En comparación con el consumo de capital por riesgo de crédito, el consumo de capital por riesgo operacional es un valor despreciable.

#### 2.2.1 Densidad de los Activos Ponderados por Riesgo (APRs) <a name="APRs"></a>
La densidad de activos ponderados por riesgo mide la relación entre el requerimiento de capital regulatorio exigido y la exposición al riesgo asumido. Por tanto, evalúa la eficiencia de la inversión desde el punto de vista del consumo de capital. Se calcula como el cociente de los activos ponderados por riesgo y la exposición de la operación: `Densidad APRs = ([Exposición - Provisiones - Garantías financieras]*Ponderación por riesgo (%)*Factor PYME)/(Exposicion)`, siendo `Exposición = Dispuesto + CCF*Fuera de balance`. El Credit Conversion Factor (CCF) es un parámetro normativo que depende del producto y refleja la probabilidad de que la línea no comprometida (confirming, financiación, import/export, etc.), que representa una exposición fuera de balance, sea dispuesta. 

#### 2.2.2 El rol de las garantías en el consumo de capital <a name="garantias_APRs"></a>
Desde el punto de vista del consumo de capital, existen tres tipos de garantías: 
- **Garantías financieras o avales institucionales (CESCE, ISBA, FEI, BEI…)**. Mitigan la exposición directamente. La parte cubierta por estas garantías no consume capital por riesgo de crédito. 
- **Garantías inmobiliarias**. A nivel regulatorio no mitigan directamente la exposición crediticia en términos de su importe principal, pero sí reducen el peso de riesgo asignado a dicha exposición, reduciendo el capital requerido. 
- **Garantías personales**. Se asigna la ponderación en función de las características de la contraparte (calidad crediticia, PYME/No PYME…) 


## 3. Contexto de negocio e interpretación del resultado

### 3.1 Tipos de RAROC <a name="tipos"></a>
- **RAROC histórico 12 meses**: indicador de rendimiento, que permite observar la rentabilidad ajustada al riesgo obtenida en el periodo medido (12 meses). 
- **RAROC proyectado 12 meses**: valor de rentabilidad ajustada al riesgo que se espera en los siguientes 12 meses de un cliente, unidad de gestión, etc.
- **RAROC simulado**: estimación de la rentabilidad ajustada al riesgo de una nueva operación (comparándola con un RAROC objetivo fijado). Se lleva a cabo mediante la estimación de flujos futuros. 

### 3.2 Niveles de rentabilidad <a name="niveles"></a>
La creación de valor es obtenida gracias a un nivel objetivo definido que se pone Banca March, establecido en el Presupuesto Anual de Negocio y en el Marco de Apetito al Riesgo, y que se traslada a distintas áreas de negocio (`RAROC Objetivo`).  

- Si un **RAROC es negativo** significa que no cubrimos los costes, y, según la Normativa de Banco de España, debemos provisionar la diferencia porque la entidad está vendiendo por debajo de su coste, con el consecuente perjuicio directo en la cuenta de resultados. 
- Si un **RAROC está entre el 0% y el 10%**, cubrimos los costes normativos, pero no el coste de capital. El coste de capital es la rentabilidad mínima que exigen los accionistas. Suele venir expresado en un porcentaje medido sobre los recursos propios; actualmente en BM se aplica un coste de capital del 10%.
- Si un **RAROC supera el RAROC objetivo**, generamos valor al accionista en los niveles requeridos para ese cliente o Grupo. 


### 3.3 Factores que influyen en el RAROC <a name="factores"></a>
El marginal aplicado a una operación depende de diferentes factores que se tienen en cuenta en el RAROC: 
- El *importe de la operación*.
- El *tamaño de la compañía* y *segmento del cliente*. 
- La *exposición al banco* o su *cifra de negocio*. 
- A igualdad de precio, una operación con *garantía real* o *dineraria* tendrá un RAROC mayor que una con garantía personal. 
- Si *no se alcanza* el nivel objetivo con garantía personal será necesario *incrementar el precio*. 

Un precio puede no ser óptimo de forma aislada, pero ser aceptable con una visión global si es acompañado de otros negocios que generan rentabilidad y no consumen capital (AuMs, seguros, etc.)

**¿Cómo impacta el rating en el RAROC?** A los clientes calificados con *peor rating* interno o *sin rating* asignado se les penaliza exigiendo una mayor rentabilidad, asignándoles un RAROC objetivo mayor. Desde el punto de vista de los requerimientos de capital regulatorio, solo mitigan capital aquellas contrapartidas con un rating Investment Grade asignado por una de las tres agencias de referencia: Moody's, Fitch o S&P.   

## 4. Guía de uso de la herramienta de cálculo 

El objetivo de la transacción es obtener la visión más ajustada posible a la realidad de la rentabilidad que se espera de un cliente o grupo en los próximos 12 meses. 
### 4.1 Acceso a la herramienta <a name="acceso"></a>
A través de la transacción 1693 del Terminal Financiero se accede a la herramienta de RAROC. En el menú de acceso aparecerán dos opciones: 
- **Opción 1: Simular operaciones para nuevo cliente o búsqueda de simulaciones ya creadas**. Se debe acceder por esta opción para simular operaciones para clientes que no tienen SIP en el banco, o para recuperar simulaciones ya creadas. Si un cliente ya tiene posiciones en Banca March, al realizar una nueva simulación hay que entrar siempre por la opción 2. 
- **Opción 2: Acceso a datos históricos de clientes con opción de realizar la proyección**. En la primera ventana saldrá la información relativa al RAROC histórico y para crear una nueva proyección habrá que pulsar en `RAROC Proyectado`. 
Al realizar una nueva simulación, el número de proyección es lo que permitirá recuperarla en el futuro. 

### 4.2 Descripción de pantallas <a name="pantallas"></a>

#### 4.2.1 RAROC histórico 12 meses <a name="pantalla_hist"></a>

En esta pantalla puedes observar el detalle relativo al comportamiento del cliente en los últimos 12 meses desde el punto de vista de la rentabilidad ajustada al riesgo.
- **Cabecera del grupo o cliente:** en la parte superior de la pantalla se muestra el SIP del grupo o cliente, el nombre, la fecha del cálculo y el área de negocio al que pertenece.
- **RAROC calculado:** es el RAROC generado por el grupo o cliente en los últimos 12 meses.
- **Densidad de APRs:** se calcula como el ratio entre los activos ponderados por riesgo y la exposición. Es decir, evalúa la ponderación que se aplica sobre la exposición en el cálculo de los requerimientos de capital. Valores altos de este ratio significan un mayor consumo por lo que, cuanto menor sea el ratio, más eficiente será la operativa desde el punto de vista del consumo de capital. 
- **Rentabilidad ajustada al riesgo:** en este cuadro se muestran las diferentes partidas relativas a la rentabilidad de cada miembro del grupo de riesgo. Estas partidas se obtienen de los informes interanuales de control de gestión. A estos datos, se añade la cifra de provisiones (en el campo `Importe total cobertura`) para obtener los `Resultados ajustados al riesgo` que supone el numerador del RAROC.
- **Consumo de capital:** Los bancos debemos mantener un porcentaje de capital en relación con la calidad de los activos. Este porcentaje se visualizará en la pantalla del aplicativo a la derecha de la cabecera. En el cuadro se muestra la el requerimiento de capital medio de los últimos 12 meses; así como la exposición y los APRs de cada miembro del grupo en la actualidad. No todos los riesgos tienen la misma calidad, y por tanto, no se computan igual a efectos de consumo de capital de acuerdo con la regulación del Banco de España. Por ejemplo, una primera Hipoteca Residencial con bajo `Loan to Value` es considerada más segura que un préstamo personal, por tanto es necesario aplicar coeficientes correctores sobre la exposición. Otro componente de la carga de capital que han de cubrir los bancos responde al riesgo operacional que se calcula de manera estándar según la fórmula descrita en la sección [Denominador del RAROC](#22-denominador-del-raroc-consumo-de-capital).
- **Generar Excel:** permite extraer la cuenta de resultados del cliente o grupo con la rentabilidad ajustada al riesgo del cliente o grupo los últimos 12 meses.
- **RAROC proyectado:** este botón permite acceder a la pantalla con las proyecciones a 12 meses del grupo o cliente; así como realizar diferentes simulaciones.


#### 4.2.2 RAROC proyectado 12 meses <a name="pantalla_proy"></a>

En esta pantalla se puede ver la proyección 12 meses de los contratos del grupo o cliente que actualmente están vivos. En ella aparece la proyección de la operativa actual del cliente. Además permite simular diferentes operativas de activo y pasivo con el objetivo de evaluar la rentabilidad de nuevas operaciones. La pantalla ofrece dos pestañas: `Proyectadas` y `Simuladas`. 

- **Cabecera del grupo o cliente:** en la parte superior de la pantalla se muestra el SIP del grupo o cliente, el nombre, oficina, gestor, rating externo (si lo hay) e interno, datos de balance y área de negocio al que pertenece. Cabe destacar dos campos:
  - **Número de la Proyección:** identificador de la proyección en la que estamos trabajando. 
  - **Estado de la proyección:** una vez se termine de incluir los detalles de la simulación habrá que avanzar la propuesta al estado `Propuesta`; en caso contrario, la simulación realizada no se recogerá en el *informe mecanizado* del cliente en **Puzzle**. Si en el futuro se desean modificar las condiciones, desde Puzzle, en el menú `RAROC` del cliente, se pueden devolver las proyecciones a `Borrador` para poder modificarlas en el terminal financiero. 


- **Resumen RAROC y densidad de APRs:** en esta parte se muestran todos los datos relevantes de la proyección:
  -	**RAROC objetivo:** este porcentaje establece el mínimo RAROC requerido para el grupo o cliente. Es decir, el RAROC del grupo o cliente debe ser superior a esta referencia.
  - **RAROC histórico 12 meses:** es el RAROC generado por el grupo o cliente en los últimos 12 meses.
  -	**RAROC proyectado 12 meses:** es el RAROC que se espera de la operativa actual del grupo o cliente en los próximos 12 meses.
  -	**RAROC proyectado 12 meses + RAROC simulado:** es el RAROC que se espera de la operativa actual del grupo o cliente en los próximos 12 meses, más el efecto de la operativa simulada.
  -	**Densidad de APRs actual:** se calcula como el ratio entre los activos ponderados por riesgo y la exposición. Establece el nivel de eficiencia del capital invertido desde el punto de vista de los requerimientos normativos.
  -	**Densidad de APRs proyectada 12 meses:** es la densidad de APRs que se espera de la operativa actual del grupo o cliente en los próximos 12 meses.
  -	**Densidad de APRs proyectado 12 meses + simulada:** es la densidad de APRs que se espera de la operativa actual del grupo o cliente en los próximos 12 meses, más el efecto de la operativa simulada.


- **Operaciones proyectadas:** en este cuadro se muestra el desglose de contratos vivos en la actualidad para cada miembro del grupo. Para cada contrato, se muestra la proyección del mismo con base en las amortizaciones planificadas, vencimientos, etc. Como puede observarse, los diferentes contratos llevan asociado un tick a su izquierda. En caso de que vayamos a renovar la operación, o de que consideremos que incluir la proyección de ese contrato no tiene sentido, deseleccionaremos el click y le daremos al botón `Actualizar datos`.

-	**Botones de apoyo:** estos botones se incluyen para complementar las funcionalidades de la herramienta:
    - **Generar PDF:** 	extrae el PDF con el resumen de la proyección y operativa simulada.
    - **Añadir comentarios:** permite añadir los comentarios que complementan la propuesta.
    -	**Detalle proyección (Excel):** 	extrae el Excel con el resumen de la proyección y operativa simulada.


- **Operaciones simuladas:** en este cuadro se muestra el desglose de las simulaciones realizadas para la proyección que tenemos abierta. También se incluye un tick que nos permite seleccionar únicamente las simulaciones que queremos incluir en la proyección. 

-	**Copiar simulación:** permite replicar una simulación ya creada con cualquiera de los miembros del grupo. Para ello, hay que seleccionar con el ratón la operación que se desea copiar y pulsar el botón. A continuación, la transacción solicita el miembro del grupo al que se quiere asignar la simulación replicada. Finalmente, se repasan las diferentes pantallas de la transacción por si se quiere introducir alguna modificación respecto a la original.
-	**Botones de simulación:** se incluyen una serie de botones que nos permiten realizar y gestionar las diferentes simulaciones: 
    -	**`Simular operación de activo`:** este botón nos lleva al simulador de operaciones de activo (préstamos, créditos, avales, circulante, etc.). En primer lugar, hay que seleccionar el miembro del grupo con el que se quiere realizar la simulación:
         - *INCLUSIÓN DE CONDICIONES ECONÓMICAS*. En primer lugar informamos la `Exposición final asumida con el grupo o cliente`. Esta cifra supone el importe dispuesto por el cliente en la actualidad, más el saldo relativo a la nueva operativa. En este cálculo no se incluirán saldos relativos a hipotecas. Una vez informado, elegimos el producto y pulsamos el tick de la esquina superior derecha. En caso de que falte algún campo, la transacción lo avisará resaltando el campo que falta. La sección de información relativa al convenio sirve para incluir los precios asociados a los diferentes convenios que proporcionen avales (convenios sin fondeo como el FEI) o financiación (convenios con fondeo).
         - *INCLUSIÓN DE GARANTÍAS*. Se incluye un apartado de garantías personales para incluir avales de EEFF, Aseguradoras o Instituciones (ICO, BEI, FEI). No se deben incluir avales de personas físicas o sociedades.
         - *CUADRO DE AMORTIZACIONES Y CÁLCULO DE RAROC*. Pulsando el botón `Calcular RAROC operación` se carga el cuadro de amortización y se obtiene el RAROC a 12 meses y a toda la vida de la operación simulada.En caso de querer modificar algún dato, bastará con pulsar en `Modificar amortizaciones` y `Modificar condiciones`. Una vez modificados volveremos a calcular el RAROC para las nuevas condiciones y lo guardaremos.
    -	**`Simular recursos, servicios o ajustes`:** este botón nos lleva al simulador de operaciones de pasivo (ORCs, Valores, comisiones de tesorería, TPVs, domiciliaciones, saldos vista, etc.). La sección de ajustes en este caso solo se utilizará para corregir ciertos errores de dato que deberán justificarse en el apartado de comentarios.
  	- **`Eliminar simulación`:** este botón nos permite eliminar simulaciones ya realizadas. Para ello, se seleccionará con el cursor la simulación en cuestión y se pulsará el botón.


### 4.3 Recuperar proyección <a name="recuperar_proy"></a>

Para recuperar una proyección en la que se ha estado trabajando hay que seleccionar la primera opción que se muestra en la pantalla inicial. Una vez seleccionada, hay que pulsar el tick de la esquina superior derecha de la pantalla. En la siguiente pantalla, hay que pulsar el botón `Buscar proyección`. La transacción nos lleva a un menú donde podremos identificar la proyección en la que estábamos trabajando vía número de proyección; o a través de la fecha en la creamos la proyección, el grupo asociado o el gestor. Tras haber rellenado la parte seleccionada, hay que pulsar el botón `Obtener proyección`. De esta forma, se mostrarán todas las opciones que encajen en el filtro descrito. Seleccionando con el cursor la proyección deseada y pulsando `Obtener cabecera`, la proyección nos llevará a la proyección seleccionada.


## 5. Protocolo de escalado y puntos de contacto <a name="contactos"></a>

Para cualquier duda o problema que surja, el punto de contacto unificado es el equipo de soporte de la herramienta.

- **Unidad Responsable:** Unidad de Control Global de Riesgos
- **Contactos:** Rafa Barba (rbarba@bancamarch.es) o Nuria Pedregal (npedregal@bancamarch.es)
- **No dudes en contactar directamente con nosotros siempre que:**
    - Tengas una duda compleja sobre la metodología que no quede 100% clara.
    - Quieras una segunda opinión o una revisión humana de un caso importante.
    - Te encuentres ante un escenario de negocio que no esté cubierto en los ejemplos.
    - Sospeches de un error técnico o un comportamiento inesperado en la herramienta.
    - Simplemente, no te sientas completamente seguro con la respuesta del asistente y prefieras confirmarlo con una persona.

---

## 6. Tablas de parámetros cuantitativos <a name="tablas"></a>


### 6.1 Haircuts de garantías <a name="garantias"></a>

En la siguiente tabla se detallan los **haircuts aplicables a las garantías tanto para el cálculo de provisiones como para el cálculo de capital**, según las características de las mismas. 

| Garantías                                                        | Grupo producto   |  Agrupacion Rating  | Plazo Garantia     |  Haircut Provisiones  |  Haircut Capital  |
|:-----------------------------------------------------------------|:-----------------|:-------------------:|:-------------------|:---------------------:|:-----------------:|
| GARANTIA SOBERANA (CESCE, ETC.)                                  |                  |          0          |                    |         0.00%         |       0.00%       |
| OTRAS GARANTIAS PERSONALES                                       |                  |          0          |                    |         0.00%         |      100.00%      |
| Viviendas                                                        |                  |          0          |                    |        30.00%         |       0.00%       |
| Oficinas, hoteles, locales comerciales y naves polivalentes      |                  |          0          |                    |        40.00%         |       0.00%       |
| Suelo urbano y urbanizable ordenado                              |                  |          0          |                    |        40.00%         |       0.00%       |
| Resto de bienes inmuebles                                        |                  |          0          |                    |        50.00%         |       0.00%       |
| Depósitos dinerarios                                             |                  |          0          |                    |         0.00%         |       0.00%       |
| Oro                                                              |                  |          0          |                    |        10.60%         |       0.00%       |
| Bonos emitidos por Administraciones Centrales o similar          |                  |          0          |                    |        10.00%         |       0.00%       |
| Bonos emitidos por Corporates/Bancos                             |                  |          0          |                    |        10.00%         |       0.00%       |
| Posiciones de titulización                                       |                  |          0          |                    |        10.00%         |       0.00%       |
| Acciones cotizadas en índices bursátiles principales             |                  |          0          |                    |        10.00%         |      42.43%       |
| Bonos convertibles en acciones en índices bursátiles principales |                  |          0          |                    |        10.00%         |      42.43%       |
| Fondos                                                           |                  |          0          |                    |        20.00%         |      30.00%       |
| SICAVs                                                           |                  |          0          |                    |        20.00%         |      42.43%       |
| Otros activos financieros sin mercado activo                     |                  |          0          |                    |        50.00%         |      100.00%      |
| Otras garantías reales                                           |                  |          0          |                    |        50.00%         |      100.00%      |
| Fondos de coinversión declarados eficaces por admisión           |                  |          0          |                    |        20.00%         |      42.43%       |
| Acciones cotizadas en mercados organizados o SMN                 |                  |          0          |                    |        10.00%         |      42.43%       |
| Fondos de coinversión declarados no eficaces por admisión        |                  |          0          |                    |        100.00%        |      100.00%      |
| Depósitos dinerarios                                             | 5 días           |          0          |                    |         0.00%         |       0.00%       |
| Depósitos dinerarios                                             | 10 días          |          0          |                    |         0.00%         |       0.00%       |
| Depósitos dinerarios                                             | 20 días          |          0          |                    |         0.00%         |       0.00%       |
| Oro                                                              | 5 días           |          0          |                    |        10.00%         |      14.14%       |
| Oro                                                              | 10 días          |          0          |                    |        10.00%         |      20.00%       |
| Oro                                                              | 20 días          |          0          |                    |        10.00%         |      28.28%       |
| Acciones cotizadas en índices bursátiles principales             | 5 días           |          0          |                    |        10.00%         |      14.14%       |
| Bonos convertibles en acciones en índices bursátiles principales | 5 días           |          0          |                    |        10.00%         |      14.14%       |
| Acciones cotizadas en índices bursátiles principales             | 10 días          |          0          |                    |        10.00%         |      20.00%       |
| Bonos convertibles en acciones en índices bursátiles principales | 10 días          |          0          |                    |        10.00%         |      20.00%       |
| Acciones cotizadas en índices bursátiles principales             | 20 días          |          0          |                    |        10.00%         |      28.28%       |
| Bonos convertibles en acciones en índices bursátiles principales | 20 días          |          0          |                    |        10.00%         |      28.28%       |
| Acciones cotizadas en mercados organizados o SMN                 | 5 días           |          0          |                    |        10.00%         |      21.21%       |
| Acciones cotizadas en mercados organizados o SMN                 | 10 días          |          0          |                    |        10.00%         |      30.00%       |
| Acciones cotizadas en mercados organizados o SMN                 | 20 días          |          0          |                    |        10.00%         |      42.43%       |
| Fondos                                                           | 5 días           |          0          |                    |        20.00%         |      30.00%       |
| Fondos                                                           | 10 días          |          0          |                    |        20.00%         |      30.00%       |
| Fondos                                                           | 20 días          |          0          |                    |        20.00%         |      30.00%       |
| Fondos de coinversión declarados eficaces por admisión           | 5 días           |          0          |                    |        20.00%         |      42.43%       |
| Fondos de coinversión declarados eficaces por admisión           | 10 días          |          0          |                    |        20.00%         |      42.43%       |
| Fondos de coinversión declarados eficaces por admisión           | 20 días          |          0          |                    |        20.00%         |      42.43%       |
| SICAVs                                                           | 5 días           |          0          |                    |        20.00%         |      42.43%       |
| SICAVs                                                           | 10 días          |          0          |                    |        20.00%         |      42.43%       |
| SICAVs                                                           | 20 días          |          0          |                    |        20.00%         |      42.43%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          1          | <= 1 año           |        10.00%         |       0.35%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          1          | >1 año y <= 5 años |        10.00%         |       1.41%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          1          | > 5 años           |        10.00%         |       2.83%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          2          | <= 1 año           |        10.00%         |       0.71%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          2          | >1 año y <= 5 años |        10.00%         |       2.12%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          2          | > 5 años           |        10.00%         |       4.24%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          3          | <= 1 año           |        10.00%         |       0.71%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          3          | >1 año y <= 5 años |        10.00%         |       2.12%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          3          | > 5 años           |        10.00%         |       4.24%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          4          | <= 1 año           |        10.00%         |      10.61%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          4          | >1 año y <= 5 años |        10.00%         |      10.61%       |
| Bonos emitidos por Administraciones Centrales o similar          | 5 días           |          4          | > 5 años           |        10.00%         |      10.61%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          1          | <= 1 año           |        10.00%         |       0.50%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          1          | >1 año y <= 5 años |        10.00%         |       2.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          1          | > 5 años           |        10.00%         |       4.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          2          | <= 1 año           |        10.00%         |       1.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          2          | >1 año y <= 5 años |        10.00%         |       3.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          2          | > 5 años           |        10.00%         |       6.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          3          | <= 1 año           |        10.00%         |       1.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          3          | >1 año y <= 5 años |        10.00%         |       3.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          3          | > 5 años           |        10.00%         |       6.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          4          | <= 1 año           |        10.00%         |      15.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          4          | >1 año y <= 5 años |        10.00%         |      15.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 10 días          |          4          | > 5 años           |        10.00%         |      15.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          1          | <= 1 año           |        10.00%         |       0.71%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          1          | >1 año y <= 5 años |        10.00%         |       2.83%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          1          | > 5 años           |        10.00%         |       5.66%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          2          | <= 1 año           |        10.00%         |       1.41%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          2          | >1 año y <= 5 años |        10.00%         |       4.24%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          2          | > 5 años           |        10.00%         |       8.48%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          3          | <= 1 año           |        10.00%         |       1.41%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          3          | >1 año y <= 5 años |        10.00%         |       4.24%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          3          | > 5 años           |        10.00%         |       8.48%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          4          | <= 1 año           |        10.00%         |      21.21%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          4          | >1 año y <= 5 años |        10.00%         |      21.21%       |
| Bonos emitidos por Administraciones Centrales o similar          | 20 días          |          4          | > 5 años           |        10.00%         |      21.21%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          1          | <= 1 año           |        10.00%         |       0.71%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          1          | >1 año y <= 5 años |        10.00%         |       2.83%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          1          | > 5 años           |        10.00%         |       5.66%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          2          | <= 1 año           |        10.00%         |       1.41%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          2          | >1 año y <= 5 años |        10.00%         |       4.24%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          2          | > 5 años           |        10.00%         |       8.48%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          3          | <= 1 año           |        10.00%         |       1.41%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          3          | >1 año y <= 5 años |        10.00%         |       4.24%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          3          | > 5 años           |        10.00%         |       8.48%       |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          4          | <= 1 año           |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          4          | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 5 días           |          4          | > 5 años           |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          1          | <= 1 año           |        10.00%         |       1.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          1          | >1 año y <= 5 años |        10.00%         |       4.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          1          | > 5 años           |        10.00%         |       8.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          2          | <= 1 año           |        10.00%         |       2.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          2          | >1 año y <= 5 años |        10.00%         |       6.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          2          | > 5 años           |        10.00%         |      12.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          3          | <= 1 año           |        10.00%         |       2.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          3          | >1 año y <= 5 años |        10.00%         |       6.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          3          | > 5 años           |        10.00%         |      12.00%       |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          4          | <= 1 año           |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          4          | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 10 días          |          4          | > 5 años           |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          1          | <= 1 año           |        10.00%         |       1.41%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          1          | >1 año y <= 5 años |        10.00%         |       5.66%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          1          | > 5 años           |        10.00%         |      11.31%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          2          | <= 1 año           |        10.00%         |       2.83%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          2          | >1 año y <= 5 años |        10.00%         |       8.48%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          2          | > 5 años           |        10.00%         |      16.97%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          3          | <= 1 año           |        10.00%         |       2.83%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          3          | >1 año y <= 5 años |        10.00%         |       8.48%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          3          | > 5 años           |        10.00%         |      16.97%       |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          4          | <= 1 año           |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          4          | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | 20 días          |          4          | > 5 años           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 5 días           |          1          | <= 1 año           |        10.00%         |       1.42%       |
| Posiciones de titulización                                       | 5 días           |          1          | >1 año y <= 5 años |        10.00%         |       5.66%       |
| Posiciones de titulización                                       | 5 días           |          1          | > 5 años           |        10.00%         |      11.31%       |
| Posiciones de titulización                                       | 5 días           |          2          | <= 1 año           |        10.00%         |       2.83%       |
| Posiciones de titulización                                       | 5 días           |          2          | >1 año y <= 5 años |        10.00%         |       8.48%       |
| Posiciones de titulización                                       | 5 días           |          2          | > 5 años           |        10.00%         |      16.97%       |
| Posiciones de titulización                                       | 5 días           |          3          | <= 1 año           |        10.00%         |       2.83%       |
| Posiciones de titulización                                       | 5 días           |          3          | >1 año y <= 5 años |        10.00%         |       8.48%       |
| Posiciones de titulización                                       | 5 días           |          3          | > 5 años           |        10.00%         |      16.97%       |
| Posiciones de titulización                                       | 5 días           |          4          | <= 1 año           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 5 días           |          4          | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 5 días           |          4          | > 5 años           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 10 días          |          1          | <= 1 año           |        10.00%         |       2.00%       |
| Posiciones de titulización                                       | 10 días          |          1          | >1 año y <= 5 años |        10.00%         |       8.00%       |
| Posiciones de titulización                                       | 10 días          |          1          | > 5 años           |        10.00%         |      16.00%       |
| Posiciones de titulización                                       | 10 días          |          2          | <= 1 año           |        10.00%         |       4.00%       |
| Posiciones de titulización                                       | 10 días          |          2          | >1 año y <= 5 años |        10.00%         |      12.00%       |
| Posiciones de titulización                                       | 10 días          |          2          | > 5 años           |        10.00%         |      24.00%       |
| Posiciones de titulización                                       | 10 días          |          3          | <= 1 año           |        10.00%         |       4.00%       |
| Posiciones de titulización                                       | 10 días          |          3          | >1 año y <= 5 años |        10.00%         |      12.00%       |
| Posiciones de titulización                                       | 10 días          |          3          | > 5 años           |        10.00%         |      24.00%       |
| Posiciones de titulización                                       | 10 días          |          4          | <= 1 año           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 10 días          |          4          | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 10 días          |          4          | > 5 años           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 20 días          |          1          | <= 1 año           |        10.00%         |       2.83%       |
| Posiciones de titulización                                       | 20 días          |          1          | >1 año y <= 5 años |        10.00%         |      11.31%       |
| Posiciones de titulización                                       | 20 días          |          1          | > 5 años           |        10.00%         |      22.62%       |
| Posiciones de titulización                                       | 20 días          |          2          | <= 1 año           |        10.00%         |       5.66%       |
| Posiciones de titulización                                       | 20 días          |          2          | >1 año y <= 5 años |        10.00%         |      16.97%       |
| Posiciones de titulización                                       | 20 días          |          2          | > 5 años           |        10.00%         |      33.94%       |
| Posiciones de titulización                                       | 20 días          |          3          | <= 1 año           |        10.00%         |       5.66%       |
| Posiciones de titulización                                       | 20 días          |          3          | >1 año y <= 5 años |        10.00%         |      16.97%       |
| Posiciones de titulización                                       | 20 días          |          3          | > 5 años           |        10.00%         |      33.94%       |
| Posiciones de titulización                                       | 20 días          |          4          | <= 1 año           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 20 días          |          4          | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | 20 días          |          4          | > 5 años           |        10.00%         |      100.00%      |




### 6.2 Ponderaciones de capital (Risk weights) <a name="RW"></a>

La siguiente tabla detalla las **ponderaciones de riesgo normativas** (*Risk Weights*) según las características de la contraparte y de la operación. 

| Segmento                                         | Rating         |  Plazo  |  LTV   |   RWA   |
|:-------------------------------------------------|:---------------|:-------:|:------:|:-------:|
| Aseguradora                                      | AAA            |    0    |   0    | 20.00%  |
| Aseguradora                                      | AA+            |    0    |   0    | 20.00%  |
| Aseguradora                                      | AA             |    0    |   0    | 20.00%  |
| Aseguradora                                      | AA-            |    0    |   0    | 20.00%  |
| Aseguradora                                      | A+             |    0    |   0    | 50.00%  |
| Aseguradora                                      | A              |    0    |   0    | 50.00%  |
| Aseguradora                                      | A-             |    0    |   0    | 50.00%  |
| Aseguradora                                      | BBB+           |    0    |   0    | 75.00%  |
| Aseguradora                                      | BBB            |    0    |   0    | 75.00%  |
| Aseguradora                                      | BBB-           |    0    |   0    | 75.00%  |
| Aseguradora                                      | BB+            |    0    |   0    | 100.00% |
| Aseguradora                                      | BB             |    0    |   0    | 100.00% |
| Aseguradora                                      | BB-            |    0    |   0    | 100.00% |
| Aseguradora                                      | B+             |    0    |   0    | 150.00% |
| Aseguradora                                      | B              |    0    |   0    | 150.00% |
| Aseguradora                                      | B-             |    0    |   0    | 150.00% |
| Aseguradora                                      | CCC O INFERIOR |    0    |   0    | 150.00% |
| Aseguradora                                      | Sin rating     |    0    |   0    | 100.00% |
| Corporate                                        | AAA            |    0    |   0    | 20.00%  |
| Corporate                                        | AA+            |    0    |   0    | 20.00%  |
| Corporate                                        | AA             |    0    |   0    | 20.00%  |
| Corporate                                        | AA-            |    0    |   0    | 20.00%  |
| Corporate                                        | A+             |    0    |   0    | 50.00%  |
| Corporate                                        | A              |    0    |   0    | 50.00%  |
| Corporate                                        | A-             |    0    |   0    | 50.00%  |
| Corporate                                        | BBB+           |    0    |   0    | 75.00%  |
| Corporate                                        | BBB            |    0    |   0    | 75.00%  |
| Corporate                                        | BBB-           |    0    |   0    | 75.00%  |
| Corporate                                        | BB+            |    0    |   0    | 100.00% |
| Corporate                                        | BB             |    0    |   0    | 100.00% |
| Corporate                                        | BB-            |    0    |   0    | 100.00% |
| Corporate                                        | B+             |    0    |   0    | 150.00% |
| Corporate                                        | B              |    0    |   0    | 150.00% |
| Corporate                                        | B-             |    0    |   0    | 150.00% |
| Corporate                                        | CCC O INFERIOR |    0    |   0    | 150.00% |
| Corporate                                        | Sin rating     |    0    |   0    | 100.00% |
| Empresa de Capital Riesgo                        |                |    0    |   0    | 150.00% |
| Pyme con factor                                  |                |    0    |   0    | 100.00% |
| Pyme                                             |                |    0    |   0    | 75.00%  |
| Particular/minorista                             |                |    0    |   0    | 75.00%  |
| Fondos de inversion apalancados                  |                |    0    |   0    | 150.00% |
| Administracion Central/CCAA                      | 1              |    0    |   0    |  0.00%  |
| Administracion Central/CCAA                      | 2              |    0    |   0    | 20.00%  |
| Administracion Central/CCAA                      | 3              |    0    |   0    | 50.00%  |
| Administracion Central/CCAA                      | 4              |    0    |   0    | 100.00% |
| Administracion Central/CCAA                      | 5              |    0    |   0    | 100.00% |
| Administracion Central/CCAA                      | 6              |    0    |   0    | 150.00% |
| Administracion Central/CCAA                      | sin rating     |    0    |   0    | 100.00% |
| Empresa Sector Publico                           | 1              |    0    |   0    | 20.00%  |
| Empresa Sector Publico                           | 2              |    0    |   0    | 50.00%  |
| Empresa Sector Publico                           | 3              |    0    |   0    | 100.00% |
| Empresa Sector Publico                           | 4              |    0    |   0    | 100.00% |
| Empresa Sector Publico                           | 5              |    0    |   0    | 100.00% |
| Empresa Sector Publico                           | 6              |    0    |   0    | 150.00% |
| Empresa Sector Publico                           | sin rating     |    0    |   0    | 100.00% |
| Entidad Financiera                               | AAA            |    0    |   0    | 20.00%  |
| Entidad Financiera                               | AA+            |    0    |   0    | 20.00%  |
| Entidad Financiera                               | AA             |    0    |   0    | 20.00%  |
| Entidad Financiera                               | AA-            |    0    |   0    | 20.00%  |
| Entidad Financiera                               | A+             |    0    |   0    | 20.00%  |
| Entidad Financiera                               | A              |    0    |   0    | 20.00%  |
| Entidad Financiera                               | A-             |    0    |   0    | 20.00%  |
| Entidad Financiera                               | BBB+           |    0    |   0    | 20.00%  |
| Entidad Financiera                               | BBB            |    0    |   0    | 20.00%  |
| Entidad Financiera                               | BBB-           |    0    |   0    | 20.00%  |
| Entidad Financiera                               | BB+            |    0    |   0    | 50.00%  |
| Entidad Financiera                               | BB             |    0    |   0    | 50.00%  |
| Entidad Financiera                               | BB-            |    0    |   0    | 50.00%  |
| Entidad Financiera                               | B+             |    0    |   0    | 50.00%  |
| Entidad Financiera                               | B              |    0    |   0    | 50.00%  |
| Entidad Financiera                               | B-             |    0    |   0    | 50.00%  |
| Entidad Financiera                               | CCC O INFERIOR |    0    |   0    | 150.00% |
| Entidad Financiera                               | sin rating     |    0    |   0    | 40.00%  |
| Bonos asegurados                                 | AAA            |    0    |   0    | 10.00%  |
| Bonos asegurados                                 | AA+            |    0    |   0    | 10.00%  |
| Bonos asegurados                                 | AA             |    0    |   0    | 10.00%  |
| Bonos asegurados                                 | AA-            |    0    |   0    | 10.00%  |
| Bonos asegurados                                 | A+             |    0    |   0    | 20.00%  |
| Bonos asegurados                                 | A              |    0    |   0    | 20.00%  |
| Bonos asegurados                                 | A-             |    0    |   0    | 20.00%  |
| Bonos asegurados                                 | BBB+           |    0    |   0    | 20.00%  |
| Bonos asegurados                                 | BBB            |    0    |   0    | 20.00%  |
| Bonos asegurados                                 | BBB-           |    0    |   0    | 20.00%  |
| Bonos asegurados                                 | BB+            |    0    |   0    | 50.00%  |
| Bonos asegurados                                 | BB             |    0    |   0    | 50.00%  |
| Bonos asegurados                                 | BB-            |    0    |   0    | 50.00%  |
| Bonos asegurados                                 | B+             |    0    |   0    | 50.00%  |
| Bonos asegurados                                 | B              |    0    |   0    | 50.00%  |
| Bonos asegurados                                 | B-             |    0    |   0    | 50.00%  |
| Bonos asegurados                                 | CCC O INFERIOR |    0    |   0    | 100.00% |
| Bonos asegurados                                 | sin rating     |    0    |   0    | 20.00%  |
| Hogares. Adquisicion de primera vivienda         |                |    0    |   0    | 35.00%  |
| Hogares. Adquisicion de primera vivienda         |                |    0    | 0.8001 | 60.00%  |
| Hogares. Adquisicion de vivienda (no habitual)   |                |    0    |   0    | 60.00%  |
| Hogares. Credito al consumo                      |                |    0    |   0    | 75.00%  |
| Hogares. Credito al consumo: Tarjetas de credito |                |    0    |   0    | 75.00%  |
| Renta Variable                                   |                |    0    |   0    | 100.00% |
| Comercial                                        |                |    0    |   0    | 60.00%  |
| Comercial                                        |                |    0    | 0.6001 | 60.00%  |
| Residencial                                      |                |    0    |   0    | 35.00%  |
| Residencial                                      |                |    0    | 0.8001 | 60.00%  |
| Comercial_IPRE                                   |                |    0    |   0    | 70.00%  |
| Comercial_IPRE                                   |                |    0    | 0.6001 | 90.00%  |
| Comercial_IPRE                                   |                |    0    | 0.8001 | 110.00% |
| Comercial_no_IPRE                                |                |    0    |   0    | 60.00%  |
| Residencial_IPRE                                 |                |    0    |   0    | 30.00%  |
| Residencial_IPRE                                 |                |    0    | 0.5001 | 35.00%  |
| Residencial_IPRE                                 |                |    0    | 0.6001 | 45.00%  |
| Residencial_IPRE                                 |                |    0    | 0.7001 | 45.00%  |
| Residencial_IPRE                                 |                |    0    | 0.8001 | 60.00%  |
| Residencial_IPRE                                 |                |    0    | 0.9001 | 75.00%  |
| Residencial_IPRE                                 |                |    0    | 1.001  | 105.00% |
| Residencial_no_IPRE                              |                |    0    |   0    | 20.00%  |
| Entidad Financiera                               | AAA            |  0.26   |   0    | 20.00%  |
| Entidad Financiera                               | AA+            |  0.26   |   0    | 20.00%  |
| Entidad Financiera                               | AA             |  0.26   |   0    | 20.00%  |
| Entidad Financiera                               | AA-            |  0.26   |   0    | 20.00%  |
| Entidad Financiera                               | A+             |  0.26   |   0    | 30.00%  |
| Entidad Financiera                               | A              |  0.26   |   0    | 30.00%  |
| Entidad Financiera                               | A-             |  0.26   |   0    | 30.00%  |
| Entidad Financiera                               | BBB+           |  0.26   |   0    | 50.00%  |
| Entidad Financiera                               | BBB            |  0.26   |   0    | 50.00%  |
| Entidad Financiera                               | BBB-           |  0.26   |   0    | 50.00%  |
| Entidad Financiera                               | BB+            |  0.26   |   0    | 100.00% |
| Entidad Financiera                               | BB             |  0.26   |   0    | 100.00% |
| Entidad Financiera                               | BB-            |  0.26   |   0    | 100.00% |
| Entidad Financiera                               | B+             |  0.26   |   0    | 100.00% |
| Entidad Financiera                               | B              |  0.26   |   0    | 100.00% |
| Entidad Financiera                               | B-             |  0.26   |   0    | 100.00% |
| Entidad Financiera                               | CCC O INFERIOR |  0.26   |   0    | 150.00% |
| Entidad Financiera                               | sin rating     |  0.26   |   0    | 40.00%  |
| EMPRESARIOS INDIVIDUALES                         | AAA            |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | AA+            |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | AA             |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | AA-            |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | A+             |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | A              |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | A-             |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | BBB+           |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | BBB            |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | BBB-           |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | BB+            |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | BB             |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | BB-            |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | B+             |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | B              |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | B-             |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | CCC O INFERIOR |    0    |   0    | 75.00%  |
| EMPRESARIOS INDIVIDUALES                         | sin rating     |    0    |   0    | 75.00%  |



### 6.3 Porcentajes normativos de Provisiones <a name="provisiones"></a>

La siguiente tabla detalla los **porcentajes normativos de provisiones** (en situación Normal y en situación Vigilancia Especial o VE) que se aplican en función del **segmento de la contraparte** y la **finalidad** específica de la operación.


| Segmento Contraparte/Emisor:      | Finalidad                                              |  COBERTURA (PROVISIÓN). RIESGO NORMAL  |  COBERTURA (PROVISIÓN). RIESGO VIGILANCIA ESPECIAL  |
|:----------------------------------|:-------------------------------------------------------|:--------------------------------------:|:----------------------------------:|
| Corporate                         | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |
| Aseguradora                       | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |
| Empresa de Capital Riesgo         | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |
| Organismos de Inversion Colectiva | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |
| Fondos de Inversion Apalancados   | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |
| Pyme                              | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |
| Empresarios individuales          | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |
| Administracion Central/CCAA       | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |
| Empresa Sector Publico            | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |
| Entidad Financiera                | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |
| Corporate                         | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |
| Aseguradora                       | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |
| Empresa de Capital Riesgo         | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |
| Organismos de Inversion Colectiva | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |
| Fondos de Inversion Apalancados   | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |
| Pyme                              | Financ. especializada. Const. obra civil               |                 0.00%                  |               18.80%               |
| Empresarios individuales          | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |
| Administracion Central/CCAA       | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |
| Empresa Sector Publico            | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |
| Entidad Financiera                | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |
| Corporate                         | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |
| Aseguradora                       | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |
| Empresa de Capital Riesgo         | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |
| Organismos de Inversion Colectiva | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |
| Fondos de Inversion Apalancados   | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |
| Pyme                              | Financ. especializada. Resto                           |                 1.10%                  |               17.80%               |
| Empresarios individuales          | Financ. especializada. Resto                           |                 1.40%                  |               13.90%               |
| Administracion Central/CCAA       | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |
| Empresa Sector Publico            | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |
| Entidad Financiera                | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |
| Corporate                         | Resto finalidades                                      |                 0.60%                  |               9.60%                |
| Aseguradora                       | Resto finalidades                                      |                 0.00%                  |               0.00%                |
| Empresa de Capital Riesgo         | Resto finalidades                                      |                 0.60%                  |               9.60%                |
| Organismos de Inversion Colectiva | Resto finalidades                                      |                 0.60%                  |               9.60%                |
| Fondos de Inversion Apalancados   | Resto finalidades                                      |                 0.60%                  |               9.60%                |
| Pyme                              | Resto finalidades                                      |                 1.10%                  |               17.80%               |
| Empresarios individuales          | Resto finalidades                                      |                 1.40%                  |               13.90%               |
| Administracion Central/CCAA       | Resto finalidades                                      |                 0.00%                  |               0.00%                |
| Empresa Sector Publico            | Resto finalidades                                      |                 0.00%                  |               0.00%                |
| Entidad Financiera                | Resto finalidades                                      |                 0.00%                  |               0.00%                |
| Particular/minorista              | Hogares. Adquisicion de primera vivienda               |                 0.70%                  |               18.00%               |
| Particular/minorista              | Hogares. Adquisicion de vivienda (no habitual)         |                 0.70%                  |               18.00%               |
| Particular/minorista              | Hogares. Credito al consumo                            |                 1.80%                  |               20.20%               |
| Particular/minorista              | Hogares. Credito al consumo: Tarjetas de credito       |                 1.00%                  |               11.60%               |
| Particular/minorista              | Hogares. Otros fines                                   |                 1.80%                  |               20.20%               |

#### 6.3.1 Porcentajes de Provisiones por riesgo país <a name="riesgo-pais"></a>

La siguiente tabla detalla los **porcentajes adicionales de cobertura de provisiones** aplicables por el **riesgo-país**. Se entiende por riesgo-país aquel riesgo de impago que concurre en los clientes residentes en un determinado país por circunstancias distintas del riesgo comercial habitual. 

| NOMBRE                    |  COBERTURA PROVISIONES RIESGO NORMAL  |
|:--------------------------|:-------------------------------------:|
| ALBANIA                   |                 6.00%                 |
| ALEMANIA                  |                 0.00%                 |
| ANDORRA                   |                 0.00%                 |
| ARCHIPIELAGO SVALBARD     |                 0.00%                 |
| AUSTRIA                   |                 0.00%                 |
| BELGICA                   |                 0.00%                 |
| BOSNIA-HERZEGOVINA        |                 6.00%                 |
| CROACIA                   |                 0.00%                 |
| BULGARIA                  |                 0.00%                 |
| BIELORRUSIA               |                 6.00%                 |
| CIUDAD DEL VATICANO       |                 0.00%                 |
| REPUBLICA CHECA           |                 0.00%                 |
| DINAMARCA                 |                 0.00%                 |
| ESLOVAQUIA                |                 0.00%                 |
| ESLOVENIA                 |                 0.00%                 |
| ESPAÑA                    |                 0.00%                 |
| ESTONIA                   |                 0.00%                 |
| FINLANDIA                 |                 0.00%                 |
| FRANCIA                   |                 0.00%                 |
| GIBRALTAR                 |                 0.00%                 |
| GRECIA                    |                 0.00%                 |
| HOLANDA                   |                 0.00%                 |
| HUNGRIA                   |                 0.00%                 |
| IRLANDA                   |                 0.00%                 |
| ISLANDIA                  |                 0.00%                 |
| ISLAS FEROE               |                100.00%                |
| ITALIA                    |                 0.00%                 |
| LETONIA                   |                 0.00%                 |
| LIECHTENSTEIN             |                 0.00%                 |
| LITUANIA                  |                 0.00%                 |
| LUXEMBURGO                |                 0.00%                 |
| MACEDONIA                 |                 6.00%                 |
| MALTA                     |                 0.00%                 |
| MOLDAVIA                  |                 6.00%                 |
| MONACO                    |                 0.00%                 |
| MONTENEGRO                |                 0.00%                 |
| NORUEGA                   |                 0.00%                 |
| POLONIA                   |                 0.00%                 |
| PORTUGAL                  |                 0.00%                 |
| REINO UNIDO               |                 0.00%                 |
| ISLA GUERNESEY (ANG-NORM) |                 0.00%                 |
| ISLA JERSEY    (ANG-NORM) |                 0.00%                 |
| ISLA DE MAN               |                100.00%                |
| R. D. ALEMANA             |                 0.00%                 |
| RUMANIA                   |                 0.00%                 |
| SAN MARINO                |                 0.00%                 |
| SUECIA                    |                 0.00%                 |
| SUIZA                     |                 0.00%                 |
| TURQUIA                   |                 0.00%                 |
| UCRANIA                   |                 6.00%                 |
| RUSIA                     |                 1.50%                 |
| SERBIA                    |                 6.00%                 |
| BURKINA FASO (ALTO VOLTA) |                45.00%                 |
| ANGOLA                    |                45.00%                 |
| ARGELIA                   |                 6.00%                 |
| BENIN                     |                45.00%                 |
| BOTSWANA                  |                 0.00%                 |
| BOUVET (ISLA)             |                 0.00%                 |
| BURUNDI                   |                100.00%                |
| CABO VERDE                |                45.00%                 |
| CAMERUN                   |                 6.00%                 |
| COMORES                   |                 0.00%                 |
| CONGO                     |                 6.00%                 |
| CONGO (REP. DEMOCRATICA)  |                45.00%                 |
| COSTA DE MARFIL           |                 6.00%                 |
| CHAD                      |                100.00%                |
| DJIBUTI                   |                 0.00%                 |
| EGIPTO                    |                 6.00%                 |
| ERITREA                   |                100.00%                |
| ETIOPIA                   |                100.00%                |
| GABON                     |                 1.50%                 |
| GAMBIA                    |                45.00%                 |
| GHANA                     |                 6.00%                 |
| GUINEA CONAKRY            |                45.00%                 |
| GUINEA BISSAU             |                45.00%                 |
| GUINEA ECUATORIAL         |                45.00%                 |
| KENIA                     |                 6.00%                 |
| LESOTHO                   |                 0.00%                 |
| LIBERIA                   |                45.00%                 |
| LIBIA                     |                 1.50%                 |
| MADAGASCAR                |                100.00%                |
| MALAWI                    |                100.00%                |
| MALI                      |                45.00%                 |
| MARRUECOS                 |                 0.00%                 |
| MAURICIO                  |                 0.00%                 |
| MAURITANIA                |                45.00%                 |
| MAYOTE                    |                 0.00%                 |
| MOZAMBIQUE                |                45.00%                 |
| NAMIBIA                   |                100.00%                |
| NIGER                     |                100.00%                |
| NIGERIA                   |                45.00%                 |
| REP. CENTROAFRICANA       |                100.00%                |
| REP.SUDAFRICANA           |                 6.00%                 |
| REUNION                   |                 0.00%                 |
| RUANDA                    |                100.00%                |
| SANTA HELENA              |                 0.00%                 |
| SANTO TOME Y PRINCIPE     |                 0.00%                 |
| SENEGAL                   |                45.00%                 |
| SEYCHELLES                |                100.00%                |
| SIERRA LEONA              |                45.00%                 |
| SOMALIA                   |                45.00%                 |
| SUDAN                     |                100.00%                |
| SWAZILANDIA               |                100.00%                |
| TANZANIA                  |                 6.00%                 |
| TERR.BRITANICO DEL OC.IND |                 0.00%                 |
| TOGO                      |                45.00%                 |
| TUNICIA                   |                 1.50%                 |
| UGANDA                    |                100.00%                |
| ZAIRE                     |                 0.00%                 |
| PERT.Y PROV.A BUQUES NAC. |                 0.00%                 |
| PERT.Y PROV.A BUQUES EXT  |                 0.00%                 |
| PERT.Y PROV.AERONA.NAC    |                 0.00%                 |
| PERT.Y PROV.AERONA.EXT    |                 0.00%                 |
| BASES HISPANO-NORTEAMERIC |                 0.00%                 |
| MERCANCIAS ORIG-DEST.IND. |                 0.00%                 |
| PESCA DE ALTURA           |                 0.00%                 |
| ZAMBIA                    |                100.00%                |
| MERC.ESP.DESNACIONALIZADA |                 0.00%                 |
| COMER.ENTRE EM.NACIONALES |                 0.00%                 |
| MATRICULA TURISTICA       |                 0.00%                 |
| ZIMBABWE                  |                100.00%                |
| CURAÇAO                   |                100.00%                |
| SAN MARTIN                |                 0.00%                 |
| BONAIRE, SAN EUST.Y SABA  |                 0.00%                 |
| ANTILLAS NEERLANDESAS     |                 0.00%                 |
| ANGUILLA                  |                100.00%                |
| ANTIGUA Y BARBUDA         |                100.00%                |
| ARUBA                     |                100.00%                |
| ARGENTINA                 |                 1.50%                 |
| BAHAMAS                   |                 0.00%                 |
| BARBADOS                  |                 0.00%                 |
| BELICE                    |                 6.00%                 |
| BERMUDAS                  |                 0.00%                 |
| BOLIVIA                   |                 6.00%                 |
| BRASIL                    |                 1.50%                 |
| CANADA                    |                 0.00%                 |
| COLOMBIA                  |                 0.00%                 |
| COSTA RICA                |                 0.00%                 |
| CHILE                     |                 0.00%                 |
| CUBA                      |                 6.00%                 |
| DOMINICA                  |                 1.50%                 |
| ECUADOR                   |                 1.50%                 |
| EL SALVADOR               |                 6.00%                 |
| ESTADOS UNIDOS            |                 0.00%                 |
| GRANADA                   |                100.00%                |
| GROENLANDIA               |                 0.00%                 |
| GUADALUPE                 |                 0.00%                 |
| GUATEMALA                 |                 6.00%                 |
| GUAYANA                   |                100.00%                |
| GUAYANA FRANCESA          |                 0.00%                 |
| HONDURAS                  |                 6.00%                 |
| HAITI                     |                100.00%                |
| INDIAS OCCID. (VIRG.BRIT) |                 0.00%                 |
| I.CAYMAN                  |                 0.00%                 |
| I.MALVINAS                |                100.00%                |
| I. GEORGIA Y SANDWICH SUR |                 0.00%                 |
| I. TURQUESAS Y CAICOS     |                 0.00%                 |
| ISLAS VIRGENES BRITANICAS |                 0.00%                 |
| I.VIRGENES DE EEUU        |                100.00%                |
| JAMAICA                   |                 6.00%                 |
| MONTSERRAT                |                 0.00%                 |
| MARTINICA                 |                 0.00%                 |
| MEXICO                    |                 0.00%                 |
| NICARAGUA                 |                 6.00%                 |
| PANAMA                    |                 0.00%                 |
| PARAGUAY                  |                 0.00%                 |
| PERU                      |                 6.00%                 |
| PUERTO RICO               |                 0.00%                 |
| REPUBLICA DOMINICANA      |                 1.50%                 |
| SAN CRISTOBAL Y NEVIS     |                100.00%                |
| S. PEDRO Y MIQUELON       |                 0.00%                 |
| SAN VICENTE               |                100.00%                |
| SANTA LUCIA               |                100.00%                |
| SURINAM                   |                100.00%                |
| TRINIDAD Y TOBAGO         |                 0.00%                 |
| URUGUAY                   |                 0.00%                 |
| VENEZUELA                 |                 6.00%                 |
| ZONA CANAL DE PANAMA      |                 0.00%                 |
| AFGANISTAN                |                100.00%                |
| ARABIA SAUDITA            |                 0.00%                 |
| ARMENIA                   |                 6.00%                 |
| AZERBAIYAN                |                 6.00%                 |
| BAHREIN                   |                 0.00%                 |
| BANGLA DESH               |                45.00%                 |
| BIRMANIA                  |                 0.00%                 |
| BRUNEI                    |                100.00%                |
| BUTAN                     |                 0.00%                 |
| COREA DEL NORTE           |                 6.00%                 |
| COREA DEL SUR             |                 0.00%                 |
| CHINA                     |                 0.00%                 |
| CHIPRE                    |                 0.00%                 |
| EMIRATOS ARABES           |                 0.00%                 |
| FILIPINAS                 |                 6.00%                 |
| GEORGIA                   |                 6.00%                 |
| HONG-KONG                 |                 0.00%                 |
| INDIA                     |                 6.00%                 |
| INDONESIA                 |                 6.00%                 |
| IRAK                      |                 6.00%                 |
| IRAN                      |                 6.00%                 |
| ISRAEL                    |                 0.00%                 |
| JAPON                     |                 0.00%                 |
| JORDANIA                  |                 6.00%                 |
| CAMBOYA                   |                100.00%                |
| KAZAKHSTAN                |                 6.00%                 |
| KIRGUIZISTAN              |                 6.00%                 |
| KUWAIT                    |                 0.00%                 |
| LAOS                      |                100.00%                |
| LIBANO                    |                 1.50%                 |
| MACAO                     |                 0.00%                 |
| MALASIA                   |                 1.50%                 |
| MALDIVAS                  |                100.00%                |
| MONGOLIA                  |                 6.00%                 |
| NEPAL                     |                100.00%                |
| OMAN                      |                 0.00%                 |
| PAKISTAN                  |                 6.00%                 |
| TERRITORIO PALESTINO OCUP |                100.00%                |
| QATAR                     |                 0.00%                 |
| SINGAPUR                  |                 0.00%                 |
| SIRIA                     |                 6.00%                 |
| SRI LANKA                 |                 6.00%                 |
| TAILANDIA                 |                 6.00%                 |
| TAIWAN                    |                 0.00%                 |
| TAYIKISTAN                |                 0.00%                 |
| TIMOR ORIENTAL            |                 0.00%                 |
| TURKMENISTAN              |                100.00%                |
| UZBEKISTAN                |                100.00%                |
| VIETNAM                   |                 6.00%                 |
| VIETNAM DEL SUR           |                 6.00%                 |
| YEMEN NORTE               |                100.00%                |
| YEMEN SUR                 |                100.00%                |
| AUSTRALIA                 |                 0.00%                 |
| FIDJI                     |                 6.00%                 |
| I. KIRIBATI               |                 0.00%                 |
| PITCAIRU                  |                 0.00%                 |
| I. WALLIS Y FUTUNA        |                 0.00%                 |
| NAURU                     |                 0.00%                 |
| NUEVA CALEDONIA           |                100.00%                |
| NUEVA ZELANDA             |                 0.00%                 |
| VANUATU                   |                 0.00%                 |
| OCEANIA AUSTRALIANA       |                 0.00%                 |
| OCEANIA AMERICANA         |                 0.00%                 |
| SAMOA AMERICANA           |                 0.00%                 |
| GUAM                      |                 0.00%                 |
| ISLAS MARIANAS DEL NORTE  |                 0.00%                 |
| FEDER ESTADOS MICRONESIA  |                 0.00%                 |
| ISLAS MARSHALL            |                100.00%                |
| ISLAS COOK                |                 0.00%                 |
| OCEANIA NEOZELANDESA      |                 0.00%                 |
| PAPUA NUEVA GUINEA        |                 0.00%                 |
| PALAU                     |                 0.00%                 |
| POLINESA FRANCESA         |                 0.00%                 |
| REGIONES POLARES          |                 0.00%                 |
| ANTARTICA                 |                 0.00%                 |
| SALOMON                   |                 0.00%                 |
| SAMOA OCCIDENTAL          |                 0.00%                 |
| TONGA                     |                 0.00%                 |
| TOKELAU                   |                 0.00%                 |
| TUVALU                    |                 0.00%                 |
| TERRIT. FRANCES DEL SUR   |                 0.00%                 |
| ISLA BOUVET (VER 415)     |                 0.00%                 |
| TERR BRIT DEL OCEA INDICO |                 0.00%                 |
| NIUE                      |                 0.00%                 |
| FONDO EUROPEO INVERSIONES |                 0.00%                 |
| INNTITUCIONES UNION EUROP |                 0.00%                 |
| CODIGO ISIN XS PNR        |                 0.00%                 |
| ORG.INTERNACIONL NO EUROP |                 0.00%                 |
| ORGANISMOS INTERN.        |                 0.00%                 |
| BANCO CENTRAL EUROPEO     |                 0.00%                 |
| MOVIMIENTOS ENGLOBABLES   |                 0.00%                 |

### 6.4 Costes estándar <a name="c_estandar"></a>

La siguiente tabla detalla los **costes estándar** que se aplican en función del tipo de producto y del área comercial. Viene dado por un **importe fijo en euros**. 

| AREA                     | Producto                     |   Costes Estándar |
|:-------------------------|:-----------------------------|------------------:|
| Grandes Empresas         | Sindicados                   |             -3750 |
| Grandes Empresas         | Hipoteca                     |              -930 |
| Grandes Empresas         | PRESTAMO                     |             -1090 |
| Grandes Empresas         | Credito                      |             -1040 |
| Grandes Empresas         | Aval comercial               |              -100 |
| Grandes Empresas         | Credito documentario         |              -110 |
| Grandes Empresas         | Aval tecnico                 |              -100 |
| Grandes Empresas         | Aval financiero              |              -490 |
| Grandes Empresas         | Derivado                     |             -1040 |
| Grandes Empresas         | Bonos Corporativos           |              -290 |
| Grandes Empresas         | Bonos asegurados             |              -290 |
| Grandes Empresas         | Posiciones de titulizacion   |              -290 |
| Grandes Empresas         | Lineas aseg. emision pag     |              -900 |
| Grandes Empresas         | Factoring                    |             -2360 |
| Grandes Empresas         | Confirming                   |             -1020 |
| Grandes Empresas         | Anticipo de facturas         |              -260 |
| Grandes Empresas         | Financiacion (Import/Export) |              -140 |
| Grandes Empresas         | Leasing                      |              -260 |
| Grandes Empresas         | Renting                      |              -260 |
| Grandes Empresas         | Descuento Comercial          |              -670 |
| Grandes Empresas         | Tax Lease                    |             -2690 |
| Grandes Empresas         | Tarjetas de Credito          |              -190 |
| Grandes Empresas         | ATAs                         |             -2170 |
| Grandes Empresas         | Prestamo garantizado         |             -2170 |
| Grandes Empresas         | Prestamo de valores          |             -2170 |
| Grandes Empresas         | Renta Variable               |              -330 |
| Grandes Empresas         | Lineas Avales                |              -170 |
| Grandes Empresas         | Lineas Descuento             |              -330 |
| Grandes Empresas         | Financiacion capital call    |             -1020 |
| Banca de Empresas        | Sindicados                   |             -1600 |
| Banca de Empresas        | Hipoteca                     |              -420 |
| Banca de Empresas        | PRESTAMO                     |              -430 |
| Banca de Empresas        | Credito                      |              -340 |
| Banca de Empresas        | Aval comercial               |              -150 |
| Banca de Empresas        | Credito documentario         |              -110 |
| Banca de Empresas        | Aval tecnico                 |              -150 |
| Banca de Empresas        | Aval financiero              |              -260 |
| Banca de Empresas        | Derivado                     |              -280 |
| Banca de Empresas        | Bonos Corporativos           |              -270 |
| Banca de Empresas        | Bonos asegurados             |              -270 |
| Banca de Empresas        | Posiciones de titulizacion   |              -270 |
| Banca de Empresas        | Lineas aseg. emision pag     |              -480 |
| Banca de Empresas        | Factoring                    |             -1580 |
| Banca de Empresas        | Confirming                   |              -600 |
| Banca de Empresas        | Anticipo de facturas         |               -40 |
| Banca de Empresas        | Financiacion (Import/Export) |               -60 |
| Banca de Empresas        | Leasing                      |              -290 |
| Banca de Empresas        | Renting                      |              -290 |
| Banca de Empresas        | Descuento Comercial          |              -240 |
| Banca de Empresas        | Tax Lease                    |             -2190 |
| Banca de Empresas        | Tarjetas de Credito          |               -90 |
| Banca de Empresas        | ATAs                         |             -1250 |
| Banca de Empresas        | Prestamo garantizado         |             -1250 |
| Banca de Empresas        | Prestamo de valores          |             -1250 |
| Banca de Empresas        | Renta Variable               |               -90 |
| Banca de Empresas        | Lineas Avales                |               -30 |
| Banca de Empresas        | Lineas Descuento             |               -50 |
| Banca de Empresas        | Financiacion capital call    |              -600 |
| Mayorista                | Sindicados                   |             -2090 |
| Mayorista                | Hipoteca                     |              -480 |
| Mayorista                | PRESTAMO                     |              -720 |
| Mayorista                | Credito                      |              -480 |
| Mayorista                | Aval comercial               |              -160 |
| Mayorista                | Credito documentario         |              -110 |
| Mayorista                | Aval tecnico                 |              -160 |
| Mayorista                | Aval financiero              |               -70 |
| Mayorista                | Derivado                     |              -140 |
| Mayorista                | Bonos Corporativos           |              -170 |
| Mayorista                | Bonos asegurados             |              -170 |
| Mayorista                | Posiciones de titulizacion   |              -170 |
| Mayorista                | Lineas aseg. emision pag     |              -510 |
| Mayorista                | Factoring                    |             -1480 |
| Mayorista                | Confirming                   |              -740 |
| Mayorista                | Anticipo de facturas         |              -170 |
| Mayorista                | Financiacion (Import/Export) |              -210 |
| Mayorista                | Leasing                      |              -320 |
| Mayorista                | Renting                      |              -320 |
| Mayorista                | Descuento Comercial          |              -290 |
| Mayorista                | Tax Lease                    |              -510 |
| Mayorista                | Tarjetas de Credito          |               -40 |
| Mayorista                | ATAs                         |             -7310 |
| Mayorista                | Prestamo garantizado         |             -7310 |
| Mayorista                | Prestamo de valores          |             -7310 |
| Mayorista                | Renta Variable               |               -80 |
| Mayorista                | Lineas Avales                |                 0 |
| Mayorista                | Lineas Descuento             |                 0 |
| Mayorista                | Financiacion capital call    |              -740 |
| Banca Privada            | Sindicados                   |             -2090 |
| Banca Privada            | Hipoteca                     |              -400 |
| Banca Privada            | PRESTAMO                     |              -510 |
| Banca Privada            | Credito                      |              -470 |
| Banca Privada            | Aval comercial               |              -270 |
| Banca Privada            | Credito documentario         |              -110 |
| Banca Privada            | Aval tecnico                 |              -270 |
| Banca Privada            | Aval financiero              |              -210 |
| Banca Privada            | Derivado                     |              -170 |
| Banca Privada            | Bonos Corporativos           |              -280 |
| Banca Privada            | Bonos asegurados             |              -280 |
| Banca Privada            | Posiciones de titulizacion   |              -280 |
| Banca Privada            | Lineas aseg. emision pag     |              -340 |
| Banca Privada            | Factoring                    |             -1480 |
| Banca Privada            | Confirming                   |              -480 |
| Banca Privada            | Anticipo de facturas         |              -170 |
| Banca Privada            | Financiacion (Import/Export) |              -210 |
| Banca Privada            | Leasing                      |              -390 |
| Banca Privada            | Renting                      |              -390 |
| Banca Privada            | Descuento Comercial          |              -220 |
| Banca Privada            | Tax Lease                    |             -1830 |
| Banca Privada            | Tarjetas de Credito          |              -100 |
| Banca Privada            | ATAs                         |             -2170 |
| Banca Privada            | Prestamo garantizado         |             -2170 |
| Banca Privada            | Prestamo de valores          |             -2170 |
| Banca Privada            | Renta Variable               |               -90 |
| Banca Privada            | Lineas Avales                |               -20 |
| Banca Privada            | Lineas Descuento             |                 0 |
| Banca Privada            | Financiacion capital call    |              -480 |
| Banca Patrimonial        | Sindicados                   |             -1560 |
| Banca Patrimonial        | Hipoteca                     |             -1110 |
| Banca Patrimonial        | PRESTAMO                     |              -940 |
| Banca Patrimonial        | Credito                      |              -750 |
| Banca Patrimonial        | Aval comercial               |              -500 |
| Banca Patrimonial        | Credito documentario         |              -110 |
| Banca Patrimonial        | Aval tecnico                 |              -500 |
| Banca Patrimonial        | Aval financiero              |              -290 |
| Banca Patrimonial        | Derivado                     |              -490 |
| Banca Patrimonial        | Bonos Corporativos           |              -510 |
| Banca Patrimonial        | Bonos asegurados             |              -510 |
| Banca Patrimonial        | Posiciones de titulizacion   |              -510 |
| Banca Patrimonial        | Lineas aseg. emision pag     |              -630 |
| Banca Patrimonial        | Factoring                    |             -1480 |
| Banca Patrimonial        | Confirming                   |              -980 |
| Banca Patrimonial        | Anticipo de facturas         |              -110 |
| Banca Patrimonial        | Financiacion (Import/Export) |              -210 |
| Banca Patrimonial        | Leasing                      |              -490 |
| Banca Patrimonial        | Renting                      |              -490 |
| Banca Patrimonial        | Descuento Comercial          |              -410 |
| Banca Patrimonial        | Tax Lease                    |             -1350 |
| Banca Patrimonial        | Tarjetas de Credito          |              -150 |
| Banca Patrimonial        | ATAs                         |               -40 |
| Banca Patrimonial        | Prestamo garantizado         |               -40 |
| Banca Patrimonial        | Prestamo de valores          |               -40 |
| Banca Patrimonial        | Renta Variable               |              -280 |
| Banca Patrimonial        | Lineas Avales                |              -240 |
| Banca Patrimonial        | Lineas Descuento             |              -840 |
| Banca Patrimonial        | Financiacion capital call    |              -980 |
| Resto de Banca Comercial | Sindicados                   |             -1430 |
| Resto de Banca Comercial | Hipoteca                     |              -160 |
| Resto de Banca Comercial | PRESTAMO                     |               -50 |
| Resto de Banca Comercial | Credito                      |              -100 |
| Resto de Banca Comercial | Aval comercial               |               -90 |
| Resto de Banca Comercial | Credito documentario         |              -110 |
| Resto de Banca Comercial | Aval tecnico                 |               -90 |
| Resto de Banca Comercial | Aval financiero              |               -90 |
| Resto de Banca Comercial | Derivado                     |               -10 |
| Resto de Banca Comercial | Bonos Corporativos           |               -50 |
| Resto de Banca Comercial | Bonos asegurados             |               -50 |
| Resto de Banca Comercial | Posiciones de titulizacion   |               -50 |
| Resto de Banca Comercial | Lineas aseg. emision pag     |              -510 |
| Resto de Banca Comercial | Factoring                    |             -1190 |
| Resto de Banca Comercial | Confirming                   |              -740 |
| Resto de Banca Comercial | Anticipo de facturas         |              -170 |
| Resto de Banca Comercial | Financiacion (Import/Export) |              -210 |
| Resto de Banca Comercial | Leasing                      |              -150 |
| Resto de Banca Comercial | Renting                      |              -150 |
| Resto de Banca Comercial | Descuento Comercial          |              -110 |
| Resto de Banca Comercial | Tax Lease                    |             -1820 |
| Resto de Banca Comercial | Tarjetas de Credito          |               -30 |
| Resto de Banca Comercial | ATAs                         |               -70 |
| Resto de Banca Comercial | Prestamo garantizado         |               -70 |
| Resto de Banca Comercial | Prestamo de valores          |               -70 |
| Resto de Banca Comercial | Renta Variable               |               -50 |
| Resto de Banca Comercial | Lineas Avales                |              -160 |
| Resto de Banca Comercial | Lineas Descuento             |              -430 |
| Resto de Banca Comercial | Financiacion capital call    |              -740 |
| Banca de Particulares    | Sindicados                   |             -2090 |
| Banca de Particulares    | Hipoteca                     |              -230 |
| Banca de Particulares    | PRESTAMO                     |              -220 |
| Banca de Particulares    | Credito                      |              -280 |
| Banca de Particulares    | Aval comercial               |              -160 |
| Banca de Particulares    | Credito documentario         |              -110 |
| Banca de Particulares    | Aval tecnico                 |              -160 |
| Banca de Particulares    | Aval financiero              |              -130 |
| Banca de Particulares    | Derivado                     |              -120 |
| Banca de Particulares    | Bonos Corporativos           |               -60 |
| Banca de Particulares    | Bonos asegurados             |               -60 |
| Banca de Particulares    | Posiciones de titulizacion   |               -60 |
| Banca de Particulares    | Lineas aseg. emision pag     |              -410 |
| Banca de Particulares    | Factoring                    |             -1480 |
| Banca de Particulares    | Confirming                   |              -600 |
| Banca de Particulares    | Anticipo de facturas         |              -260 |
| Banca de Particulares    | Financiacion (Import/Export) |              -420 |
| Banca de Particulares    | Leasing                      |              -400 |
| Banca de Particulares    | Renting                      |              -400 |
| Banca de Particulares    | Descuento Comercial          |              -240 |
| Banca de Particulares    | Tax Lease                    |             -3870 |
| Banca de Particulares    | Tarjetas de Credito          |               -60 |
| Banca de Particulares    | ATAs                         |             -2170 |
| Banca de Particulares    | Prestamo garantizado         |             -2170 |
| Banca de Particulares    | Prestamo de valores          |             -2170 |
| Banca de Particulares    | Renta Variable               |               -60 |
| Banca de Particulares    | Lineas Avales                |                 0 |
| Banca de Particulares    | Lineas Descuento             |                 0 |
| Banca de Particulares    | Financiacion capital call    |              -600 |
| Banca Personal           | Sindicados                   |             -2090 |
| Banca Personal           | Hipoteca                     |              -140 |
| Banca Personal           | PRESTAMO                     |              -200 |
| Banca Personal           | Credito                      |              -210 |
| Banca Personal           | Aval comercial               |              -130 |
| Banca Personal           | Credito documentario         |              -110 |
| Banca Personal           | Aval tecnico                 |              -130 |
| Banca Personal           | Aval financiero              |              -100 |
| Banca Personal           | Derivado                     |              -140 |
| Banca Personal           | Bonos Corporativos           |               -60 |
| Banca Personal           | Bonos asegurados             |               -60 |
| Banca Personal           | Posiciones de titulizacion   |               -60 |
| Banca Personal           | Lineas aseg. emision pag     |              -310 |
| Banca Personal           | Factoring                    |             -1480 |
| Banca Personal           | Confirming                   |              -740 |
| Banca Personal           | Anticipo de facturas         |              -170 |
| Banca Personal           | Financiacion (Import/Export) |              -210 |
| Banca Personal           | Leasing                      |              -230 |
| Banca Personal           | Renting                      |              -230 |
| Banca Personal           | Descuento Comercial          |              -120 |
| Banca Personal           | Tax Lease                    |              -330 |
| Banca Personal           | Tarjetas de Credito          |               -50 |
| Banca Personal           | ATAs                         |             -2170 |
| Banca Personal           | Prestamo garantizado         |             -2170 |
| Banca Personal           | Prestamo de valores          |             -2170 |
| Banca Personal           | Renta Variable               |               -50 |
| Banca Personal           | Lineas Avales                |                 0 |
| Banca Personal           | Lineas Descuento             |                 0 |
| Banca Personal           | Financiacion capital call    |              -740 |
| FIG                      | Sindicados                   |             -2090 |
| FIG                      | Hipoteca                     |              -440 |
| FIG                      | PRESTAMO                     |             -2280 |
| FIG                      | Credito                      |              -610 |
| FIG                      | Aval comercial               |              -180 |
| FIG                      | Credito documentario         |              -110 |
| FIG                      | Aval tecnico                 |              -180 |
| FIG                      | Aval financiero              |              -200 |
| FIG                      | Derivado                     |              -300 |
| FIG                      | Bonos Corporativos           |              -540 |
| FIG                      | Bonos asegurados             |              -540 |
| FIG                      | Posiciones de titulizacion   |              -540 |
| FIG                      | Lineas aseg. emision pag     |              -480 |
| FIG                      | Factoring                    |             -1480 |
| FIG                      | Confirming                   |              -740 |
| FIG                      | Anticipo de facturas         |              -170 |
| FIG                      | Financiacion (Import/Export) |              -210 |
| FIG                      | Leasing                      |              -320 |
| FIG                      | Renting                      |              -320 |
| FIG                      | Descuento Comercial          |              -270 |
| FIG                      | Tax Lease                    |             -1820 |
| FIG                      | Tarjetas de Credito          |              -210 |
| FIG                      | ATAs                         |             -2170 |
| FIG                      | Prestamo garantizado         |             -2170 |
| FIG                      | Prestamo de valores          |             -2170 |
| FIG                      | Renta Variable               |              -200 |
| FIG                      | Lineas Avales                |                 0 |
| FIG                      | Lineas Descuento             |                 0 |
| FIG                      | Financiacion capital call    |              -740 |




### 6.5 Tipo de producto y Credit Conversion Factor (CCF) aplicables <a name="ccf"></a>

La siguiente tabla detalla tipos de productos disponibles para simular en la herramienta de RAROC y los **CCF** que se aplican a la exposición fuera de balance (disponible) en función del tipo de producto. Viene dado por un **porcentaje**. 

| DESCRIPCION                                                   | CCF     |
|:--------------------------------------------------------------|:--------|
| HIPOTECA                                                      | 40.00%  |
| PRESTAMO                                                      | 40.00%  |
| CREDITO                                                       | 40.00%  |
| AVAL COMERCIAL (SOBRE TRANSPORTE, BONOS ADUANEROS Y FISCALES) | 50.00%  |
| CREDITO DOCUMENTARIO (IMPORT/EXPORT CON REMESA COMO GARANTIA) | 50.00%  |
| AVAL TECNICO                                                  | 20.00%  |
| AVAL FINANCIERO                                               | 100.00% |
| DERIVADO                                                      | 100.00% |
| BONOS CORPORATIVOS                                            | 0.00%   |
| BONOS ASEGURADOS                                              | 0.00%   |
| POSICIONES DE TITULIZACION                                    | 0.00%   |
| LINEAS ASEGURAMIENTO EMISION PAGARES/COLOCACION EMISIONES     | 50.00%  |
| FACTORING                                                     | 0.00%   |
| CONFIRMING                                                    | 0.00%   |
| ANTICIPO DE FACTURAS                                          | 0.00%   |
| FINANCIACION (IMPORT/EXPORT)                                  | 0.00%   |
| LEASING                                                       | 0.00%   |
| RENTING                                                       | 0.00%   |
| DESCUENTO COMERCIAL                                           | 0.00%   |
| TAX LEASE                                                     | 0.00%   |
| TARJETAS DE CREDITO                                           | 0.00%   |
| ATAS (CON ACUERDO GMRA)                                       | 0.00%   |
| PRESTAMO GARANTIZADO (CON ACUERDO GMSLA)                      | 0.00%   |
| PRESTAMO DE VALORES                                           | 0.00%   |
| RENTA VARIABLE                                                | 0.00%   |
| FINANCIACION CAPITAL CALL                                     | 0.00%   |
| SINDICADOS                                                    | 0.00%   |
| LINEAS AVALES                                                 | 0.00%   |
| LINEAS DESCUENTO                                              | 0.00%   |




### 6.6 RAROC Objetivo <a name="rarocobj"></a>

En la siguiente tabla se detallan los **niveles objetivos de rentabilidad** establecidos en el Presupuesto Anual de Negocio y en el Marco de Apetito al Riesgo para cada área comercial, según las características de la contraparte. 

| Área comercial           | Rating      | Facturación   |  RAROC Objetivo  |
|:-------------------------|:------------|:--------------|:----------------:|
| U.G.E                    | A- o mejor  |               |      11.00%      |
| U.G.E                    | BBB- o BBB+ |               |      12.00%      |
| U.G.E                    | BB+ - BB-   |               |      14.00%      |
| U.G.E                    | B+ o peor   |               |      18.00%      |
| Resto Mayorista          |             |               |      11.00%      |
| Banca de Empresas        | A- o mejor  | >= 25 MM €    |      11.00%      |
| Banca de Empresas        | A- o mejor  | < 25 MM €     |      15.00%      |
| Banca de Empresas        | BBB- / BBB+ | >= 25 MM €    |      12.00%      |
| Banca de Empresas        | BBB- / BBB+ | < 25 MM €     |      15.00%      |
| Banca de Empresas        | BB+ / BB-   |               |      18.00%      |
| Banca de Empresas        | B+ o peor   |               |      22.00%      |
| Resto de banca comercial |             |               |      24.00%      |
| Banca Patrimonial        |             |               |      11.00%      |
| Banca Privada            |             |               |      15.00%      |
| Banca Personal           |             |               |      18.00%      |
| Banca de Particulares    |             |               |      24.00%      |


