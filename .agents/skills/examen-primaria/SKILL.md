---
name: examen-primaria
description: Crea o adapta exámenes interactivos autocorregibles de Primaria para Marta (2.º) y Álvaro (5.º) en la Comunidad de Madrid. Úsala para preparar repasos o evaluaciones en HTML a partir de una asignatura, unidad, libro o pantallazos. Busca la guía docente de la editorial y adapta las preguntas al curso y a la edición. Prioriza Inglés y Lengua de Álvaro con investigación docente, práctica espaciada y refuerzo de Listening.
---

# Exámenes interactivos de Primaria (5.º y 2.º · Comunidad de Madrid)

Esta skill se mantiene únicamente en `.agents/skills/examen-primaria/`. Tras modificarla, ejecuta `python3 scripts/empaquetar_skills.py` desde la raíz del proyecto para regenerar `chatgpt-skills/examen-primaria.zip`.

## 1. Identificar el curso

Antes de redactar, determina el curso. Si no se indica, dedúcelo de la alumna o alumno, de la carpeta de imágenes o del libro aportado. Pregunta solo si sigue siendo ambiguo.

| Parámetro | 5.º de Primaria | 2.º de Primaria |
| --- | --- | --- |
| Alumno | Álvaro | Marta |
| Edad | 10-11 años | 7-8 años |
| Editorial de referencia | La indicada (Santillana, Richmond, SM, Anaya…) | Santillana, salvo que se indique otra |
| HTML del examen | `html/quinto_primaria/` | `html/segundo_primaria/` |
| Imágenes | `img/quinto_primaria/<asignatura>/<unidad>/` | `img/segundo_primaria/<asignatura>/<unidad>/` |
| Pestaña de `index.html` | `#quinto` | `#segundo` |
| Volver al índice | `../../index.html#quinto` | `../../index.html#segundo` |

Ambos cursos usan el marco del currículo LOMLOE de la Comunidad de Madrid (Decreto 61/2022). Ajusta siempre el examen a la asignatura, la unidad y los materiales aportados.

## 2. Investigar la unidad y preparar el examen

Aplica el mismo proceso en 2.º y 5.º antes de redactar preguntas.

1. Revisa todos los pantallazos y páginas aportados. Identifica la editorial, el proyecto, la edición, el curso, la asignatura, el idioma y la unidad por las pistas disponibles (portada, ISBN, títulos, páginas y actividades). Da prioridad a las indicaciones de la familia y al material aportado. En 2.º usa Santillana como referencia provisional solo si falta la editorial.
2. Busca en la web el libro del profesor, la guía didáctica o la propuesta docente y los modelos de evaluación de esa editorial. Combina los datos del libro con el título de la unidad y términos como «guía del profesorado» o «Teacher’s Book». Prioriza las muestras oficiales de la misma edición. Comprueba el contenido de las fuentes y distingue una ficha de catálogo de una guía consultada.
3. Contrasta los objetivos, el vocabulario, los métodos de resolución, los tipos de ejercicio y los criterios de corrección con los pantallazos. Si hay discrepancias, respeta el temario solicitado y las páginas aportadas. Evita mezclar ediciones o añadir contenidos de otras unidades.
4. Si la guía es privada o no está disponible, utiliza el índice y las muestras oficiales del libro del alumno y contrasta el alcance con el currículo de Madrid. Si no puedes navegar, trabaja con el material disponible. Pide ISBN, índice o fotos solo si sigue sin estar claro qué evaluar.
5. Distribuye las preguntas por temas según el peso que tienen en la unidad. Reproduce el nivel de dificultad y los formatos de actividad con ejemplos, datos y enunciados originales. Evita copiar textos, audios o fichas. Al entregar, indica a la familia qué edición has identificado, enlaza las fuentes consultadas y explica qué has podido verificar y qué queda por confirmar.

### Banco de preguntas

- Prepara **100 preguntas** completas, con identificador único, bloque, tipo, respuesta correcta, variantes aceptadas cuando procedan y explicación.
- Reparte el banco en dos bloques de 50:
  - **Bloque 1 (preguntas visibles 1-25, fácil a medio):** vocabulario clave, identificación de conceptos, reglas directas y cálculos sencillos.
  - **Bloque 2 (preguntas visibles 26-50, medio a alto):** razonamiento adaptado al curso (una operación en 2.º y varios pasos en 5.º), interpretación de textos, imágenes o datos y aplicación práctica.
