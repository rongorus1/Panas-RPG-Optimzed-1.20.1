# Borrador de cambios — Panas RPG 2.0.0

**Estado:** borrador para revisión; no publicar todavía. La rama del repositorio ya contiene cambios locales ajenos a este borrador (`CHANGELOG.md`, `CHANGELOG-CURSEFORGE.md`, `README.md`, `BORRADOR-1.9.3.md`, `VALIDATION-2.0.0.md` y `tools/`). No se modificaron ni se incluyeron aquí automáticamente.

## Propuesta para GitHub

### Added
- 36 mods de contenido, estructuras, comodidad y juego cooperativo para Minecraft 1.20.1 Forge.
- Ruta Patchouli de primeros 30 minutos para controles, clases, comida, economía y Create, enlazada desde el onboarding de FTB Quests.
- Guía de novedades 2.0, controles y orden de paquetes de recursos actualizado a la instancia.
- Receta Paxi para recuperar el libro de supervivencia.

### Changed
- Ajustes Structurify para evitar solapamientos, modificar la densidad global y acercar las torres de Born in Chaos; efecto limitado a chunks nuevos y pendiente de medición.
- Limpieza de atajos, con K para Puffish Skills y F10 para recarga de shaders; recuento actual observado: 120 teclas activas.
- Resource packs: orden actual documentado en Patchouli; ambos packs panas-hojas siguen seleccionados y su resultado visual debe revisarse.

### Fixed
- Cuatro recetas vanilla recuperadas; dos loot tables y dos loot modifiers corregidos mediante `panas-fix-recetas`.
- Icono de la entrada de Patchouli y del avance de Ambusher sustituidos por items válidos, conservando el ID del avance.
- Errores de receta/botín adicionales del último log por revisar antes de afirmar que los datos están saneados.
- Ajuste individual de render de Curios para mochila en el mundo revisado; confirmar si se incluye en distribución (NBT de jugador no es cambio global de pack).

### Performance and validation
- Se midió una sesión local, pero no existe comparación A/B en el portátil de 8 GB. No afirmar que G1/10 GB haya eliminado pausas o acelerado creación de mundos.
- Arranque, entrada y guardado de Mundo nuevo observados; validar export limpio, recetas, guía, packs y multiplayer antes de release.

## Borrador ampliado para CurseForge

Panas RPG 2.0.0 amplía la exploración, las estructuras y las actividades cooperativas con 36 incorporaciones compatibles con 1.20.1 Forge. El libro Patchouli guía a los nuevos jugadores por sus primeros pasos y ahora documenta controles, progresión, contenido y el orden de los packs de recursos. Se añadieron ajustes de estructuras para chunks nuevos y correcciones de datos mediante Paxi.

La actualización incluye un perfil opcional de hojas, ajustes de atajos y utilidades para el juego en grupo. El rendimiento de creación de mundos en equipos modestos sigue pendiente de una prueba comparativa en el equipo de referencia. Antes de distribuir, se deben resolver los errores de recetas y botín todavía presentes, revisar licencias de resource packs y comprobar el ZIP limpio en una instancia nueva.

## No incluir como hecho hasta validación

- «Sin conflictos», «datos saneados», «eliminado el lag» o «casi el doble de estructuras» como resultado medido.
- Cuatro mods de render supuestamente desactivados: los cuatro están activos en la instancia actual, por lo que se excluye su retirada de este borrador.
- Resultado visual final de hojas; hay dos packs de hojas seleccionados a la vez.
- Corrección universal de la mochila: el cambio observado es específico de datos de un jugador.
- Cierre definitivo de R14/R15: el log sigue registrando loot tables y recetas inválidas.

**Versión/estado del release:** verificar contra GitHub, CurseForge y export local antes de renombrar candidato o publicar. Este documento es solo propuesta editorial.
