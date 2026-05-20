# [KNOWLEDGE_BASE] - BASE DE CONOCIMIENTO CENTRAL      #


## 1. Fundamentos de RAROC

### 1.1 Definición de RAROC (Risk-Adjusted Return on Capital) <a name="definicion"></a>
El RAROC es una métrica que mide la rentabilidad ajustada al riesgo y que permite evaluar si la rentabilidad de una operativa genera valor para el banco teniendo en cuenta el riesgo asociado. Se obtiene como el cociente entre el resultado ajustado al riesgo y los requerimientos de capital asociados a una unidad operativa (operación, cliente, área, etc.).

### 1.2 Propósito de RAROC en Banca March <a name="proposito"></a>


En Banca March, el RAROC se utiliza para **apoyar en la toma de decisiones**. El uso de esta métrica aplica desde el momento de sancionar una operación (en el que se evalúa si esta genera valor), hasta el seguimiento de las diferentes carteras de clientes (diferenciando aquellos clientes que son rentables de los que no).
De esta forma, se establece un **marco basado en la objetividad a la hora de fijar precios y de medir la rentabilidad** a distintos niveles. Este marco permite fijar niveles objetivos de rentabilidad acordes con la planificación y estrategia de Banca March. 


### 1.3 Fórmula general del RAROC <a name="formula"></a>

La fórmula abreviada del RAROC es: $$ \text{RAROC} = \frac{\text{Margen neto ajustado al riesgo}}{\text{Requerimiento de capital regulatorio}} $$


La fórmula detallada de cálculo del RAROC es: 
$$ \text{RAROC} = \frac{\text{Margen} - \text{Coste de financiación} - \text{Coste estándar} - \text{Coste por riesgo de crédito}}{\text{Requerimientos de capital (riesgo de crédito)} + \text{Requerimientos de capital (riesgo operacional)}} $$


## 2. Componentes principales de la fórmula <a name="componentes"></a>


