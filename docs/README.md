# Exámenes interactivos de Primaria

Abre [el portal](../index.html) para seleccionar la pestaña de 5.º o de 2.º de
Primaria. La pestaña de 2.º está preparada para añadir actividades, sin exámenes
publicados todavía. Los enlaces `index.html#quinto` e `index.html#segundo` abren
directamente cada curso.

## Organización

- `index.html`: única página y único archivo de contenido en la raíz.
- `html/quinto_primaria/`: exámenes y trabajos HTML de 5.º.
- `img/quinto_primaria/`: imágenes JPG, JPEG y PNG, agrupadas por asignatura y
  unidad. Las fotos originales de Sociales se conservan en `sociales/originales/`.
- `docs/`: documentación, temarios y distribución de preguntas.
- `docs/quinto_primaria/`: documentos PDF de 5.º.
- `.github/` y `.gitignore`: configuración del repositorio, que permanece en la raíz.

Las páginas son estáticas y no requieren compilación. Al añadir material de 2.º,
usa `html/segundo_primaria/` e `img/segundo_primaria/` y añade su tarjeta al panel
`segundo` del portal. No se crean enlaces a actividades que todavía no existen.

Desde una página de `html/quinto_primaria/`, el enlace de vuelta es
`../../index.html#quinto` y las imágenes usan `../../img/quinto_primaria/`.
Los enlaces entre páginas del mismo curso conservan solo el nombre del archivo.
No cambies el directorio de publicación de Cloudflare Pages: el portal sigue en
la raíz.