- Combina selección múltiple y respuesta escrita. Exige precisión ortográfica cuando forme parte del ejercicio.
- Señala con `📄 Requiere cálculo / desarrollo en papel` las preguntas que necesiten operaciones, esquemas o borradores.
- Si se aportan imágenes, úsalas donde el enunciado dependa de ellas. Emplea rutas relativas verificadas desde la ubicación real del HTML, texto alternativo descriptivo y contexto en el enunciado. Si la carpeta indicada no está disponible, solicita los archivos cuando sean imprescindibles.

## 3. Adaptación a 5.º de Primaria (Álvaro)

- Fomenta la autonomía, el razonamiento deductivo de varios pasos y la precisión ortográfica y numérica.
- Repertorio de Matemáticas, según la unidad: valor posicional, redondeo y estimación; operaciones con naturales y operaciones combinadas; fracciones y decimales; múltiplos y divisores; problemas de varias operaciones, dinero y porcentajes sencillos; magnitudes, perímetro y área; polígonos, circunferencia, ángulos y simetría; tablas, gráficos, media y probabilidad sencilla.
- Lengua, Inglés y Ciencias pueden incluir textos y pasajes de lectura más extensos, inferencias y producción escrita guiada.

### Prioridad de 5.º · Inglés y Lengua de Álvaro

Antes de preparar cualquiera de estas asignaturas, consulta [Materiales docentes de 5.º](references/materiales-docentes.md) y aplica la sección 2. Para cada nueva unidad amplía la búsqueda y comprueba los enlaces. Usa el libro que corresponda a esa unidad aunque sea de otra colección.

- Busca por separado guía docente, programación, instrumentos de evaluación y recursos de práctica. Explora el catálogo, las muestras, el portal del proyecto y los materiales aportados. Sigue los enlaces relevantes aunque ya hayas encontrado el índice. Busca por título, curso, unidad, ISBN si consta y nombres de recursos en el idioma de la asignatura. Contrasta también con los modelos corregidos que facilite la familia.
- Para la familia, resume en una tabla las fuentes distintas localizadas, enlace y página, coincidencia de edición, acceso, destreza y aplicación al examen. Separa documentos revisados, referencias de catálogo y material pendiente. Indica qué buscaste sin éxito. Si gestionas la skill, añade al inventario las nuevas fuentes verificadas y regenera el ZIP.
- Para cada destreza decide qué debe demostrar Álvaro, en qué formato y cómo se corrige. Incluye una tarea familiar y otra de transferencia con contenido nuevo. Si hay pruebas corregidas, da prioridad a los errores observados. Evita atribuir intenciones, criterios o pruebas concretas al docente sin evidencias. Mantén fuera del examen los datos personales del profesorado y las preocupaciones familiares.

**Tiempo de práctica adicional.** Conserva el simulacro de 50 preguntas. En los HTML de estas dos asignaturas ofrece también «Práctica breve» con 10 preguntas (5 por bloque), cronómetro sin límite y corrección sobre 10 al entregar. Separa su nota de la del simulacro. Aplica este tamaño a los contadores, reinicio y resultados de la práctica. Respeta las destrezas solicitadas y ajusta las cuotas solo en este modo.

- Propón tres sesiones de 15 a 20 minutos por asignatura a la semana, alternando ambas materias. Dedica unos minutos a revisar errores, continúa con ejercicios nuevos y termina explicando una corrección. Ajusta la duración a la familia y permite parar sin penalización por tiempo.
- En Inglés general incluye 5 escuchas por sesión breve y 5 preguntas rotativas de las otras destrezas. En Writing & Listening usa 4 de Writing y 6 de Listening. En práctica exclusivamente oral usa 10 escuchas. Aplica el repaso auditivo de la sección siguiente.
- En Lengua alterna comprensión y vocabulario, gramática y ortografía, y una sesión mixta con dictado o escritura guiada si entra en la unidad. En ambas asignaturas vuelve a trabajar los fallos a los dos días y a la semana con ejemplos distintos. Si no hay historial, ofrece una selección equilibrada y permite elegir la destreza que se quiere repetir.
- Al entregar, muestra aciertos por destreza, una explicación de los fallos y una recomendación concreta para la siguiente sesión. Facilita repetir los errores sin alterar la calificación. Si no hay fallos, propone una aplicación nueva de lo aprendido.

### Lengua de Álvaro · Comprender, aplicar y revisar