### 2.1 Numerador del RAROC: resultados ajustados al riesgo <a name="numerador"></a>
- **Margen**. Ingresos obtenidos por intereses y comisiones. 
- **Coste de financiación**. Coste asociado a la financiación de la operación de activo presentada (fijado por el Área Financiera), que incluye el coste asociado al tipo de interés (el Euríbor plazo) y el coste de liquidez, que viene recogido en los Precios de Transferencia publicados anualmente en SOMOS. Además, hay otros costes financieros añadidos como el coste relativo al aval de instituciones (ICO, BEI, FEI) o entidades (Sociedades de Garantía Recíproca) (, el coste de cobertura de tipo fijo en operaciones a tipo fijo (fijado por Tesorería), impuesto AJDs en hipotecas, etc. Por tanto, el margen financiero se define como $$\text{Margen financiero} = \text{Margen de intereses y comisiones} - \text{Coste de financiación}$$ 

- **Coste estándar o de estructura**. Coste operativo del banco a nivel operación (modelo desarrollado por Control de Gestión). Es un coste unitario en euros fijado por producto. Por tanto, el margen de explotación viene dado por $$ \text{Margen de explotación} = \text{Margen financiero} - \text{Coste estándar}$$

- **Coste por riesgo de crédito**. Coste asociado a la dotación de provisiones que conlleva la operación en base a la probabilidad de que el cliente impague (fijado por la Circular 6/2021 de Banco de España), también llamado “Pérdida Esperada”. Además, si la operación está sujeta a riesgo país se incluye en este coste una prima de riesgo adicional en forma de dotación extraordinaria. De este modo, se obtiene la siguiente equivalencia: $$ \text{Resultados ajustados al riesgo} = \text{Margen de explotación} - \text{Coste por riesgo de crédito} $$



### 2.2 Denominador del RAROC: consumo de capital <a name="denominador"></a>
El denominador del RAROC son los requerimientos de capital por riesgo de crédito y por riesgo operacional. 

- **Requerimientos de Capital por Riesgo de Crédito**. La normativa (CRR) establece unas ponderaciones (*Risk Weights*) en función de las características de la operación, de la contraparte y de las garantías aportadas, de modo que cada operación de activo tiene un consumo de capital asociado. De esta forma, se pondera la exposición de cara a obtener el consumo de capital por riesgo de crédito. Finalmente, sobre esta exposición ponderada, se aplica un porcentaje para obtener el requerimiento de capital. Este porcentaje difiere en cada entidad en función de su estructura. El porcentaje de requerimientos de capital para Banca March es del 18%.
De este modo, los requerimientos de capital por riesgo de crédito vienen dados por la siguiente fórmula: $$ \text{Requerimiento de Capital (crédito)} = (\text{Exposición} - \text{Valor garantías (financieras)}) \cdot \text{Ponderación por riesgo (\%)} \cdot 18\% $$

- **Requerimientos de Capital por Riesgo Operacional.** Por su parte, los requerimientos de capital por riesgo operacional se calculan a través de la siguiente equivalencia: $$ \text{Requerimiento de Capital (operacional)} = 12\% \cdot \text{Margen bruto} \cdot 18\% $$
En comparación con el consumo de capital por riesgo de crédito, el consumo de capital por riesgo operacional es un valor despreciable. 



#### 2.2.1 Densidad de los Activos Ponderados por Riesgo (APRs) <a name="APRs"></a>
La densidad de activos ponderados por riesgo mide la relación entre el requerimiento de capital regulatorio exigido y la exposición al riesgo. Por tanto, evalúa la eficiencia de la inversión desde el punto de vista del consumo de capital. Se calcula como el cociente de los activos ponderados por riesgo y la exposición de la operación: $$ \text{Densidad APRs} = \frac{(\text{Exposición} - \text{Provisiones} - \text{Garantías financieras}) \cdot \text{Ponderación por riesgo (\%)} \cdot \text{Factor PYME}}{\text{Exposición}} $$
donde la `Exposición` se calcula como: 
$$ \text{Exposición} =  \text{Dispuesto} + (\text{CCF} \cdot \text{Fuera de balance})$$

El *Credit Conversion Factor (CCF)* es un parámetro normativo que depende del producto y refleja la probabilidad de que la línea no comprometida (confirming, financiación, import/export, etc.), que representa una exposición fuera de balance, sea dispuesta. 


#### 2.2.2 El rol de las garantías en el consumo de capital <a name="garantias_APRs"></a>
A continuación, se detalla cómo afectan los diferentes tipos de garantías sobre el consumo de capital: 
- **Garantías financieras**. Estas garantías mitigan la exposición, es decir, la parte del riesgo cubierta por estas garantías no consume capital por riesgo de crédito. El valor de la garantía no se aplica directamente a la hora de mitigar, si no que la normativa establece una serie de descuentos aplicables sobre el valor de las mismas con el objetivo de recoger la volatilidad de las mismas.
- **Garantías inmobiliarias**. Desde el punto de vista del consumo de capital tienen ponderaciones (*Risk Weights*) diferentes (generalmente más bajas) que las ponderaciones relativas a garantías personales. 
- **Garantías personales**. Se asigna la ponderación (*Risk Weight*) en función de las características de la contraparte (calidad crediticia, PYME/No PYME…). Desde el punto de vista de los avales, aquellas operaciones avaladas por instituciones ponderan al 0% la parte de la exposición avalada (es decir, mitigan la exposición avalada por la institución). En caso de avales de entidades financieras (como SGRs) o aseguradoras también se introducen ponderaciones más bajas en función de la calificación de estas. Por último, empresas calificadas como Investment Grade por S&P, Fitch o Moodys también introducen ponderaciones menos conservadoras que aquellas sin calificación.


#### 2.2.3 Factor PYME: reducción de requerimientos de capital <a name="factor_pyme"></a>

El **factor PYME** es una medida que introduce la normativa con el objetivo de favorecer la financiación al tejido empresarial. De esta forma, para aquellas empresas con facturación inferior a 50 MM €, la normativa introduce un factor reductor de los requerimientos de capital.

Este factor, se calcula en base a la siguiente fórmula:
$$ \text{Factor PYME} = \frac{\min(E^*, 2.500.000€) \cdot 76,19\% + \max(E^* - 2.500.000€, 0) \cdot 85\%}{E^*} $$
Siendo $E^*$ el importe total adeudado excluyendo las exposiciones garantizadas por bienes inmuebles residenciales.  


## 3. Contexto de negocio e interpretación del resultado

### 3.1 Tipos de RAROC <a name="tipos"></a>
- **RAROC histórico 12 meses**: esta métrica permite evaluar la rentabilidad ajustada al riesgo de un cliente, grupo de riesgo o área de negocio en los últimos 12 meses. Para ello, se utiliza el margen de explotación interanual y se aplica el promedio de provisiones y requerimiento de capital de los últimos 12 meses.

- **RAROC proyectado 12 meses**: esta métrica permite evaluar la rentabilidad ajustada al riesgo de un cliente, grupo de riesgo o área de negocio en los próximos 12 meses. Para ello, se cogen las posiciones actuales del cliente y se proyectan a 12 meses teniendo en cuenta amortizaciones y vencimientos. 

- **RAROC simulado**: estimación de la rentabilidad ajustada al riesgo de una nueva operación (comparándola con un RAROC objetivo fijado). Para ello, se proyectan los flujos que se esperan a toda la vida de la operación: margen por intereses y comisiones, costes estándar, provisiones y requerimiento de capital. Cabe diferenciar entre dos tipos de RAROC simulado:
  - **RAROC simulado a 12 meses**. 
  - **RAROC simulado a toda la vida de la operación**. 
 
  Existen casuísticas en las que el RAROC a 12 meses no cubre costes pero sí el RAROC a toda la vida de la operación (por ejemplo, hipotecas mixtas). Lo importante, y lo que se evalúa principalmente, es que el RAROC a toda la vida cubra costes y genere valor. 


### 3.2 Niveles de rentabilidad <a name="niveles"></a>
La creación de valor se obtiene gracias a un nivel objetivo definido que se pone Banca March, establecido en el Presupuesto Anual de Negocio y en el Marco de Apetito al Riesgo, y que se traslada a distintas áreas de negocio (`RAROC Objetivo`). 

- Si un **RAROC es negativo** significa que no cubrimos los costes, y, según la Normativa de Banco de España, debemos provisionar la diferencia porque la entidad está vendiendo por debajo de su coste, con el consecuente perjuicio directo en la cuenta de resultados. 
- Si un **RAROC está entre el 0% y el 10%**, cubrimos los costes normativos, pero no el coste de capital. El coste de capital es la rentabilidad mínima que exigen los accionistas. Suele venir expresado en un porcentaje medido sobre los recursos propios; actualmente en BM se aplica un coste de capital del 10%.
- Si un **RAROC supera el RAROC objetivo**, generamos valor al accionista en los niveles requeridos para ese cliente o Grupo. 
- **¿Cómo impacta el rating BM en el RAROC objetivo?** A los clientes calificados con *peor rating interno* o *sin rating* asignado se les exige una mayor rentabilidad, asignándoles un RAROC objetivo mayor.


### 3.3 Factores que influyen en el RAROC <a name="factores"></a>
 El RAROC que obtenemos en una operación puede variar dependiendo de los siguientes factores:
- El *importe de la operación*.
- El *tamaño de la compañía* y *segmento del cliente*. 
- La *exposición al banco* o su *cifra de negocio*. 
- A igualdad de precio, una operación con *garantía real* tendrá un RAROC mayor que una con garantía personal. 
- Si *no se alcanza* el nivel objetivo con garantía personal será necesario *incrementar el precio*. 

Un precio puede no ser óptimo de forma aislada, pero ser aceptable con una visión global si es acompañado de otros negocios que generan rentabilidad y no consumen capital (AuMs, seguros, etc.)

En el contexto de campañas comerciales, como el caso de hipotecas mixtas, el precio viene fijado por la campaña por lo que, aunque salga un RAROC bajo (o negativo), este precio no se está evaluando como tal (ya que ha sido aprobado para la campaña). 



## 4. Guía de uso de la herramienta de cálculo 

La transacción 1693 del terminal financiero muestra los datos de RAROC histórico y proyectado a nivel cliente y permite simular nuevas operaciones con el objetivo de evaluar su rentabilidad tanto los 12 primeros meses como a toda la vida de la operación. Es importante mencionar, ante nuevos usuarios de la herramienta, que se dispone de un video tutorial en `SOMOS`, clickando en aplicaciones (esquina superior derecha), bajando con el cursor hasta el apartado `Simuladores` y pinchando en `RAROC`.

### 4.1 Acceso a la herramienta <a name="acceso"></a>
La herramienta posee dos modalidades de acceso: 
- **Opción 1: Simular operaciones para nuevo cliente o búsqueda de simulaciones ya creadas**. Se debe acceder por esta opción para simular operaciones para clientes que no tienen SIP en el banco, o para recuperar simulaciones ya creadas. En ocasiones, por error, se accede a través de esta opción rellenando manualmente todos los campos y simulando la nueva operativa. El problema es que, al ser esta opción un simulador libre (en el que se introducen manualmente todos los datos), la proyección no viaja a `PUZZLE` de cara a presentar una nueva propuesta en la que aparezca la proyección realizada. En estos casos, hay que realizar una nueva proyección entrando por la opción 2.
En caso de querer recuperar una proyección en la que se haya estado trabajando, se accederá por la opción 1 y se pinchará en el botón `Buscar proyección` (situado en la esquina inferior derecha de la pantalla). En el menú que aparece, se puede utilizar el número de proyección o, en caso de no tenerlo, basta con incluir el sip del grupo o cliente y la fecha en la que realizamos la proyección. Una forma de saber las proyecciones que hemos realizado con un cliente es visitar el entorno RAROC de `PUZZLE`. En él, aparecen todas las proyecciones diferenciando aquellas en estado borrador, de aquellas a la espera de una sanción o que ya hayan sido sancionadas.
Si un cliente tiene sip en Banca March, aunque no tenga posiciones, hay que entrar siempre por la opción 2. 

- **Opción 2: Acceso a datos históricos de clientes con opción de realizar la proyección**. En la primera ventana saldrá la información relativa al RAROC histórico y para crear una nueva proyección habrá que pulsar en `RAROC Proyectado`. 
 En la cabecera de la nueva proyección aparece el número de proyección que nos permitirá recuperarla de forma sencilla en un futuro o gestionarla a través de `PUZZLE`.

### 4.2 Descripción de pantallas <a name="pantallas"></a>

#### 4.2.1 RAROC histórico 12 meses <a name="pantalla_hist"></a>

En esta pantalla se puede observar el detalle relativo al comportamiento del cliente en los últimos 12 meses desde el punto de vista de la rentabilidad ajustada al riesgo.
- **Cabecera del grupo o cliente:** en la parte superior de la pantalla se muestra el SIP del grupo o cliente, el nombre, la fecha del cálculo y el área de negocio al que pertenece.
- **RAROC calculado:** es el RAROC generado por el grupo o cliente en los últimos 12 meses.
- **Densidad de APRs:** se calcula como el ratio entre los activos ponderados por riesgo y la exposición. Es decir, evalúa la ponderación que se aplica sobre la exposición en el cálculo de los requerimientos de capital. Valores altos de este ratio significan un mayor consumo por lo que, cuanto menor sea el ratio, más eficiente será la operativa desde el punto de vista del consumo de capital. 
- **Rentabilidad ajustada al riesgo:** en este cuadro se muestran las diferentes partidas relativas a la rentabilidad de cada miembro del grupo de riesgo. Estas partidas se obtienen de los informes interanuales de control de gestión. A estos datos, se añade la cifra de provisiones (en el campo `Importe total cobertura`) para obtener los `Resultados ajustados al riesgo` que supone el numerador del RAROC.
- **Consumo de capital:** Los bancos debemos mantener un porcentaje de capital en relación con la calidad de los activos. Este porcentaje se visualizará en la pantalla del aplicativo a la derecha de la cabecera. En el cuadro se muestra el requerimiento de capital medio de los últimos 12 meses; así como la exposición y los APRs de cada miembro del grupo en la actualidad. No todos los riesgos tienen la misma calidad, y por tanto, no se computan igual a efectos de consumo de capital de acuerdo con la regulación del Banco de España. Por ejemplo, una primera Hipoteca Residencial con bajo `Loan to Value` es considerada más segura que un préstamo personal, por tanto es necesario aplicar coeficientes correctores sobre la exposición. Otro componente de la carga de capital que han de cubrir los bancos responde al riesgo operacional que se calcula de manera estándar según la fórmula descrita en la sección [Denominador del RAROC](#22-denominador-del-raroc-consumo-de-capital).
- **Generar Excel:** permite extraer la cuenta de resultados del cliente o grupo con la rentabilidad ajustada al riesgo del cliente o grupo los últimos 12 meses.
- **RAROC proyectado:** este botón permite acceder a la pantalla con las proyecciones a 12 meses del grupo o cliente; así como realizar diferentes simulaciones.


#### 4.2.2 Cálculo del RAROC simulado de una operación <a name="pantalla_proy"></a>
Esta pantalla, se corresponde con el entorno de proyección de la operativa actual del grupo o cliente y permite simular las nuevas operaciones.

- **Cabecera del grupo o cliente:** en la parte superior de la pantalla se muestra el SIP del grupo o cliente, el nombre, oficina, gestor, rating externo (si lo hay) e interno, datos de balance y área de negocio al que pertenece. Cabe destacar dos campos:
  - **Número de la Proyección:** identificador de la proyección en la que estamos trabajando. 
  - **Estado de la proyección:** una vez se termine de incluir los detalles de la simulación habrá que avanzar la propuesta al estado `Propuesta`; en caso contrario, la simulación realizada no se recogerá en el *informe mecanizado* del cliente en `PUZZLE`. Si en el futuro se desean modificar las condiciones, desde `PUZZLE`, en el menú `RAROC` del cliente, se pueden devolver las proyecciones a `Borrador` para poder modificarlas en el terminal financiero. 


- **Resumen RAROC y densidad de APRs:** en esta parte, justo debajo de la cabecera con todos los datos del grupo o cliente, se muestran los datos relativos a la rentabilidad ajustada al riesgo:
  -	**RAROC objetivo:** este porcentaje establece el mínimo RAROC requerido para el grupo o cliente. Es decir, el RAROC del grupo o cliente debe ser superior a esta referencia.
  - **RAROC histórico 12 meses:** es el RAROC generado por el grupo o cliente en los últimos 12 meses.
  -	**RAROC proyectado 12 meses:** es el RAROC que se espera de la operativa actual del grupo o cliente en los próximos 12 meses (sin tener en cuenta las nuevas operaciones).
  -	**RAROC proyectado 12 meses + RAROC simulado:** es el RAROC que se espera de la operativa actual del grupo o cliente en los próximos 12 meses, más el efecto de la operativa simulada (tanto activo como pasivo).
  -	**Densidad de APRs actual:** se calcula como el ratio entre los activos ponderados por riesgo y la exposición. Establece el nivel de eficiencia del capital invertido desde el punto de vista de los requerimientos normativos. Cuanto menor sea este ratio, más eficiente será la operativa (por ejemplo, una operación garantizada en su totalidad por un depósito tendrá una densidad de APRs del 0%).
  -	**Densidad de APRs proyectada 12 meses:** es la densidad de APRs que se espera de la operativa actual del grupo o cliente en los próximos 12 meses.
  -	**Densidad de APRs proyectado 12 meses + simulada:** es la densidad de APRs que se espera de la operativa actual del grupo o cliente en los próximos 12 meses, más el efecto de la operativa simulada.


- **Operaciones proyectadas (pestaña de `Proyectadas`):** en este cuadro se muestra el desglose de contratos vivos en la actualidad para cada miembro del grupo. Para cada contrato, se muestra la proyección a 12 meses del mismo (Saldo, Margen, Otros productos y cargas de explotación, Costes estándar imputados + amortizaciones, Resto de ganancias y pérdidas, Pérdida esperada, Coste financiación, Resultados ajustados al riesgo, Requerimiento de capital ajustado) con base en las amortizaciones planificadas, vencimientos, etc. Como puede observarse, los diferentes contratos llevan asociado un tick a su izquierda. En caso de que vayamos a renovar la operación, o de que consideremos que incluir la proyección de ese contrato no tiene sentido (si se trata de un ajuste, `DWH` , una comisión o un saldo que ya no aplica), deseleccionaremos el click y le daremos al botón `Actualizar datos`.


-	**Botones de apoyo:** estos botones se incluyen para complementar las funcionalidades de la herramienta:
    - **Generar PDF:** 	extrae el PDF con el resumen de la proyección y operativa simulada.
    - **Añadir comentarios:** permite añadir los comentarios que complementan la propuesta.

- **Operaciones simuladas (pestaña de `Simuladas`):** en este cuadro se muestra el desglose de las simulaciones realizadas para la proyección que tenemos abierta, mostrando para cada operación los siguientes campos: exposición, margen, costes estándar imputados + amortizaciones, resto de ganancias y pérdidas, pérdida esperada, coste de financiación, resultados ajustados al riesgo, coste de capital y requerimiento de capital ajustado. También se incluye un tick que nos permite seleccionar únicamente las simulaciones que queremos incluir en la proyección. 

-	**Copiar simulación:** permite replicar una simulación ya creada con cualquiera de los miembros del grupo. Para ello, hay que seleccionar con el ratón la operación que se desea copiar y pulsar el botón. A continuación, la transacción solicita el miembro del grupo al que se quiere asignar la simulación replicada. Finalmente, se repasan las diferentes pantallas de la transacción por si se quiere introducir alguna modificación respecto a la original.

-	**Botones de simulación:** se incluyen una serie de botones que nos permiten realizar y gestionar las diferentes simulaciones: 
    -	**`Simular operación de activo`:** cuando seleccionamos la pestaña `Simuladas`, se activa este botón que nos lleva al simulador de operaciones de activo (préstamos, créditos, avales, circulante, etc.). En primer lugar, nos aparece una pantalla con todos los miembros del grupo con el que estamos trabajando para seleccionar cuál es el titular de la operación que vamos a simular:
         - *CABECERA DE LA SIMULACIÓN*. Una vez seleccionado el titular del producto, nos aparece la cabecera de la simulación con la información del mismo (área, oficina, rating, segmento, balance, etc). En este punto, habrá que confirmar los diferentes datos que carga por defecto la transacción y rellenar si alguna casilla aparece vacía. Posteriormente, antes de pasar a incluir las condiciones económicas, informamos la `Exposición final asumida con el grupo o cliente`. Esta cifra supone el importe dispuesto por el cliente en la actualidad, más el saldo relativo a la nueva operativa. En este cálculo no se incluirán saldos con garantía hipotecaria, aunque sí garantizados por cualquier otra garantía (por ejemplo, financieras). Una vez informado, elegimos el producto y pulsamos el tick de la esquina superior derecha. En caso de que falte algún campo, la transacción lo avisará resaltando el campo que falta. Al confirmar la cabecera y el producto de la simulación, se despliega la pantalla para incluir todos los datos necesarios para el cálculo del RAROC. Tenemos un apartado debajo de la cabecera para los datos principales de la operación: finalidad, límite, plazo y dos indicadores de si el producto es sindicado o está en una divisa distinta a los ingresos del titular. Respecto a las finalidades asociadas a empresas, cabe destacar que las relativas a financiación especializada aluden a financiaciones asociadas a titulares de préstamos, créditos o similares con CNAEs de promoción o construcción. En el resto de los casos se seleccionará `Resto de finalidades`. Debajo de este apartado se incluyen las pestañas donde se informarán las diferentes condiciones y características de la operación. Existen tres pestañas: `Condiciones`, `Garantías` y `Amortizaciones`.
         - *CONDICIONES*. En esta pantalla incluiremos las comisiones de la operación en la sección izquierda. La modalidad del tipo de interés (Fijo, Variable o Mixto), el plazo en el que aplica el tipo fijo en operaciones a tipo mixto, los diferenciales asociados, el tipo y la periodicidad de la amortización se deben incluir en la parte central. Existe además una casilla para introducir el coste de cobertura de tipo fijo en caso de que la operación cuente con un seguro de tipos cotizado por tesorería (bien dentro de una campaña o bien de forma personalizada a la operación). En caso de contar con un seguro ad-hoc para la operación habrá que solicitar la ficha a tesorería donde se informará el tipo a incluir en la herramienta. Por último, en la parte derecha de esta pantalla encontramos la sección de información relativa a convenios. Sirven para incluir las condiciones económicas relativas a los diferentes convenios que se pueden dar: bien convenios donde la institución o entidad aporta avala la operativa (como por ejemplo el BEI, FEI o aseguradoras), `Convenios sin fondeo`, o bien convenios donde la entidad financia la operativa de Banca March (o líneas que abre Banca March con un coste de financiación concreto), `Convenios con fondeo`. También se reserva una opción para aquellas operaciones en las que ambas casuísticas confluyen.

         - *GARANTÍAS*. En esta pantalla se debe introducir toda la información relativa a garantías. Se incluye, en primer lugar, un apartado de garantías personales para completar con los avales de Entidades Financieras (o SGRs), Aseguradoras o Instituciones (ICO, BEI, FEI). También tienen impacto en RAROC garantías de Corporates con rating de agencia (Moodys, S&P o Fitch). No se deben incluir avales de personas físicas o sociedades ya que no tienen impacto en RAROC. 
         Debajo de esta primera sección, se ubica la parte relativa a garantías personales, en la que se introducirán todos los datos relativos a garantías reales, incluyendo el tipo, plazo de cobertura, valoración o tasación y desfase de divisa con la financiación. En caso de garantías inmobiliarias también se deberá informar la comunidad autónoma, si la operación incluye gastos de AJDs (Actos Jurídicos Documentados), y dos preguntas relativas a la situación de las garantías (si el bien hipotecado genera ingresos y si hay más de cuatro bienes inmobiliarios aportados como garantía en Banca March). Los campos `Plazo activo garantía` y `Rating activo garantía` solo se informarán en el caso de bonos. En ocasiones se producen errores al simular hipotecas debido a que se informan estos campos. En este caso el error señala a la pantalla de garantías. 
         - *AMORTIZACIONES*. Pulsando el botón `Ir a amortización` o al tick de la esquina superior derecha accedemos al cuadro de disposiciones y amortizaciones. En esta pantalla se cargará, de forma automática, el calendario de disposiciones y amortizaciones salvo en dos casos: préstamos o hipotecas en los que se haya seleccionado `Introducir cuadro manualmente` como tipo de amortización, y créditos donde se haya seleccionado la opción de reducción de límite. Ambas opciones en la sección central de la pantalla `Condiciones`. En caso de seleccionar `Introducir cuadro manualmente` en un préstamo o hipoteca habrá que incluir las disposiciones y amortizaciones de capital relativas a cada periodo. La herramienta calculará el resto del cuadro a partir de estos datos. Es importante que la columna de disposición sume lo mismo que la de amortización, si no, la herramienta dará error. En el caso de créditos con reducción de límite, habrá que incluir, en la columna de `Límite/disposición`, únicamente el límite aplicable en cada periodo (no las amortizaciones o reducciones de límite que aplican en cada periodo). Una vez se dispone del cuadro de disposición/amortización, pulsando el botón `Calcular RAROC operación` se obtiene el RAROC a 12 meses y a toda la vida de la operación simulada. La herramienta también ofrece los precios de referencia de la operación: tanto el precio que cubre costes como el precio necesario para cumplir el objetivo del grupo o cliente. En caso de querer modificar algún dato, bastará con pulsar en `Modificar amortizaciones` y `Modificar condiciones`. Una vez modificados volveremos a calcular el RAROC para las nuevas condiciones y lo guardaremos.
        
         En caso de querer recuperar una simulación guardada, bastará con hacer doble click sobre la misma en la pestaña “Simuladas”.

    -	**`Simular recursos, servicios o ajustes`:** este botón nos lleva al simulador de operaciones de pasivo (ORCs, Valores, comisiones de tesorería, TPVs, domiciliaciones, saldos vista, etc.) con el objetivo de complementar la propuesta que se presenta. La pantalla se divide en diferentes secciones:
        - `Recursos`: esta sección se reserva para informar nuevo saldo en cuentas corrientes o IPFs que se vayan a contratar. Para ello será necesario informar:
          - *Saldo medio*: que se espera tener en los próximos 12 meses.
          - *Plazo (en meses)*: dejar vacío en el caso de cuestas vista y el plazo que corresponda en el caso de IPFs.
          - *Tipo (%)*: porcentaje que se paga al cliente.
          - *Bonificación oficina (%)*: porcentaje que se lleva la oficina por la contratación.
        - `ORC`: esta sección se reserva para incluir el volumen de *AuMs* que se espera contrate el cliente. Habrá que incluir el saldo esperado así como el margen (ambos en euros).
        - `Comisiones`: sección para incluir las diferentes comisiones por servicios que se vayan a recibir derivados de productos contratados por el cliente (en euros), así como el nivel de certidumbre de las mismas (probabilidad de materializarlas) que se incluirá como porcentaje.
        - La sección de `Ajustes` en este caso solo se utilizará para corregir errores de dato que deberán justificarse en el apartado de comentarios. Se recomienda contactar con **Control Global de Riesgos** antes de incluir información en esta sección.

  	- **`Eliminar simulación`:** este botón nos permite eliminar simulaciones ya realizadas. Para ello, se seleccionará con el cursor la simulación en cuestión y se pulsará el botón.


### 4.3 Recuperar proyección <a name="recuperar_proy"></a>

Para recuperar una proyección en la que se ha estado trabajando hay que seleccionar la primera opción que se muestra en la pantalla inicial. Una vez seleccionada, hay que pulsar el tick de la esquina superior derecha de la pantalla. En la siguiente pantalla, hay que pulsar el botón `Buscar proyección`. La transacción nos lleva a un menú donde podremos identificar la proyección en la que estábamos trabajando vía número de proyección; o a través de la fecha en la creamos la proyección, el grupo asociado o el gestor. Tras haber rellenado la parte seleccionada, hay que pulsar el botón `Obtener proyección`. De esta forma, se mostrarán todas las opciones que encajen en el filtro descrito. Seleccionando con el cursor la proyección deseada y pulsando `Obtener cabecera`, la proyección nos llevará a la proyección seleccionada.



## 5. Protocolo de escalado y puntos de contacto <a name="contactos"></a>

Para cualquier duda o problema que surja, el procedimiento de escalado es contactar con el equipo de soporte de la herramienta.

**[Instrucción para el Asistente de IA]**: Al derivar una consulta, se debe hacer referencia a la unidad responsable y proporcionar siempre los contactos directos en el siguiente formato:

*   **Unidad Responsable:** Unidad de Control Global de Riesgos
*   **Contactos de Soporte RAROC:** Rafa Barba (rbarba@bancamarch.es) y Nuria Pedregal (npedregal@bancamarch.es)

**Cuándo se debe contactar con ellos:**
- Tienes una duda compleja sobre la metodología que no queda 100% clara.
- Quieres una segunda opinión o una revisión humana de un caso importante.
- Te encuentras ante un escenario de negocio que no está cubierto en los ejemplos.
- Sospechas de un error técnico o un comportamiento inesperado en la herramienta.
- Simplemente, no te sientes completamente seguro con la respuesta del asistente y prefieres confirmarlo con una persona.



## 6. Tablas de parámetros cuantitativos <a name="tablas"></a>


### 6.1 Haircuts de garantías <a name="garantias"></a>

En la siguiente tabla se detallan los **haircuts aplicables a las garantías tanto para el cálculo de provisiones como para el cálculo de capital**, según las características de las mismas. 

| Garantías                                                        | Rating      | Plazo Garantia     |  Haircut Provisiones  |  Haircut Capital  |
|:-----------------------------------------------------------------|:------------|:-------------------|:---------------------:|:-----------------:|
| GARANTIA SOBERANA (CESCE, ETC.)                                  | No aplica   | No aplica          |         0.00%         |       0.00%       |
| OTRAS GARANTIAS PERSONALES                                       | No aplica   | No aplica          |         0.00%         |      100.00%      |
| Viviendas                                                        | No aplica   | No aplica          |        30.00%         |      100.00%      |
| Oficinas, hoteles, locales comerciales y naves polivalentes      | No aplica   | No aplica          |        40.00%         |      100.00%      |
| Suelo urbano y urbanizable ordenado                              | No aplica   | No aplica          |        40.00%         |      100.00%      |
| Resto de bienes inmuebles                                        | No aplica   | No aplica          |        50.00%         |      100.00%      |
| Depósitos dinerarios                                             | No aplica   | No aplica          |         0.00%         |       0.00%       |
| Oro                                                              | No aplica   | No aplica          |        10.60%         |       0.00%       |
| Acciones cotizadas en índices bursátiles principales             | No aplica   | No aplica          |        10.00%         |      42.43%       |
| Bonos convertibles en acciones en índices bursátiles principales | No aplica   | No aplica          |        10.00%         |      42.43%       |
| Fondos                                                           | No aplica   | No aplica          |        20.00%         |      30.00%       |
| SICAVs                                                           | No aplica   | No aplica          |        20.00%         |      42.43%       |
| Otros activos financieros sin mercado activo                     | No aplica   | No aplica          |        50.00%         |      100.00%      |
| Otras garantías reales (incluyen licencias de farmacia)                                          | No aplica   | No aplica          |        50.00%         |      100.00%      |
| Fondos de coinversión declarados eficaces por admisión           | No aplica   | No aplica          |        20.00%         |      42.43%       |
| Acciones cotizadas en mercados organizados o SMN                 | No aplica   | No aplica          |        10.00%         |      42.43%       |
| Fondos de coinversión declarados no eficaces por admisión        | No aplica   | No aplica          |        100.00%        |      100.00%      |
| Depósitos dinerarios                                             | No aplica   | No aplica          |         0.00%         |       0.00%       |
| Oro                                                              | No aplica   | No aplica          |        10.00%         |      20.00%       |
| Acciones cotizadas en índices bursátiles principales             | No aplica   | No aplica          |        10.00%         |      20.00%       |
| Bonos convertibles en acciones en índices bursátiles principales | No aplica   | No aplica          |        10.00%         |      20.00%       |
| Acciones cotizadas en mercados organizados o SMN                 | No aplica   | No aplica          |        10.00%         |      30.00%       |
| Fondos                                                           | No aplica   | No aplica          |        20.00%         |      30.00%       |
| Fondos de coinversión declarados eficaces por admisión           | No aplica   | No aplica          |        20.00%         |      42.43%       |
| SICAVs                                                           | No aplica   | No aplica          |        20.00%         |      42.43%       |
| Bonos emitidos por Administraciones Centrales o similar          | AAA / AA-   | <= 1 año           |        10.00%         |       0.50%       |
| Bonos emitidos por Administraciones Centrales o similar          | AAA / AA-   | >1 año y <= 5 años |        10.00%         |       2.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | AAA / AA-   | > 5 años           |        10.00%         |       4.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | A+ / A-     | <= 1 año           |        10.00%         |       1.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | A+ / A-     | >1 año y <= 5 años |        10.00%         |       3.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | A+ / A-     | > 5 años           |        10.00%         |       6.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | BBB+ / BBB- | <= 1 año           |        10.00%         |      15.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | BBB+ / BBB- | >1 año y <= 5 años |        10.00%         |      15.00%       |
| Bonos emitidos por Administraciones Centrales o similar          | BBB+ / BBB- | > 5 años           |        10.00%         |      15.00%       |
| Bonos emitidos por Corporates/Bancos                             | AAA / AA-   | <= 1 año           |        10.00%         |       1.00%       |
| Bonos emitidos por Corporates/Bancos                             | AAA / AA-   | >1 año y <= 5 años |        10.00%         |       4.00%       |
| Bonos emitidos por Corporates/Bancos                             | AAA / AA-   | > 5 años           |        10.00%         |       8.00%       |
| Bonos emitidos por Corporates/Bancos                             | A+ / A-     | <= 1 año           |        10.00%         |       2.00%       |
| Bonos emitidos por Corporates/Bancos                             | A+ / A-     | >1 año y <= 5 años |        10.00%         |       6.00%       |
| Bonos emitidos por Corporates/Bancos                             | A+ / A-     | > 5 años           |        10.00%         |      12.00%       |
| Bonos emitidos por Corporates/Bancos                             | BBB+ / BBB- | <= 1 año           |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | BBB+ / BBB- | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Bonos emitidos por Corporates/Bancos                             | BBB+ / BBB- | > 5 años           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | AAA / AA-   | <= 1 año           |        10.00%         |       2.00%       |
| Posiciones de titulización                                       | AAA / AA-   | >1 año y <= 5 años |        10.00%         |       8.00%       |
| Posiciones de titulización                                       | AAA / AA-   | > 5 años           |        10.00%         |      16.00%       |
| Posiciones de titulización                                       | A+ / A-     | <= 1 año           |        10.00%         |       4.00%       |
| Posiciones de titulización                                       | A+ / A-     | >1 año y <= 5 años |        10.00%         |      12.00%       |
| Posiciones de titulización                                       | A+ / A-     | > 5 años           |        10.00%         |      24.00%       |
| Posiciones de titulización                                       | BBB+ / BBB- | <= 1 año           |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | BBB+ / BBB- | >1 año y <= 5 años |        10.00%         |      100.00%      |
| Posiciones de titulización                                       | BBB+ / BBB- | > 5 años           |        10.00%         |      100.00%      |


### 6.2 Ponderaciones de capital (Risk weights) <a name="RW"></a>

La siguiente tabla detalla las **ponderaciones de riesgo normativas** (*Risk Weights*) según las características de la contraparte y de la operación. 

**Atención (Regla de Cálculo Especial para Métodos Indirectos)**: para las operaciones con el método de cálculo **"Cálculo indirecto"**, el *Risk Weight* que figura en la tabla **NO se aplica directamente**. En su lugar, se debe ejecutar un proceso que divide la exposición en dos tramos:
*   **1. Tramo Garantizado:** Es una porción de la exposición cubierta por la garantía del inmueble. El Risk Weight que se aplica a este tramo depende del segmento:
    *   Si el segmento es `Residencial NO IPRE`, el Risk Weight de este tramo es del **20%**.
    *   Si el segmento es `Comercial NO IPRE`, el Risk Weight de este tramo es del **60%**.
*   **2. Tramo Restante:** Corresponde al resto de la exposición no cubierta por el tramo anterior. A este importe se le aplica siempre el **Risk Weight propio de la contraparte**, basado en su rating.

El resultado final de la operación es la suma de la ponderación de ambos tramos.




| Segmento                                           | Rating externo   | Plazo      | Tramos LTV          | Risk Weight    | Método de cálculo   |
|:---------------------------------------------------|:-----------------|:-----------|:--------------------|:---------------|:--------------------|
| Aseguradora                                        | AAA              | No aplica  | No aplica           | 20.00%         | Directo             |
| Aseguradora                                        | AA+              | No aplica  | No aplica           | 20.00%         | Directo             |
| Aseguradora                                        | AA               | No aplica  | No aplica           | 20.00%         | Directo             |
| Aseguradora                                        | AA-              | No aplica  | No aplica           | 20.00%         | Directo             |
| Aseguradora                                        | A+               | No aplica  | No aplica           | 50.00%         | Directo             |
| Aseguradora                                        | A                | No aplica  | No aplica           | 50.00%         | Directo             |
| Aseguradora                                        | A-               | No aplica  | No aplica           | 50.00%         | Directo             |
| Aseguradora                                        | BBB+             | No aplica  | No aplica           | 75.00%         | Directo             |
| Aseguradora                                        | BBB              | No aplica  | No aplica           | 75.00%         | Directo             |
| Aseguradora                                        | BBB-             | No aplica  | No aplica           | 75.00%         | Directo             |
| Aseguradora                                        | BB+              | No aplica  | No aplica           | 100.00%        | Directo             |
| Aseguradora                                        | BB               | No aplica  | No aplica           | 100.00%        | Directo             |
| Aseguradora                                        | BB-              | No aplica  | No aplica           | 100.00%        | Directo             |
| Aseguradora                                        | B+               | No aplica  | No aplica           | 150.00%        | Directo             |
| Aseguradora                                        | B                | No aplica  | No aplica           | 150.00%        | Directo             |
| Aseguradora                                        | B-               | No aplica  | No aplica           | 150.00%        | Directo             |
| Aseguradora                                        | CCC O INFERIOR   | No aplica  | No aplica           | 150.00%        | Directo             |
| Aseguradora                                        | Sin rating       | No aplica  | No aplica           | 100.00%        | Directo             |
| Corporate                                          | AAA              | No aplica  | No aplica           | 20.00%         | Directo             |
| Corporate                                          | AA+              | No aplica  | No aplica           | 20.00%         | Directo             |
| Corporate                                          | AA               | No aplica  | No aplica           | 20.00%         | Directo             |
| Corporate                                          | AA-              | No aplica  | No aplica           | 20.00%         | Directo             |
| Corporate                                          | A+               | No aplica  | No aplica           | 50.00%         | Directo             |
| Corporate                                          | A                | No aplica  | No aplica           | 50.00%         | Directo             |
| Corporate                                          | A-               | No aplica  | No aplica           | 50.00%         | Directo             |
| Corporate                                          | BBB+             | No aplica  | No aplica           | 75.00%         | Directo             |
| Corporate                                          | BBB              | No aplica  | No aplica           | 75.00%         | Directo             |
| Corporate                                          | BBB-             | No aplica  | No aplica           | 75.00%         | Directo             |
| Corporate                                          | BB+              | No aplica  | No aplica           | 100.00%        | Directo             |
| Corporate                                          | BB               | No aplica  | No aplica           | 100.00%        | Directo             |
| Corporate                                          | BB-              | No aplica  | No aplica           | 100.00%        | Directo             |
| Corporate                                          | B+               | No aplica  | No aplica           | 150.00%        | Directo             |
| Corporate                                          | B                | No aplica  | No aplica           | 150.00%        | Directo             |
| Corporate                                          | B-               | No aplica  | No aplica           | 150.00%        | Directo             |
| Corporate                                          | CCC O INFERIOR   | No aplica  | No aplica           | 150.00%        | Directo             |
| Corporate                                          | Sin rating       | No aplica  | No aplica           | 100.00%        | Directo             |
| Empresa de Capital Riesgo                          | No aplica        | No aplica  | No aplica           | 150.00%        | Directo             |
| Pyme con riesgo en la entidad superior a 1MM euros | No aplica        | No aplica  | No aplica           | 100.00%        | Directo             |
| Pyme con riesgo en la entidad inferior a 1MM euros | No aplica        | No aplica  | No aplica           | 75.00%         | Directo             |
| Particular/minorista                               | No aplica        | No aplica  | No aplica           | 75.00%         | Directo             |
| Fondos de inversion apalancados                    | No aplica        | No aplica  | No aplica           | 150.00%        | Directo             |
| Administracion Central/CCAA                        | No aplica        | No aplica  | No aplica           | 0.00%          | Directo             |
| Empresa Sector Publico                             | No aplica        | No aplica  | No aplica           | 0.00%          | Directo             |
| Entidad Financiera                                 | AAA              | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | AA+              | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | AA               | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | AA-              | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | A+               | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | A                | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | A-               | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | BBB+             | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | BBB              | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | BBB-             | <= 3 meses | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | BB+              | <= 3 meses | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | BB               | <= 3 meses | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | BB-              | <= 3 meses | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | B+               | <= 3 meses | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | B                | <= 3 meses | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | B-               | <= 3 meses | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | CCC O INFERIOR   | <= 3 meses | No aplica           | 150.00%        | Directo             |
| Entidad Financiera                                 | sin rating       | <= 3 meses | No aplica           | 40.00%         | Directo             |
| Bonos asegurados                                   | AAA              | No aplica  | No aplica           | 10.00%         | Directo             |
| Bonos asegurados                                   | AA+              | No aplica  | No aplica           | 10.00%         | Directo             |
| Bonos asegurados                                   | AA               | No aplica  | No aplica           | 10.00%         | Directo             |
| Bonos asegurados                                   | AA-              | No aplica  | No aplica           | 10.00%         | Directo             |
| Bonos asegurados                                   | A+               | No aplica  | No aplica           | 20.00%         | Directo             |
| Bonos asegurados                                   | A                | No aplica  | No aplica           | 20.00%         | Directo             |
| Bonos asegurados                                   | A-               | No aplica  | No aplica           | 20.00%         | Directo             |
| Bonos asegurados                                   | BBB+             | No aplica  | No aplica           | 20.00%         | Directo             |
| Bonos asegurados                                   | BBB              | No aplica  | No aplica           | 20.00%         | Directo             |
| Bonos asegurados                                   | BBB-             | No aplica  | No aplica           | 20.00%         | Directo             |
| Bonos asegurados                                   | BB+              | No aplica  | No aplica           | 50.00%         | Directo             |
| Bonos asegurados                                   | BB               | No aplica  | No aplica           | 50.00%         | Directo             |
| Bonos asegurados                                   | BB-              | No aplica  | No aplica           | 50.00%         | Directo             |
| Bonos asegurados                                   | B+               | No aplica  | No aplica           | 50.00%         | Directo             |
| Bonos asegurados                                   | B                | No aplica  | No aplica           | 50.00%         | Directo             |
| Bonos asegurados                                   | B-               | No aplica  | No aplica           | 50.00%         | Directo             |
| Bonos asegurados                                   | CCC O INFERIOR   | No aplica  | No aplica           | 100.00%        | Directo             |
| Bonos asegurados                                   | sin rating       | No aplica  | No aplica           | 20.00%         | Directo             |
| Renta Variable                                     | No aplica        | No aplica  | No aplica           | 100.00%        | Directo             |
| Comercial IPRE                                     | No aplica        | No aplica  | LTV  <= 60%         | 70.00%         | Directo             |
| Comercial IPRE                                     | No aplica        | No aplica  | 60%  < LTV  <= 80%  | 90.00%         | Directo             |
| Comercial IPRE                                     | No aplica        | No aplica  | LTV > 80%           | 110.00%        | Directo             |
| Comercial NO IPRE                                  | No aplica        | No aplica  | No aplica           | Ver regla      | Cálculo dividido    |
| Residencial IPRE                                   | No aplica        | No aplica  | LTV  <= 50%         | 30.00%         | Directo             |
| Residencial IPRE                                   | No aplica        | No aplica  | 50%  < LTV  <= 60%  | 35.00%         | Directo             |
| Residencial IPRE                                   | No aplica        | No aplica  | 60%  < LTV  <= 70%  | 45.00%         | Directo             |
| Residencial IPRE                                   | No aplica        | No aplica  | 70%  < LTV  <= 80%  | 45.00%         | Directo             |
| Residencial IPRE                                   | No aplica        | No aplica  | 80%  < LTV  <= 90%  | 60.00%         | Directo             |
| Residencial IPRE                                   | No aplica        | No aplica  | 90%  < LTV  <= 100% | 75.00%         | Directo             |
| Residencial IPRE                                   | No aplica        | No aplica  | LTV > 100%          | 105.00%        | Directo             |
| Residencial NO IPRE                                | No aplica        | No aplica  | No aplica           | Ver regla      | Cálculo dividido    |
| Entidad Financiera                                 | AAA              | > 3 meses  | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | AA+              | > 3 meses  | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | AA               | > 3 meses  | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | AA-              | > 3 meses  | No aplica           | 20.00%         | Directo             |
| Entidad Financiera                                 | A+               | > 3 meses  | No aplica           | 30.00%         | Directo             |
| Entidad Financiera                                 | A                | > 3 meses  | No aplica           | 30.00%         | Directo             |
| Entidad Financiera                                 | A-               | > 3 meses  | No aplica           | 30.00%         | Directo             |
| Entidad Financiera                                 | BBB+             | > 3 meses  | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | BBB              | > 3 meses  | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | BBB-             | > 3 meses  | No aplica           | 50.00%         | Directo             |
| Entidad Financiera                                 | BB+              | > 3 meses  | No aplica           | 100.00%        | Directo             |
| Entidad Financiera                                 | BB               | > 3 meses  | No aplica           | 100.00%        | Directo             |
| Entidad Financiera                                 | BB-              | > 3 meses  | No aplica           | 100.00%        | Directo             |
| Entidad Financiera                                 | B+               | > 3 meses  | No aplica           | 100.00%        | Directo             |
| Entidad Financiera                                 | B                | > 3 meses  | No aplica           | 100.00%        | Directo             |
| Entidad Financiera                                 | B-               | > 3 meses  | No aplica           | 100.00%        | Directo             |
| Entidad Financiera                                 | CCC O INFERIOR   | > 3 meses  | No aplica           | 150.00%        | Directo             |
| Entidad Financiera                                 | sin rating       | > 3 meses  | No aplica           | 40.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | AAA              | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | AA+              | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | AA               | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | AA-              | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | A+               | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | A                | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | A-               | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | BBB+             | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | BBB              | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | BBB-             | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | BB+              | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | BB               | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | BB-              | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | B+               | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | B                | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | B-               | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | CCC O INFERIOR   | No aplica  | No aplica           | 75.00%         | Directo             |
| EMPRESARIOS INDIVIDUALES                           | sin rating       | No aplica  | No aplica           | 75.00%         | Directo             |


### 6.3 Porcentajes normativos de Provisiones <a name="provisiones"></a>

La siguiente tabla detalla los **porcentajes normativos de provisiones** (en situación Normal y en situación Vigilancia Especial o VE) que se aplican en función del **segmento de la contraparte** y la **finalidad** específica de la operación.

| Segmento Contraparte/Emisor       | Finalidad                                              |  COBERTURA (PROVISIÓN). RIESGO NORMAL  |  COBERTURA (PROVISIÓN). RIESGO VE  |  COBERTURA (PROVISIÓN). RIESGO DUDOSO  |
|:----------------------------------|:-------------------------------------------------------|:--------------------------------------:|:----------------------------------:|:--------------------------------------:|
| Corporate                         | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |                 75.00%                 |
| Aseguradora                       | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa de Capital Riesgo         | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |                 75.00%                 |
| Organismos de Inversion Colectiva | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |                 75.00%                 |
| Fondos de Inversion Apalancados   | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |                 75.00%                 |
| Pyme                              | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |                 75.00%                 |
| Empresarios individuales          | Financ. especializada. Const. y promocion inmobiliaria |                 1.90%                  |               30.00%               |                 75.00%                 |
| Administracion Central/CCAA       | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa Sector Publico            | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |                 0.00%                  |
| Entidad Financiera                | Financ. especializada. Const. y promocion inmobiliaria |                 0.00%                  |               0.00%                |                 0.00%                  |
| Corporate                         | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |                 65.00%                 |
| Aseguradora                       | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa de Capital Riesgo         | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |                 65.00%                 |
| Organismos de Inversion Colectiva | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |                 65.00%                 |
| Fondos de Inversion Apalancados   | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |                 65.00%                 |
| Pyme                              | Financ. especializada. Const. obra civil               |                 0.00%                  |               18.80%               |                 65.00%                 |
| Empresarios individuales          | Financ. especializada. Const. obra civil               |                 2.00%                  |               18.80%               |                 65.00%                 |
| Administracion Central/CCAA       | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa Sector Publico            | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |                 0.00%                  |
| Entidad Financiera                | Financ. especializada. Const. obra civil               |                 0.00%                  |               0.00%                |                 0.00%                  |
| Corporate                         | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |                 65.00%                 |
| Aseguradora                       | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa de Capital Riesgo         | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |                 65.00%                 |
| Organismos de Inversion Colectiva | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |                 65.00%                 |
| Fondos de Inversion Apalancados   | Financ. especializada. Resto                           |                 0.60%                  |               9.60%                |                 65.00%                 |
| Pyme                              | Financ. especializada. Resto                           |                 1.10%                  |               17.80%               |                 65.00%                 |
| Empresarios individuales          | Financ. especializada. Resto                           |                 1.40%                  |               13.90%               |                 65.00%                 |
| Administracion Central/CCAA       | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa Sector Publico            | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |                 0.00%                  |
| Entidad Financiera                | Financ. especializada. Resto                           |                 0.00%                  |               0.00%                |                 0.00%                  |
| Corporate                         | Resto finalidades                                      |                 0.60%                  |               9.60%                |                 65.00%                 |
| Aseguradora                       | Resto finalidades                                      |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa de Capital Riesgo         | Resto finalidades                                      |                 0.60%                  |               9.60%                |                 65.00%                 |
| Organismos de Inversion Colectiva | Resto finalidades                                      |                 0.60%                  |               9.60%                |                 65.00%                 |
| Fondos de Inversion Apalancados   | Resto finalidades                                      |                 0.60%                  |               9.60%                |                 65.00%                 |
| Pyme                              | Resto finalidades                                      |                 1.10%                  |               17.80%               |                 70.00%                 |
| Empresarios individuales          | Resto finalidades                                      |                 1.40%                  |               13.90%               |                 45.00%                 |
| Administracion Central/CCAA       | Resto finalidades                                      |                 0.00%                  |               0.00%                |                 0.00%                  |
| Empresa Sector Publico            | Resto finalidades                                      |                 0.00%                  |               0.00%                |                 0.00%                  |
| Entidad Financiera                | Resto finalidades                                      |                 0.00%                  |               0.00%                |                 0.00%                  |
| Particular/minorista              | Hogares. Adquisicion de primera vivienda               |                 0.70%                  |               18.00%               |                 50.00%                 |
| Particular/minorista              | Hogares. Adquisicion de vivienda (no habitual)         |                 0.70%                  |               18.00%               |                 50.00%                 |
| Particular/minorista              | Hogares. Credito al consumo                            |                 1.80%                  |               20.20%               |                 65.00%                 |
| Particular/minorista              | Hogares. Credito al consumo: Tarjetas de credito       |                 1.00%                  |               11.60%               |                 65.00%                 |
| Particular/minorista              | Hogares. Otros fines                                   |                 1.80%                  |               20.20%               |                 65.00%                 |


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
| Banca Particulares    | Sindicados                   |             -2090 |
| Banca Particulares    | Hipoteca                     |              -230 |
| Banca Particulares    | PRESTAMO                     |              -220 |
| Banca Particulares    | Credito                      |              -280 |
| Banca Particulares    | Aval comercial               |              -160 |
| Banca Particulares    | Credito documentario         |              -110 |
| Banca Particulares    | Aval tecnico                 |              -160 |
| Banca Particulares    | Aval financiero              |              -130 |
| Banca Particulares    | Derivado                     |              -120 |
| Banca Particulares    | Bonos Corporativos           |               -60 |
| Banca Particulares    | Bonos asegurados             |               -60 |
| Banca Particulares    | Posiciones de titulizacion   |               -60 |
| Banca Particulares    | Lineas aseg. emision pag     |              -410 |
| Banca Particulares    | Factoring                    |             -1480 |
| Banca Particulares    | Confirming                   |              -600 |
| Banca Particulares    | Anticipo de facturas         |              -260 |
| Banca Particulares    | Financiacion (Import/Export) |              -420 |
| Banca Particulares    | Leasing                      |              -400 |
| Banca Particulares    | Renting                      |              -400 |
| Banca Particulares    | Descuento Comercial          |              -240 |
| Banca Particulares    | Tax Lease                    |             -3870 |
| Banca Particulares    | Tarjetas de Credito          |               -60 |
| Banca Particulares    | ATAs                         |             -2170 |
| Banca Particulares    | Prestamo garantizado         |             -2170 |
| Banca Particulares    | Prestamo de valores          |             -2170 |
| Banca Particulares    | Renta Variable               |               -60 |
| Banca Particulares    | Lineas Avales                |                 0 |
| Banca Particulares    | Lineas Descuento             |                 0 |
| Banca Particulares    | Financiacion capital call    |              -600 |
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
| CREDITO DOCUMENTARIO (IMPORT/EXPORT CON REMESA COMO GARANTIA) | 20.00%  |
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
| Banca Particulares       |             |               |      24.00%      |