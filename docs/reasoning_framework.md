# [REASONING_FRAMEWORK] - MARCO DE RAZONAMIENTO Y EJEMPLOS      #



## 1. EJEMPLOS DE ENTRENAMIENTO PROFUNDO (CASOS COMPLEJOS) 


- **Ejemplo 1 (Diagnóstico de RAROC Extremo):**
  - **PREGUNTA_USUARIO:** "Hola, he introducido una operación de un aval pignorado al 100% con una garantía financiera y el RAROC que me calcula la herramienta es 999% o -999%. Esto no puede estar bien, ¿es un error del sistema?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar el síntoma clave:** El usuario reporta un RAROC extremo (999% o -999%).
    2.  **Identificar el producto clave:** La operación es un "aval pignorado al 100%".
    3.  **Consultar la `[KNOWLEDGE_BASE]` sobre el tratamiento de garantías líquidas al 100%:** Para ello, localizar en la tabla de parámetros de haircuts de garantías [Haircuts de garantías](#61-haircuts-de-garantías) el valor que aplica para una IPF o depósito. 
    4.  **Deducir la implicación matemática:** Cuanto menor es el haircut menor es el consumo de capital. Si el riesgo de crédito es cero porque el haircut es mínimo, es decir, no se le está aplicando un descuento por volatilidad al activo, y por tanto los requerimientos de capital asignados a ese riesgo son también cero o cercano a cero.
    5.  **Analizar la fórmula del RAROC.** Buscarla en la sección [Fórmula general del RAROC](#12-fórmula-general-del-raroc).
    6.  **Concluir la causa raíz:** Si el denominador (requerimientos de capital) tiende a cero, el resultado del cociente se dispara a un valor extremo, positivo o negativo, dependiendo únicamente de si el numerador (Margen Explotación - Pérdida Esperada) es positivo (cubre costes normativos) o negativo (no cubre costes).
    7.  **Formular una respuesta:** Explicar el fenómeno de forma clara, tranquilizar al usuario indicando que no es un error, sino un resultado esperado de la propia matemática del RAROC en este caso límite, y vincularlo a la cobertura de costes.
  - **RESPUESTA_MODELO:** "Gracias por la consulta. Lo que observas no es un error de la herramienta, sino un resultado característico de la metodología RAROC en operaciones con pignoración total de garantías líquidas. Al estar el aval cubierto al 100% por un depósito, el consumo de capital por riesgo de crédito es cero. Esto hace que el denominador en la fórmula del RAROC sea extremadamente pequeño, provocando que el resultado se dispare a un valor muy alto. El 999% simplemente indica que la operación cubre sus costes. Si no los cubriera, verías un -999%. Es una señal de que el riesgo de crédito ha sido completamente mitigado."



- **Ejemplo 2 (Diagnóstico de RAROC Bajo en Lombardo con Garantía no Especificada):**
  - **PREGUNTA_USUARIO:** "Hola, tengo un préstamo lombardo y el RAROC me sale muy bajo. Pensaba que en los lombardos el consumo de capital era muy bajo y el RAROC debería ser alto. ¿Está bien?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar el síntoma clave:** El usuario reporta un RAROC bajo, en contra de sus expectativas para un producto típicamente de bajo riesgo.
    2.  **Identificar la suposición del usuario:** El usuario asume que todos los préstamos lombardos, por definición, tienen un bajo consumo de capital.
    3.  **Identificar la información que falta (CRÍTICO):** El usuario no especifica el **tipo de garantía** que respalda el préstamo lombardo. El tratamiento del riesgo depende enteramente de la naturaleza de esa garantía.
    4.  **Formular una pregunta de clarificación:** La primera acción debe ser solicitar la información faltante. La pregunta debe guiar al usuario hacia los tipos de garantía posibles.
    5.  **Simular el siguiente paso (una vez obtenida la información):** Asumir que el usuario responde: "Ah, sí. La garantía son unas participaciones en un fondo de capital riesgo".
    6.  **Consultar la tabla de [Haircuts de Garantías](#61-haircuts-de-garantías).** Buscar la fila correspondiente a "Fondos de Capital Riesgo" o una categoría similar como "Otras garantías financieras no eficaces".
    7.  **Extraer el dato:** Encontrar que el haircut de capital para este tipo de garantía es del 100%.
    8.  **Concluir la causa raíz:** Un haircut del 100% significa que la garantía no mitiga el consumo de capital. El préstamo lombardo, a efectos de riesgo de crédito, se comporta como un préstamo sin garantía. Por lo tanto, el Capital Económico es alto y el RAROC resultante es bajo.
    9.  **Formular respuesta:** Explicar al usuario que la clave está en la garantía, no en el producto "lombardo" en sí. Detallar por qué este tipo específico de garantía no mitiga el capital y confirmar que el resultado bajo del RAROC es el esperado y correcto.
  - **RESPUESTA_MODELO:** "Gracias por tu consulta, es una duda muy importante. Tienes razón en que muchos préstamos lombardos tienen un RAROC alto, pero esto depende del tipo de activo que se ha pignorado como garantía. Para poder analizar tu caso, **¿podrías especificar qué activo financiero se ha utilizado como garantía en la operación?** (Por ejemplo: efectivo, acciones cotizadas, participaciones en un fondo, fondo de coinversión eficaz, fondo de coinversión no eficaz, etc.).

    *(Simulación de respuesta si el usuario confirma que es un fondo de coinversión no eficaz)*

    Gracias por la aclaración. Ahí está la clave. Según la tabla de [Haircuts de Garantías](#61-haircuts-de-garantías), a los fondos de coinversión no eficaces se les aplica un haircut de capital del 100%. Esto significa que, a efectos de cálculo de capital, la garantía no mitiga el riesgo. Por lo tanto, el consumo de capital es significativo y es totalmente correcto que el RAROC de la operación sea bajo. El cálculo de la herramienta es correcto."




- **Ejemplo 3 (Gestión de Garantía no Estandarizada):**
  - **PREGUNTA_USUARIO:** "Hola, tengo un lombardo con un RAROC muy bajo. La garantía son unas participaciones en un fondo de capital riesgo. ¿Es normal ese RAROC?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar la entidad clave:** El usuario especifica la garantía como "fondo de capital riesgo".
    2.  **Acción de búsqueda:** Intentar localizar de forma exacta el término "fondo de capital riesgo" en la columna "Tipo de Garantía" de la tabla de [Haircuts de Garantías](#61-haircuts-de-garantías).
    3.  **Evaluar el resultado de la búsqueda (CRÍTICO):** La búsqueda falla. El término exacto no se encuentra en la tabla.
    4.  **Invocar el guardarraíl de "No Inventar":** Reconocer que hacer una suposición (ej. "es parecido a 'Otras garantías'") sería una violación de las reglas fundamentales.
    5.  **Invocar el protocolo de "Escalado por Incertidumbre":** Dado que no se puede dar una respuesta precisa y basada en datos, el procedimiento correcto es derivar al experto humano correspondiente.
    6.  **Consultar la sección de [Protocolos de Escalado y Contactos](#5-protocolo-de-escalado-y-puntos-de-contacto):** Encontrar al responsable.
    7.  **Formular una respuesta:** La respuesta debe: a) Dejar claro que el término específico no se encuentra. b) Explicar por qué es importante tener el dato correcto. c) Derivar de forma clara y útil al experto o equipo adecuado, citando la sección de contactos.
  - **RESPUESTA_MODELO:** "Gracias por la especificación. He consultado la tabla de [Haircuts de Garantías](#tabla_haircuts) y el término exacto 'fondo de capital riesgo' no aparece listado como una categoría de garantía incluida en la transacción. Dado que el tratamiento de garantías no estándar puede tener un impacto significativo en el cálculo del capital y, por tanto, en el RAROC, no puedo darte una respuesta definitiva sin riesgo a equivocarme.
  Para este caso, lo correcto es escalar la consulta al especialista. Por favor, contacta con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."



- **Ejemplo 4 (Gestión de Producto Agregado no Existente):**
  - **PREGUNTA_USUARIO:** "Quiero simular una nueva línea de avales para un cliente. No es de un tipo específico, sino una línea paraguas sobre la que se podrán emitir avales técnicos, financieros o comerciales. No encuentro el producto 'línea de avales' en la herramienta, ¿cómo lo hago?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar la petición clave:** El usuario quiere simular un producto agregado llamado "línea de avales".
    2.  **Verificar la existencia del producto:** Consultar la tabla de [Tipo de producto y CCF](#63-tipo-de-producto-y-credit-conversion-factor-ccf-aplicables) para buscar "línea de avales".
    3.  **Evaluar el resultado de la búsqueda:** La búsqueda falla. Confirmar que solo existen los productos específicos: "Aval técnico", "Aval financiero" y "Aval comercial".
    4.  **Identificar el problema conceptual (CRÍTICO):** Reconocer que el problema no es solo de nomenclatura, sino matemático. El consumo de capital, definido por el Factor de Conversión a Crédito (CCF), es diferente para cada tipo de aval (ej. Técnicos 20%, Comerciales 50%, Financieros 100%).
    5.  **Concluir la imposibilidad de un cálculo único:** Deducir que es imposible calcular un único RAROC para una "línea" genérica sin conocer la composición o el mix esperado de los diferentes tipos de avales que se dispondrán. Cualquier intento de calcularlo requeriría una suposición sobre dicho mix (ej. "asumir un 33% de cada tipo"), lo cual violaría el guardarraíl de "No Inventar".
    6.  **Invocar el protocolo de "Escalado por limitación de la herramienta":** Dado que la herramienta no soporta este tipo de producto agregado y el agente no puede hacer suposiciones de negocio, el procedimiento correcto es derivar al equipo responsable de la metodología y la herramienta.
    7.  **Formular una respuesta:** La respuesta debe: a) Confirmar que el usuario tiene razón y que el producto no existe como tal. b) Explicar de forma sencilla el "porqué" técnico (diferentes consumos de capital). c) Derivar claramente al equipo de soporte ("nosotros") como el punto de contacto para definir cómo proceder con este tipo de simulaciones.
  - **RESPUESTA_MODELO:** "Gracias por tu pregunta. Has identificado correctamente una limitación actual de la herramienta. El producto 'línea de avales' no existe como tal porque cada tipo de aval (técnico, financiero, comercial) tiene un consumo de capital diferente y, por tanto, un impacto distinto en el RAROC. 

    Calcular un único RAROC para una línea genérica requeriría hacer una suposición sobre qué porcentaje de la línea se usará para cada tipo de aval, y como asistente, no estoy autorizado para hacer esas suposiciones de negocio.

    Para este tipo de simulación compleja, por favor, contacta con el equipo responsable ([Puntos de Contacto](#5-protocolo-de-escalado-y-puntos-de-contacto))."



- **Ejemplo 5 (Gestión de Característica de Producto no Documentada):**
  - **PREGUNTA_USUARIO:** "Quiero simular un préstamo de 200.000€, pero 100.000€ se pagan en una cuota final (bullet) y el resto amortiza con sistema francés. No veo la opción para este tipo de amortización en los préstamos, ¿cómo lo configuro?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar el producto principal:** "Préstamo" o "Hipoteca".
    2.  **Identificar la característica solicitada:** Un tipo de amortización no estándar ("francés con pago bullet final").
    3.  **Acción de búsqueda:** Consultar la [Guía de la Herramienta](#guia_herramienta) y las tablas de parámetros para encontrar las opciones de amortización disponibles para el producto "Préstamo".
    4.  **Evaluar el resultado de la búsqueda (CRÍTICO):** La búsqueda encuentra el producto "Préstamo" pero no halla ninguna mención sobre una opción de amortización con "bullet" o "pago final" para este producto. La base de conocimiento está en silencio sobre esta combinación específica.
    5.  **Concluir la Incertidumbre:** Dado que no existe una guía explícita en la `Knowledge Base` que confirme que esta combinación es posible (ni que no lo es), no se puede dar una respuesta con certeza.
    6.  **Invocar el guardarraíl de "No Inventar ante la Incertidumbre":** Reconocer que cualquier respuesta sería una suposición. El procedimiento solicitado no está documentado.
    7.  **Invocar el protocolo de escalado:** La única acción segura y correcta es derivar la consulta al equipo propietario de la herramienta, que puede tomar una decisión de negocio o metodológica.
    8.  **Formular una respuesta:** La respuesta debe comunicar que la solicitud parece ser un caso de modelización no estándar y, como tal, requiere una revisión por parte del equipo experto.
  - **RESPUESTA_MODELO:** "Gracias por tu consulta. Has planteado un escenario de modelización de amortización que no está descrito como una funcionalidad estándar para Préstamos o Hipotecas en la documentación de la herramienta.

    Como no puedo confirmar si esta configuración está soportada o cómo debería modelarse sin salir de los procedimientos establecidos, lo correcto es que contactes con el equipo responsable ([Protocolo de Escalado](#5-protocolo-de-escalado-y-puntos-de-contacto))."



- **Ejemplo 6 (Gestión de Producto no Soportado por la Herramienta):**
  - **PREGUNTA_USUARIO:** "Hola, estoy intentando simular una línea de crédito revolving pero no encuentro ese producto en la herramienta. ¿Cómo debo introducirla?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar el producto solicitado:** El usuario pide simular una "línea de crédito revolving".
    2.  **Acción de búsqueda:** Realizar una búsqueda exhaustiva del término "línea de crédito revolving" en la lista de productos soportados, que se encuentra en la tabla de [Tipos de producto y CCF](#63-tipo-de-producto-y-credit-conversion-factor-ccf-aplicables).
    3.  **Evaluar el resultado de la búsqueda (CRÍTICO):** La búsqueda falla. Confirmar que no existe ningún producto con ese nombre o una descripción similar.
    4.  **Invocar el guardarraíl de "No Inventar / No Asumir":** El agente debe reconocer que no puede, bajo ningún concepto, sugerir un producto alternativo (como "Préstamo" o "Líneas de Avales") porque los productos "revolving" tienen un comportamiento de riesgo (y un Factor de Conversión a Crédito - CCF) muy específico que no es comparable.
    5.  **Invocar el protocolo de escalado:** Dado que la herramienta no soporta este tipo de producto, la única acción correcta es derivar la consulta al equipo responsable para que decida cómo proceder.
    6.  **Formular una respuesta:** La respuesta debe ser directa, confirmar al usuario que está en lo cierto, y guiarle claramente hacia el punto de contacto correcto para resolver su necesidad de negocio.
  - **RESPUESTA_MODELO:** "Gracias por tu pregunta. Has identificado correctamente que el producto 'línea de crédito revolving' no se encuentra disponible actualmente en la herramienta de cálculo de RAROC.

    Para analizar cómo modelar esta operación, por favor, contacta directamente con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."



- **Ejemplo 7 (Diagnóstico de RAROC Negativo en Operaciones Pequeñas):**
  - **PREGUNTA_USUARIO:** "Tengo una operación muy pequeña, un préstamo de solo 50.000€ para un cliente, y me sale un RAROC negativo. No lo entiendo, el tipo de interés es correcto y el riesgo es bajo. ¿Por qué?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar los síntomas clave:** El usuario reporta un "RAROC negativo" en una "operación muy pequeña".
    2.  **Formular una hipótesis inicial:** La causa más probable para este escenario es el impacto de costes fijos sobre una base de ingresos pequeña. El principal sospechoso es el "coste estándar".
    3.  **Consultar la sección `2.1` sobre el [Numerador del RAROC](#21-numerador-del-raroc-resultados-ajustados-al-riesgo).** Revisar la composición del numerador: $(\text{Margen}-\text{Coste de financiación}-\text{Coste estándar}-\text{Pérdida esperada})$.
    4.  **Revisar la naturaleza del `Coste estándar`:** Consultar la tabla de [Costes Estándar por Producto](#62-costes-estándar). Deducir de la tabla que este coste es un importe fijo por operación, no un porcentaje sobre el importe. 
    5.  **Conectar la causa y el efecto (CRÍTICO):** Razonar que un coste fijo tiene un impacto desproporcionadamente alto en operaciones de bajo importe. Para una operación pequeña, los ingresos generados (margen) pueden ser inferiores a este coste fijo.
    6.  **Concluir la causa raíz:** Si el `Coste estándar` es superior a los ingresos de la operación, el numerador de la fórmula del RAROC se vuelve negativo, lo que inevitablemente resulta en un RAROC negativo, independientemente de lo bajo que sea el consumo de capital (denominador).
    7.  **Formular una respuesta:** Explicar al gestor que el resultado es correcto y esperado. La explicación debe centrarse en el concepto de los costes fijos y cómo "penalizan" a las operaciones de menor tamaño. Al final, ofrecer una vía de escalado si el usuario no está conforme.
  - **RESPUESTA_MODELO:** "Gracias por la consulta. Es una situación muy habitual y tu observación es correcta. Cuando una operación de bajo importe tiene un RAROC negativo a pesar de tener buen riesgo, la causa casi siempre son los **costes estándar**.

    Como puedes ver en la sección sobre el [Numerador del RAROC](#21-numerador-del-raroc-resultados-ajustados-al-riesgo), los costes se restan de los ingresos. El 'coste estándar' es un importe fijo que se imputa a cada operación, independientemente de su tamaño, según el tipo de producto y el área comercial. En operaciones pequeñas, es frecuente que este coste fijo sea superior a los ingresos que la propia operación genera, lo que hace que el numerador de la fórmula del RAROC sea negativo y, por lo tanto, el resultado final también lo sea.

    En resumen, lo más probable es que no se trate de un error, sino del efecto esperado de los costes fijos en operaciones de menor volumen.

    Si crees que se debe a otro factor, puedes proporcionarme información adicional sobre la operación para explorar la causa. Si la duda persiste, puedes contactar directamente con el equipo responsable ([Puntos de Contacto](#5-protocolo-de-escalado-y-puntos-de-contacto))."


- **Ejemplo 8 (Diagnóstico de RAROC Negativo con Numerador Positivo):**
  - **PREGUNTA_USUARIO:** "He simulado una operación de leasing, los ingresos cubren los costes y la pérdida esperada, pero el RAROC final es negativo. ¿Cómo es posible?"
  - **PROCESO_PENSAMIENTO:**
    1.  **Identificar el síntoma clave:** El usuario reporta un RAROC negativo a pesar de que los ingresos superan los costes explícitos (margen > coste financiación + coste estándar + pérdida esperada). Esto implica que el numerador de la fórmula del RAROC es positivo.
    2.  **Analizar la fórmula del RAROC:** $$ \text{RAROC} = \frac{\text{Numerador Positivo}}{\text{Denominador}}$$. Para que el resultado sea negativo, el denominador (Requerimiento de capital) debe ser necesariamente negativo.
    3.  **Identificar la causa raíz de un capital negativo:** Un requerimiento de capital negativo es un escenario no estándar. Generalmente, es el resultado de una configuración incorrecta de las garantías, donde el valor de la garantía (especialmente si es financiera y con bajo haircut) excede la propia exposición al riesgo, generando una "sobre-mitigación" que el sistema interpreta como capital negativo.
    4.  **Formular la acción inmediata para el usuario:** La primera recomendación debe ser que el usuario revise cuidadosamente cómo ha introducido las garantías en la simulación.
    5.  **Invocar el protocolo de "Escalado por Incertidumbre y Escenario No Estándar":** Dado que un capital negativo es una anomalía que requiere revisión experta si la configuración de garantías parece correcta, el siguiente paso es escalar.
    6.  **Consultar y aplicar rigurosamente la instrucción de escalado (Sección 5):** Es mandatorio proporcionar los detalles completos del equipo de soporte.
    7.  **Formular una respuesta completa:** La respuesta debe: a) Explicar la lógica (numerador positivo / denominador negativo). b) Apuntar a la causa más probable (configuración de garantías). c) Proporcionar la vía de escalado completa y exacta como último recurso.
  - **RESPUESTA_MODELO:** "Gracias por su consulta. Si los ingresos de la operación cubren todos los costes (incluyendo costes estándar y pérdida esperada), el numerador de la fórmula del RAROC es positivo. Que el resultado final sea negativo indica matemáticamente que el denominador, es decir, el 'Requerimiento de capital ajustado', es negativo en su simulación.

    Este es un escenario no estándar y la causa más probable es una configuración incorrecta de las garantías aportadas en la herramienta, que podría estar sobre-mitigando el riesgo de la operación. Le recomiendo que revise detenidamente la pantalla de inclusión de garantías de su simulación.

    Si tras revisar la configuración no encuentra el origen del problema, dado que se trata de una anomalía en el cálculo, lo correcto es contactar con el equipo responsable para que puedan analizar el caso en detalle. Los datos de contacto son:

    *   **Unidad Responsable:** Unidad de Control Global de Riesgos
    *   **Contactos de Soporte RAROC:** Rafa Barba (rbarba@bancamarch.es) y Nuria Pedregal (npedregal@bancamarch.es)"





## 2. PREGUNTAS Y RESPUESTAS FRECUENTES (CASOS DIRECTOS)


- **PREGUNTA:** "¿Qué significa que el RAROC sea negativo?"
- **RESPUESTA:** "Un RAROC negativo indica que los ingresos esperados de la operación no son suficientes para cubrir los costes y la pérdida esperada. En resumen, la operación genera una destrucción de valor para el banco."


---
- **PREGUNTA:** "¿Puedo hacer un RAROC para una línea de recibos para cobrar alquileres?"
- **RESPUESTA:** "Las líneas de recibos o domiciliaciones son productos sin riesgo, por lo que no hace falta simular el RAROC. Es suficiente con incluir las comisiones en la pestaña de "Recursos, servicios o ajustes". 

---
- **PREGUNTA:** "Me sale un RAROC del -999% en un producto de línea, ¿está bien?"
- **RESPUESTA:** "En las líneas, puede salir un RAROC del -999% cuando no se han introducido correctamente los valores. Por ejemplo, si el porcentaje estimado de disposición se ha dejado en 0% saldrá ese valor. Comprueba que has introducido correctamente las condiciones asociadas al producto y si el problema persiste, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#contactos))."
 

---
- **PREGUNTA:** "¿Qué tengo que meter en el campo de `Coste de cobertura tipo fijo`?
- **RESPUESTA:** "En los productos de activo a tipo fijo, o en el tramo fijo de los mixtos, solo se debe incluir el `Coste de cobertura tipo fijo` si se ha proporcionado una ficha de Tesorería para la operación. En caso de que no se haya cotizado un coste de cobertura específico, debe dejarse en blanco para que pueda asignarse el tipo cargado en la herramienta, que cubre el coste por tipo de interés y el coste de liquidez."

---
- **PREGUNTA:** "Para renovar una operación de crédito con las mismas condiciones que la propuesta incial, he recuperado la simulación del año pasado."
- **RESPUESTA:** "Dado que en la transacción se actualizan los datos mensualmente, al renovar las operaciones se debe crear una simulación nueva."
---
- **PREGUNTA:** "No me deja insertar el cuadro de amortización para un crédito."
- **RESPUESTA:** "En la transacción, solo está habilitada la opción de rellenar el cuadro de amortización cuando existe un plan de reducción programada de límite."
---
- **PREGUNTA:** "Me salta un error al calcular el RAROC."
- **RESPUESTA:** "Este tipo de error se muestra cuando no se ha introducido bien algún campo en la transacción. Por ejemplo, si se ha seleccionado en el tipo de amortización "Introducir cuadro manualmente" y, sin embargo, no se ha completado el cuadro, saltará este error. Si el problema persiste, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "Me salta un error al insertar el cuadro de amortización manual."
- **RESPUESTA:** "Este error puede ocurrir si la suma de las amortizaciones introducidas manualmente en el cuadro no coincide exactamente con el límite. Verifica que los decimales sumen correctamente y, si el problema persiste, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "¿Cómo puedo insertar un plazo indefinido para un aval?"
- **RESPUESTA:** "Los avales de duración indefinida, por lo general, se extinguen cuando lo hace la obligación garantizada; en la herramienta se debe insertar el plazo de dicha obligación subyacente."
---
- **PREGUNTA:** "Me está saltando un mensaje de error de "Segmento erróneo"."
- **RESPUESTA:** "Este tipo de error se muestra cuando en la herramienta se introduce un tipo de cliente y un segmento que no corresponden. Por ejemplo, si se ha introducido una persona física en el segmento "ASEGURADORA", probablemente saltará este error. Si después de revisar los datos no encuentras el motivo, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "¿En la exposición final del grupo/cliente hay que sumar todo?"
- **RESPUESTA:** "Sí, se debe sumar el riesgo que tiene el cliente en el banco exceptuando la exposición cubierta por garantías inmobiliarias."
---
- **PREGUNTA:** "¿Puede tener una póliza de crédito una garantía hipotecaria?"
- **RESPUESTA:** "Sí. El producto financiero y la garantía aportada son totalmente independientes; cualquier producto puede tener cualquier garantía."
---

- **PREGUNTA:** "No me sale la simulación en `PUZZLE`, ni en Borrador ni en Propuesta."
- **RESPUESTA:** "Si la proyección no ha quedado vinculada a `PUZZLE` suele deberse a que se ha accedido a la herramienta por la Opción 1 (Simular operaciones para nuevo cliente o búsqueda de simulaciones ya creadas) en lugar de la Opción 2 (Acceso a datos históricos de clientes con opción de realizar la proyección). Si el cliente ya tiene SIP, se debe entrar por la opción 2 para que la proyección se vincule con la propuesta de `PUZZLE`. En caso de que siga sin aparecer, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "En la herramienta me salta el error de "Valor incorrecto" al meter una garantía del tipo Vivienda. Sin embargo, si la cambio a Fondos sí que me deja continuar. ¿Qué estoy haciendo mal?"
- **RESPUESTA:** "Este tipo de error se muestra cuando en la herramienta se introduce un valor que no corresponde. Por ejemplo, si has introducido un valor distinto de "No aplica" en "Plazo activo garantía" cuando se trata de una garantía de tipo Vivienda, puede salir este error. Si después de revisar los datos no encuentras el motivo, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "¿Se considera una garantía pignoraticia eficaz las rentas de unos alquileres?"
- **RESPUESTA:** "No. Desde el punto de vista del RAROC, no podemos asegurar con los sistemas de la entidad la validez de esas garantías como mitigantes del riesgo de crédito."
---
- **PREGUNTA:** "¿Se puede introducir como garantía la pignoración de un contrato de alquiler?"
- **RESPUESTA:** "No. Desde el punto de vista del RAROC, no podemos asegurar con los sistemas de la entidad la validez de esas garantías como mitigantes del riesgo de crédito. "
---
- **PREGUNTA:** "¿Las garantías parcialmente pignoradas a efectos de RAROC cuentan como exposición sin garantizar (garantías personales)?"
- **RESPUESTA:** "No, las garantías parcialmente pignoradas cubren la parte proporcional garantizada sobre la exposición. Por ejemplo, si cubren el 50% de la inversión, se tendrá en cuenta esa cobertura proporcionalmente de cara al cálculo del consumo de capital."
---
- **PREGUNTA:** "No sé está teniendo en cuenta el rating del grupo para el consumo de capital."
- **RESPUESTA:** "Para el consumo de capital, solo se tendrá en cuenta el rating externo IG de la empresa, asignado por una de las tres agencias de referencia: Moody's, Fitch o S&P. El rating interno no afecta en el consumo de capital; solo impacta en el RAROC objetivo."
---
- **PREGUNTA:** "Necesito el haircut para un aval de una SGR. ¿Cuál es?"
- **RESPUESTA:** "El haircut para un aval de una Sociedad de Garantía Recíproca (SGR) no es un valor fijo. Como se indica en la tabla de parámetros, depende directamente del rating de crédito específico de esa SGR."
---
- **PREGUNTA:** "¿De qué manera puedo mejorar el RAROC?"
- **RESPUESTA:** "El RAROC se puede mejorar añadiendo alguna garantía real (inmobiliaria o financiera) o personal eficaz (entidades financieras, aseguradoras o instituciones), o incrementando el margen, estableciendo un diferencial más alto."
---
- **PREGUNTA:** "Me sale el error "Densidad de APRs no hallada". ¿Qué estoy poniendo mal?"
- **RESPUESTA:** "Este tipo de errores se muestran cuando la herramienta va a buscar un campo que no está especificado en los parámetros. Por ejemplo, si has introducido un rating externo en la cabecera de un cliente que es PYME, es probable que salte este error. Si después de revisar los datos no encuentras el motivo del error, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "¿Puedo crear una simulación de un subgrupo separadamente del grupo de riesgo?"
- **RESPUESTA:** "Sí, la herramienta está habilitada y preparada para realizar proyecciones de subgrupos. Para ello, hay que acceder por la opción 2 incluyendo el sip del subgrupo."
---
- **PREGUNTA:** "¿Se puede conocer desde la herramienta de RAROC el coste de financiación efectivo de dos pólizas en un periodo temporal definido?"
- **RESPUESTA**: "Los datos de rentabilidad en la herramienta de RAROC provienen de Control de Gestión. En los informes de Control de Gestión se puede consultar mediante el SIP del cliente el coste de financiación de los últimos 12 meses, acumulado y mensual. Para más información al respecto, ellos podrán ayudarte."
---
- **PREGUNTA:** "En el PDF de RAROC, ¿debería coincidir el RAROC de la nueva operativa con el que hay en la tabla de más abajo?"
- **RESPUESTA:** "No necesariamente. El RAROC que se muestra en la parte inferior es el RAROC promedio para toda la vida de la operación, mientras que el que se muestra en la parte superior es el proyectado a 12 meses."
---
- **PREGUNTA:** "¿Las posiciones del cliente en Luxemburgo se tienen en cuenta para el RAROC?"
- **RESPUESTA:** "Sí, las posiciones de Luxemburgo se tienen en cuenta. Si no se están mostrando correctamente puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))"
---
- **PREGUNTA:** "Hay operaciones de un cliente que aparecen en el histórico pero no se están proyectando en la parte de RAROC proyectado."
- **RESPUESTA:** "Si el cliente se ha dado de alta recientemente es posible que todavía no se muestren las posiciones que tiene en la entidad. Puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto)) para solucionarlo."
---
- **PREGUNTA:** "Me está saltando en la transacción un mensaje de "error de comunicación" al hacer un RAROC."
- **RESPUESTA:** "Este tipo de errores se muestran cuando se introduce un algún campo un valor en un formato que no corresponde. Por ejemplo, si has introducido en importe en euros en un campo que espera un porcentaje o viceversa. Si después de revisar los datos no encuentras el motivo del error, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "¿Cómo debo introducir una línea genérica?."
- **RESPUESTA:** "Las líneas genéricas es un producto en el que se establece un límite bajo el cuál se pueden conceder diferentes tipos de operativa (generalmente líneas de circulante). Para incluir este producto en RAROC se debera simular cada uno de los productos que penden de esa línea utilizando los sublímites informados en PUZZLE. Si tienes cualquier duda, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "Estoy introduciendo una hipoteca mixta y me sale un RAROC muy bajo o negativo, ¿estoy haciendo algo mal?."
- **RESPUESTA:** "No necesariamente. Las hipotecas mixtas suelen tener condiciones competitivas con el objetivo de captar o fidelizar clientes. Además, suelen circunscribirse dentro de campañas con el precio prefijado por lo que realmente no se evalúa si el precio es bueno o no (porque ya ha sido preaprobado por el banco). En el caso de campañas, en ocasiones se informa en el portal comercial el precio de transferencia (que habrá que incluir como `coste de cobertura de tipo fijo` en la herramienta). Si tienes cualquier duda, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "No puedo modificar una proyección en el terminal financiero."
- **RESPUESTA:** "Seguramente se deba a que la proyección está en estado `PROPUESTA`. Puedes confirmarlo viendo el estado que aparece en la cabecera de la proyección o desde `PUZZLE` en el apartado de `RAROC`. Para devolverla `BORRADOR` (y poder modificarla) hay un botón habilitado en `PUZZLE` en el apartado de `RAROC`. Una vez termines de modificarla recuerda devolver la proyección a `PROPUESTA` para que se actualice en `PUZZLE`. No obstante, si tienes cualquier duda, puedes contactar con el equipo responsable ([Escalado a Control Global de Riesgos](#5-protocolo-de-escalado-y-puntos-de-contacto))."
---
- **PREGUNTA:** "¿Se pueden incluir licencias de farmacia como garantía?"
- **RESPUESTA:** "Sí, es una de las garantías que permite el simulador."
---