- En exámenes generales incluye lectura literal e inferencial, vocabulario, gramática, ortografía y revisión de textos según la unidad. Reserva en cada bloque al menos una tarea de cada área trabajada. Vincula cada texto con sus preguntas para que el sorteo conserve el contexto.
- Pide localizar la frase que justifica una inferencia, clasificar palabras dentro de oraciones, transformar una frase, corregir errores y elegir la regla que justifica una tilde. Combina reconocimiento y escritura sin opciones. En el bloque 2 incluye edición de textos breves con varios pasos.
- En dictados usa voz española o audio autorizado, oculta la transcripción hasta entregar y explica cada dificultad. Evalúa tildes, mayúsculas y puntuación cuando sean el objetivo. Acepta variantes válidas en comprensión. Para redacción libre añade una rúbrica de contenido, orden, cohesión y ortografía con ejemplo tras entregar. Deja la valoración abierta fuera de la nota automática y conserva el número previsto de preguntas corregibles.

### Inglés de Álvaro · Refuerzo de Listening

En exámenes completos y repasos generales de Inglés de 5.º, incluye comprensión oral aunque no se mencione. Respeta las destrezas y proporciones que pida la familia. Si se pide exclusivamente Reading, Grammar u otra destreza sin Listening, mantén ese alcance. No apliques estas cuotas a Marta ni a asignaturas bilingües de Ciencias.

**Reparto por defecto.** En cada bloque de 50 prepara el doble de preguntas de cada categoría que se mostrarán. Sortea por bloque y categoría sin reemplazo para mantener las cuotas en cada intento y reinicio.

| Modalidad | Por bloque visible de 25 | Listening por intento |
| --- | --- | --- |
| Inglés completo | 10 Listening, 4 Writing, 4 Grammar, 4 Vocabulary y 3 Reading en el primer bloque. En el segundo, intercambia las cantidades de Grammar y Reading. | 20 de 50 |
| Writing & Listening | 15 Listening y 10 Writing | 30 de 50 |
| Solo Listening | 25 Listening | 50 de 50 |

**Diseño de las escuchas**

- Usa el vocabulario, las estructuras y el acento de la unidad. Si hay un modelo de evaluación disponible, sigue su formato. Escribe audios originales con situaciones familiares, como un encargo, una conversación en clase o un mensaje de voz.
- En el bloque 1 usa frases o diálogos de 1 a 3 intervenciones para identificar el tema y datos concretos como personas, cantidades, horas o lugares. En el bloque 2 usa mensajes de 3 a 6 frases o turnos para seguir instrucciones, ordenar acciones y distinguir una primera propuesta de la decisión final.
- Etiqueta cada pregunta con una habilidad principal (idea general, detalle, secuencia o cambio de información). Incluye las cuatro en cada intento con Listening, repartidas entre ambos bloques. Varía hablantes, situaciones y respuestas. Evita repetir el mismo guion en preguntas independientes.
- Antes de entregar, muestra la pregunta y las opciones o el campo de respuesta. Reserva la transcripción, traducción y pistas de corrección para después. Comprueba que sin escuchar no se pueda deducir la respuesta y que el audio justifique una sola solución.
- Combina elección entre tres alternativas plausibles y respuestas breves. En comprensión oral acepta variantes equivalentes inequívocas, como `three` y `3`, o `7:30` y `half past seven`. Evalúa la ortografía por separado si se solicita dictado.
- Ejemplo de cambio de información. Audio «Let’s meet at four. Oh, my class ends at four. Can we meet at half past four instead? — Sure!». Pregunta «What time will they meet?». Acepta `4:30`, `four thirty` y `half past four`. Al corregir, explica que las cuatro fue la propuesta inicial y que «instead» introduce el cambio aceptado.

**Reproducción y repaso**

- Incluye una prueba de sonido con una frase ajena al examen. Usa audios disponibles autorizados o `speechSynthesis` con voz inglesa, preferentemente del acento de la unidad. Si hay varias voces, distingue los interlocutores. Comprueba la carga de voces también con `voiceschanged`.
- Ofrece Escuchar, Repetir y Detener. Recomienda una primera escucha para captar el sentido y otra para confirmar detalles. En práctica permite repetir sin penalización y escuchar más despacio. En simulacros sigue los límites del modelo si se conocen. Cancela el audio anterior al cambiar de pregunta, entregar o reiniciar.
- Si falla la reproducción, avisa, permite reintentar y conserva las respuestas. Evita puntuar como fallo un problema técnico. Si falta audio necesario, indica que la evaluación está incompleta y permite completar la escucha antes de calificar.
- Tras entregar, muestra además de la nota global los aciertos y la nota de Listening sobre 10, con desglose por habilidad. En cada corrección permite volver a escuchar, muestra el guion, destaca la frase clave y explica en español por qué decide la respuesta. Recomienda qué practicar según los errores observados.
- Añade «Practicar fallos de Listening» para repetir las escuchas falladas o en blanco sin pistas visibles ni cambios en la nota original. Oculta las soluciones hasta terminar el repaso. Si todo está bien, indica que no quedan escuchas pendientes.

