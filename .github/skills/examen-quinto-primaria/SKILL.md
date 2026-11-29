---
name: examen-quinto-primaria
description: Crea exámenes interactivos en HTML5, CSS3 y JS vanilla para 5.º de Primaria (Comunidad de Madrid, LOMLOE) siguiendo la metodología COFRE, con banco dinámico de 100 preguntas (50 aleatorias visibles por intento), cronómetro, mecanismo anti-trampas, bloqueo tras corregir, botón de reinicio, enlace a index.html e integración de imágenes desde una carpeta local.
---

# Skill: Generador de Exámenes Interactivos (5.º Primaria - CAM)

Esta habilidad guía la creación de pruebas de repaso y evaluación en formato web autónomo para alumnos de **5.º de Primaria de la Comunidad de Madrid (currículo LOMLOE)**, adaptadas a las editoriales habituales (Santillana, Richmond, SM, Anaya) e integradas en el portal del proyecto (`index.html`).

## 1. Marco Pedagógico y Técnico (COFRE)

* **C — Contexto:**
  * Rol: Profesor especialista de la asignatura correspondiente en la Comunidad de Madrid (5.º de Primaria, 10-11 años).
  * Enfoque: Autonomía, razonamiento deductivo de varios pasos, precisión ortográfica/numérica y aplicación práctica del temario oficial.
  * Imágenes: Cuando el usuario indique una carpeta de imágenes (por ejemplo, `img/tema3/`), incorporar las rutas relativas (`src="carpeta/archivo.ext"`) en las preguntas correspondientes, añadiendo siempre un atributo `alt` descriptivo y contexto visual en el enunciado.

* **O — Objetivo Pedagógico:**
  * Afianzar conceptos y exigir desarrollo previo en papel (operaciones intermedias, divisiones, esquemas o borradores de redacción) antes de contestar en pantalla.
  * **Banco Dinámico de 100 Preguntas:** Generar un array maestro interno con **100 preguntas** (50 del Bloque 1 y 50 del Bloque 2). En cada carga o reinicio, seleccionar aleatoriamente **25 preguntas del Bloque 1** y **25 del Bloque 2** (50 preguntas visibles en total) y mezclar el orden de las opciones en las preguntas tipo test.

* **F — Formato Técnico e Infraestructura:**
  * Archivo único autónomo en **HTML5, CSS3 y JavaScript vanilla** (sin dependencias externas, apto para despliegue directo en **Cloudflare Pages** desde **GitHub**).
  * Diseño responsivo (móvil, tablet y ordenador).
  * Barra superior fija (*sticky header*) con título del examen y **cronómetro digital** en tiempo real (`⏱️ MM:SS`).
  * Botón superior de navegación para volver a `index.html` (`⬅️ Volver al Índice Principal`).
  * **Mecanismo Anti-trampas y Bloqueo:** No mostrar si las respuestas son correctas o incorrectas hasta pulsar el botón final **"Entregar y Corregir Examen"**. Al corregir, **bloquear todos los inputs** (`disabled = true`), ocultar el botón de entrega y mostrar el botón **"🔄 Reiniciar Examen (Nuevas Preguntas)"**.

* **R — Reglas de Dificultad y Gradación:**
  * **Bloque 1 (Preguntas 1 a 25 visibles — Nivel Fácil a Medio, 50%):** Vocabulario clave, identificación de conceptos, reglas directas y cálculos sencillos.
  * **Bloque 2 (Preguntas 26 a 50 visibles — Nivel Medio a Alto, 50%):** Razonamiento de varios pasos, operaciones combinadas, interpretación de datos/textos, análisis de imágenes de la carpeta indicada y problemas aplicados. Incluir la etiqueta visual `📄 Requiere cálculo / desarrollo en papel` en las preguntas que exijan borrador.
  * Formato mixto de respuesta: combinación equilibrada de preguntas de **selección múltiple** (`radio`) y de **respuesta escrita exacta** (`text`, normalizando mayúsculas/minúsculas y espacios al corregir).

* **E — Estructura del Examen y Evaluación Final:**
  1. **Cabecera fija:** Título de la unidad/asignatura + cronómetro.
  2. **Navegación e instrucciones:** Enlace a `index.html` y recordatorio de uso de papel y lápiz.
  3. **Bloque 1 (1–25):** Preguntas fáciles y medias.
  4. **Bloque 2 (26–50):** Preguntas medias y altas (con soporte visual de imágenes cuando proceda).
  5. **Botón de entrega:** `"📄 Entregar y Corregir Examen"`.
  6. **Panel de Resultados (visible solo al entregar):**
     * Nota final sobre **10** (con dos decimales) y total de aciertos sobre **50**.
     * Tiempo total empleado.
     * Botón `"🔄 Reiniciar Examen (Nuevas Preguntas)"` que restablece el reloj, desbloquea campos y selecciona una nueva combinación aleatoria de 50 preguntas del banco de 100.
     * Desglose pregunta por pregunta indicando en verde los aciertos y en rojo los fallos, mostrando la respuesta del alumno, la respuesta correcta y una **explicación pedagógica paso a paso**.

## 2. Flujo de Trabajo al Ejecutar esta Skill

1. **Confirmar parámetros:** Verificar asignatura, unidad/tema, editorial de referencia y carpeta de imágenes (si el usuario la proporciona).
2. **Investigar/estructurar contenidos:** Alinear el banco de 100 preguntas con el currículo de 5.º de Primaria de la CAM.
3. **Generar el archivo HTML del examen:** Escribir el código completo y funcional siguiendo todas las reglas anteriores, sin dejar marcadores ni listas incompletas.
4. **Actualizar `index.html` (si se solicita o existe):** Añadir la tarjeta correspondiente en la sección de la asignatura apuntando al nuevo archivo `.html`.