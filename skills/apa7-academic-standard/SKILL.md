---
name: apa7-academic-standard
description: >-
  Estándar integral de maquetación, formato editorial y citación bajo la 7.ª edición de las Normas APA (American Psychological Association, 2020). Especializado en jerarquía de 5 niveles de títulos, tipografía académica en negro estricto (#000000), márgenes de 2.54 cm, interlineado doble (2.0), sangría de 1.27 cm, tablas científicas sin líneas verticales, figuras normalizadas, citas autor-fecha y referencias con sangría francesa e integración dinámica con Zotero (CSL apa.csl).
---

# Normas APA 7.ª Edición: Formato Editorial y Redacción Académica

Esta habilidad proporciona el marco normativo completo, técnico y automatizado para redactar, estructurar, maquetar y auditar manuscritos académicos, tesis, artículos científicos e informes técnicos bajo las directrices oficiales del **Publication Manual of the American Psychological Association (7th Edition, 2020)**.

---

## 1. Parámetros Generales de Página y Tipografía

En APA 7, el diseño del documento busca legibilidad y sobriedad académica absoluta:

### A. Tipografías Permitidas y Tamaños
| Tipo de Fuente | Fuente | Tamaño Oficial | Uso |
| :--- | :--- | :---: | :--- |
| **Con Serifa** | **Times New Roman** | **12 pt** | Recomendado en ciencias médicas, sociales y libros formales |
| Con Serifa | Georgia | 11 pt | Alternativa editorial |
| Con Serifa | Computer Modern normal | 10 pt | Matemáticas / LaTeX |
| **Sin Serifa** | **Arial** | **11 pt** | Recomendado en reportes técnicos y presentaciones |
| Sin Serifa | Calibri | 11 pt | Estándar moderno de Microsoft Word |
| Sin Serifa | Lucida Sans Unicode | 10 pt | Accesibilidad visual |

> [!IMPORTANT]
> **Regla de Color Único:** En APA 7 **todos los títulos, subtítulos, encabezados y texto corrido van en color NEGRO AUTOMÁTICO (`#000000` / `w:color w:val="000000"`)**. Está estrictamente prohibido usar colores decorativos (como azul, verde o gris) en títulos o números de sección.

### B. Márgenes, Interlineado y Sangría
1. **Márgenes:** Exactamente **2.54 cm (1 pulgada)** en los cuatro bordes (superior, inferior, izquierdo, derecho).
2. **Interlineado:** **Doble espacio estricto (2.0)** en todo el manuscrito, incluidos títulos, citas en bloque y referencias. NUNCA agregar espacio adicional antes o después de párrafos.
3. **Sangría de Párrafo:** **1.27 cm (0.5 pulgadas)** en la primera línea de cada párrafo del cuerpo (mediante tabulación o formato de párrafo).
4. **Alineación:** **Alineado a la izquierda con margen derecho irregular** (sin justificar), salvo requerimiento explícito institucional.
5. **Numeración de Página:** Esquina superior derecha (*header*), con números arábigos (1, 2, 3...) desde la portada.

---

## 2. Jerarquía Oficial de los 5 Niveles de Títulos (Headings)

APA 7 prescribe con precisión milimétrica la presentación de cada nivel jerárquico:

```text
Nivel 1:       Centrado, Negrita, Cada Palabra con Mayúscula Inicial (Title Case)
               El texto comienza en un nuevo párrafo con sangría de 1.27 cm.

Nivel 2:       Alineado a la Izquierda, Negrita, Cada Palabra con Mayúscula Inicial
               El texto comienza en un nuevo párrafo con sangría de 1.27 cm.

Nivel 3:       Alineado a la Izquierda, Negrita y Cursiva, Cada Palabra con Mayúscula Inicial
               El texto comienza en un nuevo párrafo con sangría de 1.27 cm.

Nivel 4:       Alineado con Sangría de 1.27 cm, Negrita, Mayúscula Inicial, Termina con Punto. El texto continúa en la misma línea.

Nivel 5:       Alineado con Sangría de 1.27 cm, Negrita y Cursiva, Mayúscula Inicial, Termina con Punto. El texto continúa en la misma línea.
```

### Tabla Resumen de Niveles APA 7:
| Nivel | Formato Tipográfico | Color | Sangría | Continuación del Texto |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Centrado + **Negrita** + Title Case | Negro (`#000000`) | Sin sangría | Nuevo párrafo (con sangría 1.27 cm) |
| **2** | Izquierda + **Negrita** + Title Case | Negro (`#000000`) | Sin sangría | Nuevo párrafo (con sangría 1.27 cm) |
| **3** | Izquierda + ***Negrita y Cursiva*** + Title Case | Negro (`#000000`) | Sin sangría | Nuevo párrafo (con sangría 1.27 cm) |
| **4** | Izquierda + **Negrita** + Title Case + **Punto.** | Negro (`#000000`) | Con sangría 1.27 cm | Continúa en la misma línea |
| **5** | Izquierda + ***Negrita y Cursiva*** + Title Case + **Punto.** | Negro (`#000000`) | Con sangría 1.27 cm | Continúa en la misma línea |

---

## 3. Tablas y Figuras Científicas en APA 7

### A. Anatomía de una Tabla APA 7
1. **Número de Tabla:** En **Negrita**, alineado a la izquierda arriba: `Tabla 1`
2. **Título de Tabla:** En la siguiente línea a doble espacio, en *Cursiva*, alineado a la izquierda, con mayúsculas iniciales, sin punto final: `*Prevalencia de Manifestaciones Orales en Pacientes Pediátricos*`
3. **Cuerpo de Tabla:**
   * **Líneas permitidas:** Solo tres líneas horizontales principales (borde superior de tabla, borde inferior de la fila de encabezados y borde inferior de la tabla).
   * **Prohibición estricta:** **CERO líneas verticales**. NUNCA usar rejillas completas de celdas.
4. **Nota de Tabla:** Debajo de la tabla, con la palabra `*Nota.*` en cursiva: `*Nota.* Datos obtenidos de historias clínicas hospitalarias (n = 150).`

### B. Anatomía de una Figura APA 7
1. **Número de Figura:** En **Negrita**, alineado a la izquierda arriba: `Figura 1`
2. **Título de Figura:** En la siguiente línea en *Cursiva*: `*Diagrama de Flujo Metodológico PRISMA 2020*`
3. **Imagen / Gráfico:** Centrado, resolución mínima de 300 DPI.
4. **Nota de Figura:** Al pie de la figura: `*Nota.* Adaptado de Page et al. (2021).`

---

## 4. Sistema de Citación en el Texto (Autor-Fecha)

### A. Reglas de Autores en Citas
| Tipo de Autor | Primera Cita en Texto (Paréntesis) | Cita Narrativa |
| :--- | :--- | :--- |
| **1 Autor** | `(Gómez, 2023)` | `Gómez (2023)` |
| **2 Autores** | `(Gómez & Pérez, 2023)` | `Gómez y Pérez (2023)` |
| **3 o más Autores** | `(Gómez et al., 2023)` *(desde la 1.ª cita)* | `Gómez et al. (2023)` *(desde la 1.ª cita)* |
| **Autor Corporativo (con sigla)** | `(Organización Mundial de la Salud [OMS], 2022)` | `Organización Mundial de la Salud (OMS, 2022)` |
| Citas subsecuentes con sigla | `(OMS, 2022)` | `OMS (2022)` |

### B. Citas Textuales Directas
* **Menos de 40 palabras:** Se incorporan dentro del párrafo entre comillas dobles, añadiendo el número de página al final:
  > *Gómez et al. (2023) señalaron que "el tratamiento ortodóncico temprano previene alteraciones esqueléticas severas" (p. 45).*
* **40 palabras o más (Cita en Bloque):**
  * Bloque independiente que inicia en nueva línea.
  * Todo el bloque lleva sangría izquierda de 1.27 cm (0.5 in).
  * Sin comillas, a doble espacio.
  * El punto final va antes del paréntesis de la cita: `...resultado satisfactorio. (Gómez, 2023, pp. 112-113)`

---

## 5. Lista de Referencias en APA 7

1. **Título:** La sección se titula **Referencias**, centrada y en negrita (Nivel 1).
2. **Sangría Francesa (*Hanging Indent*):** La primera línea de cada referencia inicia al margen izquierdo; las siguientes líneas llevan sangría de **1.27 cm (0.5 in)**.
3. **Orden Alfabético:** Orden estricto por el apellido del primer autor.
4. **Hasta 20 autores:** Se listan todos los autores antes de usar puntos suspensivos.
5. **Formato de Enlace DOI / URL:** Siempre como hipervínculo activo con prefijo `https://doi.org/...`. NUNCA incluir texto como "Recuperado de" a menos que se requiera fecha de consulta para contenido dinámico.

### Plantillas Estándar de Referencias:
* **Artículo de Revista:**
  > Author, A. A., & Author, B. B. (Year). Title of the article. *Title of the Periodical*, *Volume*(Issue), pp–pp. https://doi.org/xx.xxx/yyyy
* **Libro Completo:**
  > Author, A. A. (Year). *Title of work: Capital letter also for subtitle* (Edition). Publisher. https://doi.org/xx.xxx/yyyy
* **Capítulo de Libro Editado:**
  > Author, A. A. (Year). Title of chapter. In E. E. Editor (Ed.), *Title of book* (pp. xx–xx). Publisher. https://doi.org/xx.xxx/yyyy

---

## 6. Integración con Zotero en Word para APA 7

Esta habilidad opera en conjunto con el motor `scripts/zotero_word_engine.py`:
* **Estilo CSL:** `apa.csl` (*American Psychological Association 7th edition*).
* **Campo Dinámico:** En lugar de números entre corchetes, inyecta `(Autor, Año)` o `Autor (Año)` como campos interactivos `w:fldSimple` con la instrucción `ADDIN ZOTERO_ITEM`.
* **Conmutación Instantánea:** Si un manuscrito está en Vancouver, el motor puede reconvertir todas las citas a APA 7 sin perder los identificadores únicos de Zotero.