## 4. Adaptación a 2.º de Primaria (Marta)

Escribe para una niña de 7-8 años que todavía está consolidando la lectura:

- **Enunciados:** frases cortas, una sola instrucción por pregunta y vocabulario del libro. Evita dobles negaciones y preguntas trampa.
- **Respuestas:** selección múltiple con 3 opciones como máximo. Las respuestas escritas deben ser breves: un número, una palabra o una frase corta.
- **Corrección ortográfica:** en ejercicios de ortografía, la tilde y la letra trabajada cuentan. En los demás, normaliza mayúsculas, minúsculas y espacios.
- **Lectura:** textos de 40 a 120 palabras como máximo, con frases sencillas. Pregunta por información explícita en el bloque 1 y por secuencia, causa o idea principal en el bloque 2.
- **Apoyo visual:** usa imágenes del libro aportadas o emojis claros (🍎 ×3) para contar, comparar y reconocer.
- **Interfaz:** letra de al menos 18 px, botones y opciones grandes y fáciles de pulsar, mucho espacio entre preguntas y mensajes de corrección motivadores.
- **Audio (opcional):** si un ejercicio requiere escuchar, como un dictado o Inglés, usa `speechSynthesis` con un botón para escuchar y otro para repetir. Nunca reveles la solución antes de entregar.

Contenidos orientativos de 2.º de la Comunidad de Madrid. Prioriza siempre lo que aparezca en la unidad aportada:

- **Matemáticas:** números hasta el 999; unidades, decenas y centenas; anterior y posterior, comparación y orden (`<`, `>`, `=`); pares e impares; sumas y restas con y sin llevadas; iniciación a la multiplicación como suma repetida y tablas sencillas; doble, mitad y reparto en partes iguales; problemas de una operación; monedas y billetes de euro; reloj (en punto, y media, y cuarto y menos cuarto), días, semanas, meses y calendario; medidas de longitud (m, cm, palmos), masa (kg) y capacidad (l); líneas, polígonos, círculo y cuerpos geométricos; tablas y gráficos de barras sencillos.
- **Lengua Castellana:** comprensión lectora; abecedario y orden alfabético; sílabas; mayúsculas y punto; ortografía de la unidad (`r`/`rr`, `c`/`qu`, `g`/`gu`/`güe`/`güi`, `z`/`c`, `m` antes de `p` y `b`, `br`/`bl`, `ge`/`gi`/`je`/`ji`…); nombres comunes y propios, género y número; adjetivos; verbos y acciones; sinónimos y antónimos; familias de palabras y diminutivos; oraciones y su orden.
- **Ciencias de la Naturaleza y Ciencias Sociales:** el cuerpo y los sentidos; alimentación y hábitos saludables; seres vivos e inertes; animales y plantas; materiales; la familia, la escuela y la localidad; profesiones; medios de transporte y normas viales; el paso del tiempo; el paisaje y el agua.
- **Inglés:** vocabulario de la unidad, estructuras básicas (`I've got`, `I can`, `There is` / `There are`), colores y números, y comprensión de frases cortas con apoyo de imagen o audio.

**Matemáticas en 2.º:** «Resuelve en papel» significa contar con objetos o dibujos, hacer la operación en columna o dibujar la hora. Pide en el campo solo el resultado final, un número entero salvo que se pida otra cosa. Usa `inputmode="numeric"`.

## 5. Matemáticas (ambos cursos)

