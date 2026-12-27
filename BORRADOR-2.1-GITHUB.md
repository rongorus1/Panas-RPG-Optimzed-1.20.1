# Panas RPG 2.1 — borrador para GitHub

**Estado:** export ZIP 2.1 y RAR manual creados localmente; sin publicación ni instalación limpia comprobada. Basado en el release manual 2.0.0 (246 JAR), el registro de OpenCode y la instancia principal del 15/11/2026. Revisar `VALIDATION-2.1.md` antes de incorporarlo a `CHANGELOG.md`.

## Añadido

- 43 JAR presentes en la instancia y ausentes del RAR 2.0.0: 36 incorporaciones de contenido y utilidades registradas por OpenCode, cinco módulos adicionales de compatibilidad EMF, más Hands-On Delight y Diegesis. El total local y el ZIP de CurseForge corresponden a 289 JAR. **El RAR manual de GitHub contiene 288** porque omite 3D Skin Layers; incluye 42 JAR más que el RAR 2.0.0. Lista exacta del delta de instancia en `INVENTARIO-2.1-MODS-NUEVOS.md`.
- Exploración ampliada con nuevas estructuras, arqueología, brújulas, criaturas y aeronaves; ambientación y cooperación con música, señales de actividad, chat visual y mejoras de interacción.
- Cuatro misiones locales en los capítulos existentes: Create (mecanismo de precisión y ensamblaje), cocina interactiva con Hands-On Delight, Fish and Chips de Aquaculture Delight y reconocimiento con Immersive Aircraft. La estructura estática queda en 14 capítulos y 187 misiones; se conservaron los IDs anteriores.
- Datapacks locales `panas-fix-recetas.zip` y `panas-libro.zip`: correcciones puntuales de datos y receta para recuperar la Guía de Supervivencia. No equivalen a una limpieza completa de errores del log.

## Ajustado en la instancia

- Structurify tiene prevención de solapamiento, modificador global y ajustes de torres. Afecta solo a generación futura; densidad y coste de creación del mundo aún sin medir.
- Better Looting recoge con **H**; **F** conserva el intercambio de mano. La asignación JourneyMap de centrar mapa quedó vacía. Este mapa de teclas es local: debe incluirse y probarse en el futuro export si se quiere distribuir.
- Configuración local de Aquamirae para no sustituir el panorama del menú y `loading.png` convertido a PNG válido. Resultado visual pendiente de comprobar en el paquete final.
- Libro local con novedades y ruta de primeros 30 minutos en páginas; comparar contra el libro distribuido en 2.0.0 antes de anunciar páginas como nuevas en 2.1.

## Validación y límites

- La comprobación estática de FTB Quests encontró 701 IDs, sin duplicados ni dependencias sin resolver. El último log cargó 183 misiones **antes** de estas cuatro ediciones: falta comprobar las 187 en juego y en cooperativo.
- Siguen pendientes incidencias de recetas, loot y avances observadas en el log. No afirmar que todo el contenido está saneado.
- El ajuste de memoria/GC del equipo del autor y la configuración de estructuras no demuestran mejora de arranque, FPS o TPS en un equipo de 8 GB.
- El cambio de visibilidad de mochila en Curios se hizo en los datos de un jugador; no describirlo como arreglo global.
- Touch’n Motion, Immersive Weathering y Shoulder Surfing son propuestas de prueba; no forman parte de la instancia 2.1 actual.
- El ZIP 2.1 quedó limpio de los 52 respaldos/vistas previas de FancyMenu: la auditoría estructural reporta 0 FAIL y 0 WARN. El RAR manual incluye 288 JAR y 14 resource packs; omite 3D Skin Layers por la restricción de redistribución de su autor. El ZIP de CurseForge lo mantiene mediante manifest. Comprobar una instalación limpia y revisar el perfil de hojas exportado.
- Si se publica el RAR por GitHub, explicar cómo obtener 3D Skin Layers por separado y revisar las licencias de los resource packs.