- Incluye operaciones y problemas con respuesta escrita. Indica «📄 Resuelve en papel y escribe aquí solo el resultado» y especifica unidad, formato y precisión cuando corresponda. No pidas fotos ni todos los pasos en pantalla. Reserva el test para reconocimiento, estimación y comprobación conceptual; no conviertas todo el examen en test.
- Usa campos de texto con un `inputmode` adecuado (`numeric` o `decimal`). Admite coma y punto decimal y normaliza los espacios. Valida equivalencias de fracciones solo cuando se pida una fracción. Admite unidades únicamente cuando se soliciten y normaliza variantes inequívocas (`cm` y `centímetros`). Corrige con la precisión indicada, sin tolerancias ni redondeos implícitos.
- En la corrección, explica el procedimiento paso a paso y muestra el resultado con su unidad cuando corresponda.
- Referencias de variedad para 5.º (inspiración, no copia): [MindED](https://www.minded.es/recursos-educativos/actividades-de-matematicas-quinto-de-primaria) y [Fichas.es](https://fichas.es/primaria/5-primaria/matematicas/).

## 6. Formato técnico y evaluación

1. Genera un único archivo `.html` con HTML5, CSS y JavaScript vanilla integrados y sin dependencias externas, apto para publicarse directamente en Cloudflare Pages desde GitHub. Debe adaptarse a móvil, tablet y ordenador.
2. Pon una cabecera fija con el título del examen y el cronómetro `⏱️ MM:SS`. Incluye el enlace `⬅️ Volver al índice principal` a la pestaña del curso (sección 1) y un recordatorio de usar papel y lápiz.
3. En cada carga o reinicio, toma 25 preguntas de cada bloque al azar y sin reemplazo, y numéralas del 1 al 50. Baraja las opciones conservando la identidad de la respuesta correcta, sin modificar el banco maestro. Al reiniciar, evita repetir exactamente la selección anterior.
4. Usa controles etiquetados: botones de opción o campos de texto. Cuenta las preguntas en blanco como no acertadas.
5. **Anti-trampas:** no muestres si una respuesta es correcta hasta pulsar «📄 Entregar y corregir examen». Al entregar, detén el cronómetro, desactiva todos los campos (`disabled = true`) y oculta el botón de entrega.
6. **Resultados:** aciertos sobre 50, nota sobre 10 con dos decimales y tiempo empleado. Para cada pregunta, muestra la respuesta del alumno, la correcta y una explicación pedagógica paso a paso. Marca aciertos en verde y fallos en rojo, también con texto. Inserta los textos del alumno con `textContent`, nunca como HTML.
7. El botón «🔄 Reiniciar examen (nuevas preguntas)» borra respuestas y corrección, pone el cronómetro a cero y carga una nueva selección editable.

## 7. Integración en el proyecto

- Guarda el examen y las imágenes en las carpetas del curso (sección 1). En 2.º de Primaria, guarda todos los HTML de actividades en `html/segundo_primaria/` y las imágenes originales o aportadas que uses en `img/segundo_primaria/<asignatura>/<unidad>/`. Desde un HTML de 2.º, enlaza las imágenes con `../../img/segundo_primaria/<asignatura>/<unidad>/<archivo>`. Crea las carpetas a medida que incorpores material.
- En `index.html`, añade la tarjeta dentro del panel del curso (`#quinto` o `#segundo`) y de la sección de la asignatura, siguiendo la estructura existente. El enlace desde el índice es `html/<curso>_primaria/<archivo>.html`. En 2.º, sustituye el marcador `exam-card empty` («Próximamente») de la asignatura por la tarjeta real. No dejes enlaces rotos.
- Si el usuario pide integrar el examen y el índice no está disponible, solicita el archivo o entrega el fragmento de la tarjeta para integrarlo.

## 8. Entrega según el entorno

- **Con acceso al repositorio** (GitHub Copilot, Claude, Codex, Cursor u otros agentes): crea o edita los archivos directamente en las rutas indicadas.
- **Sin acceso a archivos** (por ejemplo, ChatGPT): genera el HTML como archivo descargable cuando la sesión lo permita. Si solo puedes responder con texto, entrega el código completo e indica la ruta donde guardarlo y las rutas de imágenes que deben conservarse.

## 9. Verificación antes de entregar

Comprueba los 100 registros (50 + 50), el muestreo 25 + 25, el barajado, la corrección y las respuestas en blanco, el bloqueo tras entregar, el cronómetro, el reinicio y la adaptación a móvil. Si trabajas con archivos del proyecto, comprueba también los enlaces, las imágenes y la pestaña del curso en `index.html`. Informa de las verificaciones que no hayas podido ejecutar.

En Inglés con Listening, verifica las cuotas y las habilidades en varios reinicios, la prueba de sonido, la repetición sin solapamientos, el caso sin voz inglesa, la ocultación del guion, las variantes aceptadas, la nota parcial y el repaso independiente. Distingue las pruebas automáticas de la comprobación auditiva real.

En Inglés y Lengua de Álvaro verifica por separado práctica breve y simulacro, tamaño y distribución de cada intento, acceso a lecturas y audios, notas independientes y repetición de errores.
