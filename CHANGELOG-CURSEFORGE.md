# Panas RPG — Changelog para CurseForge

Versión extensa para la página del proyecto. El archivo corto para GitHub está en `CHANGELOG.md`.

---

# Panas RPG 2.2 — Expediciones de la Forja, ForgeRust oficial y estabilidad

**Minecraft:** 1.20.1 · **Forge:** 47.4.10 · **Java:** 17
**Mods:** 288 JAR del pack + **ForgeRust 1.1.1 oficial** como dependencia de CurseForge (289 en la instancia) · **Fecha:** 02/01/2027

## ⚒️ Fase IX — Expediciones de la Forja (10 misiones nuevas)

La Fase IX suma **10 misiones** (7 principales y 3 opcionales) y el modpack llega a **197 misiones en 14 capítulos**. Completa «Mapa de la expedición» para desbloquear «Carta de la Forja».

- 📜 **Carta de la Forja:** entrega un libro y 4 hojas de papel. Recompensa: 16 antorchas.
- 🏕️ **Campamento de salida:** prepara una fogata, una cama blanca y un cofre. Recompensa: 4 monedas de hierro.
- 🍚 **Provisiones entregadas:** 8 raciones de arroz cocido y 2 Fish and Chips de Aquaculture Delight. Recompensa: 6 monedas de hierro.
- 🚉 **Estación de partida:** una estación de vías (`create:track_station`) y un horario (`create:schedule`). Recompensa: 6 monedas de hierro.
- 🏖️ **La costa en el mapa:** visita una playa. Requiere «Provisiones entregadas» y «Estación de partida». Recompensa: 4 monedas de hierro.
- 🪶 **Rastro arqueológico:** limpia hallazgos con el cepillo y entrega 2 fragmentos de Better Archeology. Recompensa: 8 monedas de hierro.
- 🛟 **Rescate del equipo** *(opcional)*: confirma un rescate en equipo. Recompensa: 8 antorchas.
- 🗺️ **Hallazgo de regreso:** mapa y 2 fragmentos de artefacto de Better Archeology. Recompensa: 10 monedas de hierro.
- 🤝 **Mercado entre panas** *(opcional)*: confirma un intercambio con tu equipo. Sin monedas.
- 🎪 **Feria de oficios** *(opcional)*: Precision Mechanism de Create, Novice Spell Book de Ars Nouveau y 4 arroz cocido. Recompensa: 8 monedas de hierro.

En total, las misiones nuevas reparten hasta **46 monedas de hierro** y **24 antorchas** por jugador. Se mantienen los 14 capítulos y todos los IDs anteriores.

## 🐛 Correcciones de compatibilidad

- **AllTheLeaks 1.1.6 (antes 1.1.4):**
  - `preventSearchIgnoredItems: false` evita el mixin incompatible sobre `ElementSearch` de JEI.
  - `skipMods: ["entity_model_features"]` excluye el parche de AllTheLeaks que buscaba una clase inexistente en EMF 3.3.12 (EMF sigue activo).
  - Se conserva `ingredientDedupe: false` (el crash de mochilas de 1.9.4) y `resourceLocationDedupe: true`.
- **ModernFix 5.27.91:** se retiró la anulación `mixin.perf.clear_mixin_classinfo=true`; vuelve a su valor por defecto (`false`). Desaparece la excepción de metadatos de `LuaException` de ComputerCraft. Se conservan `deduplicate_location`, `dynamic_resources` y `faster_item_rendering`.
- **JEI 15.74.0.227:** `tooltipSearchMode = DISABLED` deja de indexar el texto de las descripciones emergentes. En la prueba con los mismos 28.175 ingredientes, el índice diferido pasó de **12.520 ms a 335 ms** (12,5 s → 0,3 s de trabajo en esa fase de carga; no es un ahorro de CPU en reposo). La búsqueda por nombre, mod y etiqueta y las recetas (R/U) siguen funcionando; solo se pierde la búsqueda por texto de descripciones.

## 🧯 Estabilidad: crashes y avisos corregidos (02/01/2027)

- **Crash «Exception ticking world» (`InjectionError: LVT in StructureTemplate::m_230328_`).** Al generar un `NbtDungeon` de Repurposed Structures, el mixin `placeInWorld_loadBlockEntity` de Structure Gel API fallaba al capturar las variables locales. Causa: **Structure Layout Optimizer 1.0.11** usa el azúcar `@Local` de **MixinExtras 0.4.1** (que trae empaquetado) sobre `StructureTemplate.placeInWorld`, mientras **ForgeRust 1.1.1** trae **MixinExtras 0.5.0**: Mixin no podía cargar la clase generada `LocalRefImpl` (`ClassNotFoundException`) → `NullPointerException` en `MixinVerifier` → `LVT ... Expected Iterator / Found StructureBlockInfo` → crash del servidor integrado (informes `crash-2027-01-02_08.54.02-server.txt` y `09.06.37-server.txt`). **Arreglo:** se retira **Structure Layout Optimizer** (JAR y `structure_layout_optimizer.jsonc`); actualizar a 1.0.12 no sirve porque sigue empaquetando MixinExtras 0.4.1. Verificado cargando y guardando el mundo sin errores nuevos.
- **Worldgen paralelo de ForgeRust.** `parallelWorldGen = false` en `config/forgerust-common.toml`: con el worldgen paralelo activo, la primera carga de `StructureTemplate` podía ocurrir en hilos ForkJoin y disparar el mismo fallo de LVT. Se mantienen las demás optimizaciones de ForgeRust (ruido/clima/acuífero, carga de regiones, compactación de chunks fríos, `adaptiveG1HeapUncommit`, `dfuBoundedCacheCap`, `entityContactCheckSkip`, etc.).
- **Aviso `[ForgeRust SafeGuard] Archive Byte-Array Deduplicator`.** ForgeRust 1.1.1 intentaba leer con `Unsafe.objectFieldOffset` un campo del *record* `UnionFileSystem$EmbeddedFileSystemMetadata`, y Java 17 lanza `UnsupportedOperationException: can't get field offset on a record class`; el SafeGuard apagaba la función y lo avisaba en el chat. **Arreglo:** `archiveByteDeduplication = false` (la función ya quedaba desactivada; así no aparece el aviso).
- **Aviso `[ForgeRust SafeGuard] JEI Deferred & Compact Search`.** `jeiLoadingMode = "BACKGROUND_WARMUP"` lanzaba una segunda carga de JEI 4 s después del login, en paralelo con **JEAsync**; la segunda pasada chocaba con la primera (`create:automatic_shapeless` ya registrado; `SmithingTransformRecipe` ya tenía extensión → `IllegalArgumentException`), el SafeGuard desactivaba la función y la carga de JEAsync se quedaba con plugins saltados (`jei:minecraft`, `sophisticatedbackpacks:default`, `create:jei_plugin`, `railways:jei_plugin`, `create_enchantment_industry:jei`). **Arreglo:** `jeiLoadingMode = "VANILLA"` en `config/forgerust-client.toml`; JEI queda solo en manos de JEAsync.
- **Nota conocida (sin crash):** el mixin `forgerust.compat.mixins.json:RecipeManagerInternalMixin` no consigue inyectar en `RecipeManagerInternal` de JEI 15.74 (`InvalidInjectionException`, WARN); el resto de ForgeRust funciona normal.

## ⌨️ Teclas

- **Ars Nouveau — abrir libro:** `C` → `H`
- **Better Looting — recoger:** `H` → `C`
- **FTB Quests — abrir misiones:** sin tecla → `U`
- **Wall Jump — salto en pared:** sin tecla → `Shift izquierdo`
- **Se liberan:** Ponder (`W`), TrashSlot alternar (`T`) y borrar todo (`Shift+Borrar`), JourneyMap waypoint a pantalla completa (`B`) y chat a pantalla completa (`C`), y la selección de shaders de Oculus (`O`).
- **`toggleSprint`:** activado (correr se alterna con una pulsación, sin mantener).
- *Nota:* `U` coincide con «JEI — mostrar usos» y `Shift izquierdo` con agacharse/Jade/JEI; si te molesta, reasígnalas en Controles.

## 🎨 Ajustes gráficos

- **Embeddium:** `leaves_quality` FAST → **FANCY** (hojas con transparencia), `use_fog_occlusion` true → **false**; se mantienen `chunk_builder_threads` en automático, `weather_quality` FAST y `cpu_render_ahead_limit` 3.
- **`mipmapLevels`:** 4 → **2**.
- **Packs de recursos activos:** se quitaron `panas-hojas-hd.zip` y `naturalist:custom_spawn_eggs`; se **re-añadió `panas-hojas-fast-cutout.zip`** (hojas HD transparentes en Gráficos Rápidos, ya activo el 17/11) detrás de `panas-hojas.zip`. Lista actual: Enchantment Glows, HIDYKs REALM (+ compat EatingAnimation), HyperPunchy, Punchy refined, FreshAnimations, Nautilus3D, panas-hojas, **panas-hojas-fast-cutout**, LANOSTRYs JOURNEY.
- **Shaders (Oculus):** activado **Sildur's Vibrant Shaders v1.52 High-MB** (`enableShaders=true`, `maxShadowRenderDistance=6`, `colorSpace=SRGB`).
- **Guía de Supervivencia (Patchouli):**
  - Nueva entrada «Guía de las fases» (14 fases, 15 páginas) con la Fase IX y la ruta «Expediciones de la Forja», y página «Ruta de la Forja» en «Expediciones y Cooperación» (8 páginas).
  - **Versión del libro actualizada de 2.0.0 a 2.2.0** en `patchouli_books/guia_supervivencia/book.json` (`macros.version`); la portada, Créditos, Controles y los avisos de reporte ya muestran «Panas RPG 2.2.0».

## ⚙️ ForgeRust 1.1.1 oficial (Forge 1.20.1) — créditos, licencia y configuración

- **Original:** **ForgeRust**, de **ASTROBLASE / ASTRO** — <https://www.curseforge.com/minecraft/mc-mods/forgerust> (proyecto CurseForge `1818811`) · licencia **All Rights Reserved**.
- **Versión oficial usada:** `forgerust-1.1.1-mc1.20.1-forge.jar` (archivo CF `10797292`, 01/01/2027, 3.877.990 bytes, SHA-256 `9334891e0a731d1cef152f9f327c8333802951caa1cd31a931580a07df3d76c8`), para Minecraft 1.20.1 / Forge 47.x. **Sustituye al porte no oficial fr05** que solo se usó como prueba local; el fr05 se retiró de la instancia.
- **Distribución:** por su licencia All Rights Reserved **no se empaqueta el JAR**: en CurseForge se añade como **dependencia obligatoria del proyecto 1818811** (y en GitHub se descarga desde CurseForge). En la instancia de pruebas está instalado el JAR oficial.
- **Qué aporta en este pack (según su log):** runtime nativo Rust (`NATIVE_ACTIVE`, AVX2), generación de mundo y carga de regiones aceleradas, compactación de chunks fríos, G1 adaptativo, `archiveByteDeduplication`/`dfuBoundedCacheCap` (desactivada la primera por el bug del record), culling de hojas (`HOLLOW`), caché de texto, culling temprano de ítems/orbes, caché temporal de sombras para Iris/Oculus, replay de block entities en Iris, Hi-Z compute, culling frustum AVX2, puente de visibilidad de secciones de Embeddium, salto de clima en interiores y throttle de ticks lejanos.
- **Autodetecciones (cooperación con lo existente):** su renderizador de terreno se aparta con Embeddium/Oculus (`Detected competing terrain/shader renderer(s)`), su `RenderOcclusionCuller` se aparta con EntityCulling, omite mixins de PoseStack (Embeddium), de entidades (Radium) y 1 de worldgen en conflicto. Ningún mixin de ForgeRust aparece en la lista «tainted» de Embeddium.
- **Configuración aplicada:**
  - `config/forgerust-common.toml`: `parallelWorldGen = false`, `archiveByteDeduplication = false`; el resto en sus valores por defecto (`worldgen.enabled=true`, `fastRegionCodec`, `parallelRegionRead`, `fastChunkDecode`, `adaptiveChunkStream`, `coldChunkCompaction`, `adaptiveG1HeapUncommit`, `dfuBoundedCacheCap`, `entityContactCheckSkip`, `batchTrackerBroadcasts`).
  - `config/forgerust-client.toml`: valores por defecto (culling de hojas `HOLLOW`, text cache, orb/item cull, `irisShadowCache`, `gpuHiZEntityCulling`, `terrainSectionVisibilityCulling`, etc.) con `jeiLoadingMode = "VANILLA"`.
- **Memoria (flags JVM en `instance.cfg`):** `-XX:MinHeapFreeRatio=15 -XX:MaxHeapFreeRatio=25 -XX:+G1PeriodicGCInvokesConcurrent -XX:G1PeriodicGCInterval=30000` (añadidos a `-XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200`). Hacen que G1 devuelva RAM a Windows cada 30 s y mantenga el heap comprometido alrededor de 4 GB en vez de crecer a 8 GB con los valores por defecto de ForgeRust (40/70 y 5 min). `Xms=4096` / `Xmx=10240`.
- **Rendimiento medido (misma escena, 1900×1000, tope 120 FPS, Sildur's Vibrant, RTX 5060 / Ryzen 7 5700X):**
  - Pack con el porte fr05: 112–120 FPS, GPU 80–86 %, 3,7–3,9 GB usados, 4,5 GB asignados.
  - ForgeRust 1.1.1 oficial (defaults): 120 FPS (tope), GPU 49–51 %, heap asignado 8,2 GB.
  - Configuración combinada + flags de memoria: 120 FPS (tope), GPU 43–60 %, RAM 3,97–4,37 GB, heap asignado 5,65 GB y bajando a ~4 GB con el GC periódico.
  - Conclusión: la carga de GPU cae a la mitad manteniendo el tope de 120 FPS; los flags devuelven el uso de RAM al nivel del fr05.

## 📦 Mods y notas

- **288 JAR de mods** en el pack: los 289 de 2.1 con **AllTheLeaks 1.1.4 → 1.1.6** y **sin Structure Layout Optimizer 1.0.11** (retirado por el crash de `StructureTemplate`). **ForgeRust 1.1.1 oficial** no se empaqueta: se añade como dependencia de CurseForge (proyecto `1818811`). En la instancia de pruebas: 289 JAR (288 + ForgeRust).
- Si actualizas desde 2.1: descarga también ForgeRust 1.1.1 desde CurseForge (y, si lo tenías, borra `structure_layout_optimizer-forge-1.0.11.jar` y su config; no instales el porte fr05).
- No hace falta mundo nuevo: misiones, progreso y puntos se conservan.
- **Pendiente antes de publicar:** validar la Fase IX con dos jugadores (entregas, cobro individual y reintentos) y añadir ForgeRust como dependencia en el manifiesto de CurseForge.
- Las pruebas experimentales de port a 1.21.1 (NeoForge/Antimatter) no forman parte de esta versión 2.2 y no se publican.

---

# Panas RPG 2.1 — Expediciones, cocina y cooperación

**Minecraft:** 1.20.1 · **Forge:** 47.4.10 · **Java:** 17

**Archivo CurseForge:** `Panas RPG 2.1.zip` · **Estado:** preparado localmente; publicación en CurseForge pendiente.
**Mods:** 289 archivos JAR en la instancia y en la instalación completa desde el manifest (282 proyectos de mods + 7 JAR en overrides). Son 43 más que en el paquete manual 2.0.0.

## 🧭 Más lugares por descubrir

YUNG's Cave Biomes, Bridges, Better End Island y Extras; Moog's End Structures, Structory, Project Vibrant Journeys y Better Archeology amplían la exploración. Deeper and Darker, Enderman Overhaul, Aquamirae, Guard Villagers y Goblin Traders incorporan encuentros. Nature's Compass y Explorer's Compass ayudan a encontrar rutas; Immersive Aircraft ofrece otra forma de viajar.

Structurify incluye ajustes de separación y frecuencia para estructuras en chunks nuevos. Su efecto real en densidad y tiempo de creación de mundo todavía no se ha medido.

## 🍳 Cocina e interacción con los panas

Hands-On Delight y Diegesis añaden interacción directa con la cocina de Farmer's Delight. Immersive Melodies, WATUT, Chat Heads y Chat Animation hacen más visibles las actividades del grupo. Easy Anvils, Easy Magic, Double Doors y Visual Workbench simplifican tareas habituales. Cinco módulos EMF adicionales cubren Core, Create, Carry On, Better Combat y Supplementaries; se suman a los dos que ya tenía la instancia.

También se incorporaron Fast Furnace, Fast Leaf Decay y Fast Paintings. Su presencia no equivale a una mejora de FPS o de generación demostrada.

## 📜 Cuatro misiones nuevas

- **Fase X — Taller de precisión:** preparar un Precision Mechanism y un Mechanical Crafter de Create.
- **Fase XI — Cocina a la vista:** elaborar dos Beef Stew y confirmar manualmente la interacción con Hands-On Delight.
- **Fase XI — Pescado de la costa al plato:** entregar cuatro Fish and Chips de Aquaculture Delight.
- **Fase XIII — Aeronave para explorar:** preparar un Airship y confirmar manualmente un vuelo de reconocimiento.

Se mantienen los **14 capítulos**. La revisión de archivos cuenta **187 misiones y 701 IDs**, sin duplicados ni dependencias rotas. El último log del juego se generó antes de estas cuatro misiones; su carga y sus recompensas en cooperativo aún deben probarse.

## ⚙️ Configuraciones y correcciones

- Dos datapacks Paxi incorporan correcciones puntuales de recetas/datos y una forma de recuperar el libro de supervivencia. Algunos errores de datos del log siguen bajo revisión.
- Better Looting usa **H** para recoger; **F** sigue intercambiando la mano; el atajo «seguir jugador» de JourneyMap está libre. El ZIP incluye estas teclas y los ajustes gráficos seleccionados en la instancia.
- Aquamirae deja de sustituir el panorama de FancyMenu y la imagen de carga tiene formato PNG válido. Revisar el resultado visual tras instalar.

## 📦 Instalación y archivos

Importa `Panas RPG 2.1.zip` en CurseForge o Prism Launcher para que el manifest descargue los proyectos oficiales y aplique los archivos de `overrides`. El ZIP pasó la auditoría estructural con **0 fallos y 0 avisos**; se retiraron 52 respaldos y vistas previas de FancyMenu. Conserva los ajustes gráficos y el orden de resource packs del perfil exportado.

El RAR manual de GitHub tiene una guía propia: algunos archivos de terceros se obtienen por separado desde sus fuentes oficiales por condiciones de redistribución. Antes de dar la versión por validada quedan la instalación limpia, la revisión de resource packs, las cuatro misiones en juego, las recetas y una sesión cooperativa. Los ajustes de RAM del equipo del autor no son recomendación universal para portátiles de 8 GB.

---

# Panas RPG 2.0 — Guía de inicio y menús renovados

**Publicado en CurseForge:** 11 de noviembre de 2026. **JAR del paquete manual de GitHub:** 246.

La versión anterior introdujo la ruta de los primeros 30 minutos en la Guía de Supervivencia, la guía de 14 fases, los perfiles opcionales de hojas y los botones renovados de FancyMenu. Esta sección resume el release publicado; el borrador extenso anterior se conserva en el respaldo local del changelog.

---

Panas RPG v1.9.4 — La cama y el árbol de habilidades

**Fecha de publicación:** 8 de noviembre de 2026
**Estado:** Release
**Mods:** sin cambios respecto a 1.9.2 y 1.9.3

## 🌳 El árbol de habilidades vuelve a abrirse

Desde 1.9.2, pulsar **K** abría el árbol con el mensaje **"Parece que no hay nada por acá…"** y ninguna categoría. No era el mod ni el progreso del jugador: el datapack de las cuatro profesiones no llegaba a cargarse.

### Qué pasaba

Los cuatro `experience.json` de **Ingeniería**, **Cocina**, **Caza** y **Exploración** estaban escritos con el esquema antiguo de Puffish Skills (`conditions` y `parameters`) mientras el datapack se declaraba en formato nuevo (`version: 3`). Puffish Skills 0.19.2 rechazaba el pack al arrancar:

```
Data pack `panas` could not be loaded:
Expected a valid operation type at `type` ...
Unknown variable `pieza` ...
```

El detalle que lo hacía tan confuso: **cuando un datapack falla, el mod descarta la lista completa de categorías**. Por eso no faltaban solo las cuatro profesiones: también desaparecían Combat, Mining, Class Skills y Weapon Skills. La pantalla quedaba vacía aunque esos árboles estuvieran intactos.

### Cómo se arregló

Los cuatro archivos se reescribieron al esquema actual, sin tocar el jar del mod:

- `variables` + `operations` en lugar de `conditions`/`parameters`.
- Operaciones reales de 0.19.2: `get_crafted_item_stack`, `get_smelted_item_stack`, `get_mined_block_state`, `get_broken_block_state`, `get_eaten_item_stack`, `get_tool_item_stack`, `get_killed_living_entity`, `get_max_health` y `get_dropped_experience`.
- El filtro de ítem, bloque y NBT se hace con **`puffish_skills:test`** (con namespace), el mismo que usa el datapack de ejemplo del mod.
- `experience` pasa a expresión o lista de casos, igual que en `default_skill_trees`.

| Oficio | Cómo sube ahora | Techo |
| --- | --- | --- |
| ⚙️ **Ingeniería** | Fabricar y fundir piezas de Create; minar menas sin Toque de Seda | Nivel 30 |
| 🍳 **Cocina** | Comer, cocinar y fundir platos de los tags de cocina | Nivel 30 |
| 🏹 **Caza** | Matar mobs; la XP escala con vida y XP del objetivo | Nivel 30 |
| 🧭 **Exploración** | Pescar, romper bloques naturales, minar menas y fabricar equipo | Nivel 30 |

Además se quitaron dos ids que ya no existen en el pack, `croptopia:dumpling` y `farmersdelight:pumpkin_pie`, del tag `panas:cocina`: de **565 a 563** entradas y sin errores en el log.

### Qué se conserva

- **Los mismos cuatro oficios**, con nivel 30, 1 punto por nivel, 6 nodos y curvas de XP idénticas.
- **Sin respec.** El progreso y los puntos ya invertidos se quedan donde están.
- **Los árboles originales** (Combat, Mining, Class Skills, Weapon Skills) siguen ahí, ahora sí visibles en la misma pantalla.

## 🛏️ La cama vuelve a ser la cama

En 1.9.2, Somnia pedía **20 de fatiga** para dejarte dormir. Si llevabas menos de ocho minutos despierto, la cama te respondía **"You're not tired yet"** y no había forma de pasar la noche. Después, aunque ya podías dormir, Somnia retenía el contador de sueño y simulaba el mundo tick a tick: había que esperar **casi 3 minutos** hasta que amanecía. Para un jugador de Minecraft eso no es una mecánica: es un bloqueo y una pérdida de tiempo.

En 1.9.4:

- **Puedes dormir en cuanto anochece**, con o sin fatiga.
- **La noche pasa como en Minecraft.** `fading = false` deja de retener el contador de sueño, así que Minecraft completa el descanso con su fundido a negro, su amanecer y su despertar de siempre, en unos **5 segundos**. La espera de ~3 minutos desaparece.
- **Puedes dormir con la armadura puesta.** Se acabó tener que desnudarte en plena mazmorra.
- **Dormir ya no reduce la fatiga** (`fatigueReplenishRate = 0.0`). La cama solo pasa la noche; la fatiga se cura con café.
- El **reloj de despertar** queda desactivado (`wakeTimeSelectItem = ""`): el pack vuelve al sueño de Minecraft, sin elegir hora.
- La **ventana de sueño vuelve a ser la de vanilla** (`12542–23460`): solo de noche.
- **En cooperativo se duerme como en vanilla:** tienen que dormir todos, o el porcentaje que marque la gamerule.
- Los **monstruos cerca siguen bloqueando** el descanso, como en Minecraft. Eso no se toca.

### La fatiga ahora es una consecuencia, no un requisito

El contador y los efectos se quedan enteros. Lo que cambia es que ya no te impiden dormir y que dormir no los cura:

- Sube unos **2,5 puntos por minuto**; a los 40 minutos estás al máximo.
- **70:** náuseas cortas.
- **80:** lentitud II.
- **90:** veneno.
- **95:** náuseas permanentes hasta que bajes con café.
- El café de Croptopia (+10), los granos (+6), el chocolate caliente (+8) y el caramelo de café (+5) siguen ayudando.

Dormir está permitido en cuanto anochece, pero ya no reinicia la fatiga: si encadenas días sin café, los efectos se acumulan. Si la beta te resulta incómoda, `enableFatigue = false` en `config/somnia-common.toml` la desactiva sin romper nada más.

## 🎒 Crash de mochilas resuelto

Abrir la página 2 de **"Mochilas, cofres y tuberías"** (o mirar la mochila en JEI) cerraba el juego con:

```
dev.uncandango.alltheleaks.exceptions.ATLUnsupportedOperation:
An Ingredient that contains this itemstack was cached and locked by mod AllTheLeaks,
modifications of ItemStacks in Ingredients are not allowed!
```

No era falta de RAM ni el libro: el heap iba por 2.049 MB de 8.064 MB. Era `AllTheLeaks` con `ingredientDedupe` activo. Sophisticated Backpacks escribe NBT en la mochila para cachear sus ranuras, y esa mochila estaba dentro de un `Ingredient` bloqueado por AllTheLeaks. El propio autor del mod desaconseja esa opción en 1.20.1.

En 1.9.4:

- `"ingredientDedupe": false` en `config/alltheleaks.json`.
- `"resourceLocationDedupe": true` se mantiene: esa sí es segura y sigue ahorrando memoria.

## 📖 Guía actualizada

- **Controles Esenciales** pasa a 10 páginas con **"Ajustes y mobs"**: el botón **Dungeon Configs** (o `Ctrl + K`), qué hace Let Me Despawn y por qué ponerle nombre a un mob lo protege.
- **Descanso y fatiga** se reescribe: la cama funciona en cuanto anochece, la noche pasa con el fundido y el skip normales, la armadura ya no estorba y la fatiga solo se cura con café.
- **34 archivos JSON validados**, sin BOM.

## 🔧 Cambios técnicos

- `config/paxi/datapacks/panas-professions/data/panas/puffish_skills/categories/*/experience.json`: los cuatro archivos migrados de `conditions`/`parameters` a `variables` + `operations` con `puffish_skills:test`, y `experience` como expresión.
- `config/paxi/datapacks/panas-professions/data/panas/tags/items/cocina.json`: fuera `croptopia:dumpling` y `farmersdelight:pumpkin_pie` (565 → 563).
- `config/alltheleaks.json`: `ingredientDedupe` de `true` a `false`.
- `config/somnia-common.toml`: `minimumFatigueToSleep` de `20` a `0`; `sleepWithArmor` de `false` a `true`; `fading` de `true` a `false` (Somnia deja de retener el contador de sueño); `fatigueReplenishRate` de `0.00833` a `0.0` (dormir no cura la fatiga); `wakeTimeSelectItem` de `minecraft:clock` a `""` (reloj de despertar desactivado); `enterSleepStart`/`enterSleepEnd` de `0`/`24000` a `12542`/`23460` (solo de noche); `validSleepStart`/`validSleepEnd` a `24000`/`24000` (ventana de simulación vacía).
- La ventana `validSleep` vacía desactiva la aceleración de Somnia (`isValidSleepTime` es lo único que la habilita): el reloj no se adelanta mientras duermes y el skip lo hace Minecraft con su transición normal.
- No se añaden datapacks: el salto de noche vuelve a ser el de Minecraft.
- `patchouli_books/guia_supervivencia/en_us/entries/controles_esenciales.json`: página nueva y nota de `Ctrl + K`.
- `patchouli_books/guia_supervivencia/en_us/entries/descanso_y_fatiga.json`: 5 páginas reescritas.
- README: problemas conocidos de AllTheLeaks, Let Me Despawn y fatiga actualizados.

## 📦 Instalación

- Actualiza normalmente desde CurseForge o Prism Launcher.
- No hace falta mundo nuevo: los cambios son de configuración y del libro, así que el progreso de misiones y la lectura se conservan.
- **Instalación manual:** en el release de GitHub está `Panas.RPG-1.9.4-Mods.Completo.rar` con todos los mods, configs, quests y guía; descomprime su contenido en `.minecraft`.
- Si arrastras una config vieja de 1.9.2, comprueba los seis valores de `config/somnia-common.toml` y `ingredientDedupe` en `config/alltheleaks.json`; el pack nuevo ya los trae.
- El fix del árbol viaja en `config/paxi/datapacks/panas-professions`. Si actualizas solo `config`, copia esa carpeta completa.

## ⚠️ Si vienes de 1.9.2

Puedes arreglar el crash sin actualizar el pack: abre `config/alltheleaks.json`, pon `"ingredientDedupe": false` y reinicia el juego. Para la cama, actualiza a 1.9.4: en `config/somnia-common.toml` pon `minimumFatigueToSleep = 0`, `sleepWithArmor = true`, `fading = false`, `fatigueReplenishRate = 0.0`, `wakeTimeSelectItem = ""`, la ventana de entrada `12542–23460` y la de simulación `validSleepStart`/`validSleepEnd = 24000`. El árbol de habilidades no se arregla con configs: necesitas los cuatro `experience.json` de 1.9.4.

## ⚠️ Si vienes de 1.9.3

Solo te falta el árbol de habilidades. No cambies configs ni mods: copia `config/paxi/datapacks/panas-professions` de este release (o actualiza el pack completo) y reinicia. Al entrar al mundo, el log debe decir `Data pack 'panas' loaded successfully` y `K` debe mostrar las cuatro profesiones junto a los árboles de siempre.

## ⚠️ Problemas conocidos

- **JEI debe quedarse en 15.74.0.227.** Con `jeasync-mixin 6.2.0` instalado, la build .232 provoca un `VerifyError` al arrancar. No actualices JEI hasta que el mixin se actualice.
- **Resource packs ARR:** el `manifest.json` referencia FreshAnimations, HyperPunchy, Punchy refined, Enchantment Glows, FA+Player e HIDYKs REALM, y el launcher los instala en `resourcepacks/`. Si tu launcher no los descarga por permisos del autor, instálalos a mano.
- **Shaders no incluidos.** Oculus viene instalado, pero no se distribuye ningún shaderpack.
- **`easy_mob_farm` 11.0.0** es la versión soportada.

## ℹ️ Notas

- El libro **no se entrega automáticamente**: sigue saliendo de la misión de inicio.
- Sin cambios de mods: **246 en total**, los mismos 241 de CurseForge y 5 en `overrides/mods` (Clumps, Controlling, Easy Mob Farm, Fabric API, Searchables).
- La versión que muestra la guía sale de `macros.version` en `book.json`, que en esta release es `1.9.4`.

---

Panas RPG v1.9.2 — Cuatro oficios, dragones, cocina y rendimiento

**Fecha de publicación:** 2 de noviembre de 2026
**Estado:** Release

## 🧑‍🌾 Cuatro profesiones de verdad

El pack deja de tener una sola barra de progreso y pasa a tener **cuatro oficios** dentro de Puffish Skills. Se abren con **K**, junto a las pestañas de combate, minería, clase y armas que ya existían.

| Oficio | Cómo sube | Techo |
| --- | --- | --- |
| ⚙️ **Ingeniería** | Fabricar y fundir piezas de Create, y minar menas sin Toque de Seda | Nivel 30 |
| 🍳 **Cocina** | Comer, cocinar y fundir platos de Farmer's Delight, Croptopia, Central Kitchen, Garnished, Nether's Delight, End's Delight y guisos de dragón | Nivel 30 |
| 🏹 **Caza** | Matar mobs; la XP escala con la vida y la XP del objetivo | Nivel 30 |
| 🧭 **Exploración** | Pescar, romper bloques naturales, minar menas y fabricar equipo de viaje | Nivel 30 |

- **1 punto por nivel**, 6 nodos por oficio y curvas de XP pensadas para semanas, no para una tarde.
- **Anti-farm real:** en Caza, 12 muertes en el mismo chunk en 300 segundos dejan de dar XP. Las granjas de zombis no sustituyen a salir al mundo.
- **Sin respec.** Los puntos se quedan donde los pones. Elige el oficio que el grupo necesite y no el que sea más cómodo hoy.
- Las cuatro pestañas nuevas **conviven** con los árboles de otros mods: nada se sobrescribe y el progreso anterior se conserva.

## 🍲 Cuatro cocinas nuevas

La profesión de Cocina ya no vive solo de Farmer's Delight. Se suman cuatro mods verificados uno a uno contra **Create 6.0.8** y **Farmer's Delight 1.3.4**:

| Mod | Versión | Qué aporta |
| --- | --- | --- |
| 🎂 **Create: Central Kitchen** | 1.5.1 | Pasteles, tartas y platos montados con mecánicas de Create. |
| 🥜 **Create: Garnished** | 2.1.7.c | Frutos secos, especias, salsas y comidas exóticas con cultivos propios. |
| 🔥 **Nether's Delight** | 4.0 | Hoglin, strider, guisos y gelatinas del Nether. |
| 🌌 **End's Delight** | 2.6.1 | Carne de dragón, shulker, coro y tés del End. |

- **565 platos y bebidas** en el tag `panas:cocina` (+136 respecto a 1.9.1). Todos dan XP al comerlos, cocinarlos o fundirlos.
- **Cero recetas pisadas:** se compararon las 3.678 rutas `data/` de los cuatro jars contra el resto del pack; ninguna receta comparte ruta.
- **Dependencias limpias:** Forge `[47,48)`, Create 6.0.8 y Farmer's Delight 1.3.4; ningún `modId` duplicado.
- **Hashes verificados:** los cuatro jars se descargaron de su página oficial y se comprobó el SHA1 antes de instalarlos.

## 🐉 FASE XIV — Jinetes de Dragón

Diez misiones cooperativas para el ciclo completo de Saint's Dragons:

- **Encontrar** la especie adecuada en su bioma.
- **Debilitarla** hasta el umbral de agotamiento sin matarla.
- **Domarla** con *Hearty Dragon Meal* y montura.
- **Cepillarla** para escamas y **fabricar** su equipo en el crisol.
- **Criar** con huevos de hembras salvajes y **volar** en formación.

Ninguna misión obliga a matar un dragón: la caza es una decisión, no un paso del tutorial.

## 🏹 Ocho cacerías nuevas en el tablón

El tablón de Bountiful pasa de 43 a **51 contratos**: uno por cada especie de Saint's Dragons, con dificultad y paga acordes a la bestia.

- **Stegonaut** es la entrada: lento, duradero y perfecto para aprender.
- **Ignivorus** es el techo: 450 de vida, aliento de 80 y una última fase que descarga 200 de daño.
- **Nulljaw** no da escama ni huevo, pero su contrato paga bien y su montura es única.

Las recompensas siguen la regla del pack: objeto distintivo del objetivo, entre 1 y 6 diamantes y exactamente 1 manzana dorada.

## 💎 Botín temático en todo el mundo

- **7 tablas nuevas** inyectadas en **334 loot tables** de Dungeons Arise, Cataclysm, YUNG's y Repurposed Structures.
- **4 tablas de tier y 51 funciones de recompensa** reescritas: cada jefe suelta botín acorde a su dificultad y no un premio genérico.
- Los jefes menores dejan de repetir el mismo cofre que un jefe final.
- El botín de estructuras cambia según el tipo de mazmorra y el jefe que la guarda.

## 📖 La guía se pone al día

- **Saint's Dragons pasa de 8 a 13 páginas:** vida, armadura, umbral de doma, comida, hábitat y botín de las ocho especies, más el crisol, los binders y un resumen de qué guardar.
- **"Habilidades y árbol de Skills"** explica la XP exacta de cada oficio, el anti-farm y el ritmo real de subida.
- **Nueva entrada "Descanso y fatiga"** con las cifras de Somnia, los efectos por tramo y cómo desactivarlo.
- **Nueva categoría "Créditos y versión"** con 5 páginas: quién hizo qué, qué versión estás jugando y por qué faltan algunos resource packs. La versión sale de `book.json` y se actualiza sola.
- **"Jefes Vanilla" corregido:** el Wither del pack tiene 500 de vida, embestida de 25 que rompe el escudo 20 segundos, y **no** posee mobs ni usa las fases vanilla. La entrada anterior describía el mod, no la configuración real.

## ☕ Somnia entra en beta

- La fatiga sube unos **2,5 puntos por minuto**; a los 40 minutos estás al máximo.
- Necesitas **20 o más** para dormir y el tiempo corre **×100** mientras duermes.
- Efectos a 70 (náuseas), 80 (lentitud II), 90 (veneno) y 95 (náuseas permanentes hasta dormir).
- **El café ya funciona:** café de Croptopia +10, granos +6, chocolate caliente +8, caramelo de café +5.
- **Es reversible:** `enableFatigue = false` en `config/somnia-common.toml` y desaparece la obligación de dormir sin tocar el resto del mod.

## ⚡ Rendimiento: CPU y RAM bajo control

Esta versión no añade mods de rendimiento nuevos: ajusta los que ya estaban y limpia lo que sobraba.

- **JVM de referencia:** G1GC con pausas objetivo de 100 ms, `G1NewSizePercent=20`, `G1HeapRegionSize=8M` y heap fijo de **4096–8064 MB**. Menos picos de GC y menos basura. Si tu launcher no importa el `instance.cfg`, copia estos valores a mano.
- **`Ixeris`:** desactivado el busy-wait del limitador de FPS. El cliente deja de quemar un núcleo cuando va sobrado de frames.
- **`forge-client`:** el terreno se prepara fuera del hilo principal; bajan los tirones al cargar chunks.
- **`Smooth Boot`:** 10 hilos de carga principal en vez de 15. El arranque sigue rápido sin saturar el CPU.
- **`Embeddium`:** 3 chunks de render-ahead en vez de 4. Un frame más de latencia a cambio de menos CPU y menos stutter.
- **`AllTheLeaks` + `structure_layout_optimizer`:** deduplicación activada en recetas, ingredientes y listas de plantillas de estructura.
- **`servercore`:** caché de chunks ticking y lookups de bioma rápidos. Los mobs pueden aparecer unos bloques al otro lado de una frontera de bioma; no afecta a estructuras.
- **`config/jei` limpio:** se quitaron 11 backups, las carpetas `world/` y `server/` y 1,5 MB de caché de búsqueda. JEI puede regenerar 1–2 backups al arrancar; son inofensivos.

## 🔧 Correcciones

- **Calendario cooperativo:** el anuncio de nuevo día muestra el día real y recuerda que el tablón de caza sigue abierto.
- **Recompensas de jefe:** eliminado `panas_boss_rews.json`, un archivo huérfano que ya no se cargaba, y consolidado todo en `panas_boss_rews_v2.json`.
- **Libro:** los 34 JSON validan sin errores; los renders siguen siendo nativos de Patchouli, sin capturas.

## ⚠️ Problemas conocidos

- **JEI debe quedarse en 15.74.0.227.** Con `jeasync-mixin 6.2.0` instalado, la build .232 provoca un `VerifyError` al arrancar. No actualices JEI hasta que el mixin se actualice.
- **Resource packs ARR:** el `manifest.json` referencia FreshAnimations, HyperPunchy, Punchy refined, Enchantment Glows, FA+Player e HIDYKs REALM, y el launcher los instala en `resourcepacks/`. Si tu launcher no los descarga por permisos del autor, instálalos a mano.
- **Shaders no incluidos.** Oculus viene instalado, pero no se distribuye ningún shaderpack.
- **`easy_mob_farm` 11.0.0** es la versión soportada; el ZIP 1.9.1 traía 10.10.0.

## 📦 Instalación

- Actualiza normalmente desde CurseForge o Prism Launcher.
- No hace falta mundo nuevo: las profesiones, la Fase XIV y el botín se cargan en mundos existentes.
- Si vienes de 1.9.1, revisa que JEI siga en .227 antes de lanzar.
- Los cuatro mods de cocina (**Central Kitchen 1.5.1, Garnished 2.1.7.c, Nether's Delight 4.0, End's Delight 2.6.1**) ya vienen incluidos en `mods/`.
- El export lleva `config/jei` limpio. Si arrastras una config vieja, borra los `.bak.1` y `search_string_cache.json.gz`.
- **Instalación manual:** en el release de GitHub está `Panas.RPG-1.9.2-Mods.Completo.rar` con todos los mods, configs, quests y guía; descomprime su contenido en `.minecraft`.

## ℹ️ Notas

- El libro **no se entrega automáticamente**: sigue saliendo de la misión de inicio.
- La XP de las profesiones es **personal**, no se comparte con el equipo.
- Las misiones de dragones no exigen matar ninguna especie.
- La versión que muestra la guía sale de `macros.version` en `book.json`; si el pack sube de versión, cambia esa línea y todas las páginas se actualizan.

---

Panas RPG v1.9.1 — La Guía de Supervivencia se vuelve ilustrada

**Fecha de publicación:** 28 de octubre de 2026
**Estado:** Release

## 📖 La Guía de Supervivencia, renovada

La guía deja de ser un muro de texto: cada tema importante tiene una imagen del propio mod o de vanilla, y las explicaciones se redujeron a lo esencial.

- **49 páginas nuevas con render nativo** de Patchouli (de 49 a 98 en total): ítems con `spotlight` y criaturas con `entity`. Sin capturas estáticas ni texturas copiadas de otros packs.
- **177 páginas** en total, repartidas en las mismas 25 entradas y 5 categorías.
- Se conserva el progreso de lectura y los marcadores: no hay que empezar el libro de nuevo.

### Secciones reescritas

- **Mochilas, cofres y tuberías:** Sophisticated Backpacks, Sophisticated Storage y Pretty Pipes, con las mejoras que de verdad se usan.
- **Create y trenes:** de la rueda hidráulica al horario del tren, en 4 pasos, más señales y Steam 'n' Rails.
- **Atlas de exploración:** biomas, estructuras, Lootr y waystones.
- **Magia:** Ars Nouveau y RPG Series por separado, con lo básico de glifos, Source y escuelas.
- **Clases, stats y progresión:** las cuatro familias, XP compartida y atributos clave.
- **Jefes, muerte y tumbas:** preparación, Corail Tombstone y contratos de Bountiful.
- **Expediciones y cooperación:** calendario del mundo, equipo, Ping Wheel y ajustes de FPS.
- **Habilidades y árbol de Skills:** pestañas, puntos, anti-farm y respec.
- **La cocina de Panas:** Farmer's Delight, Croptopia, Cultural Delights y pesca.
- **Controles Esenciales:** teclas reales, teclas sin asignar y conflictos.

## 🐉 Más jefes, con imagen

La entrada **"Otros Jefes del Pack"** pasó de 4 a 17 páginas e incluye 12 criaturas renderizadas:

- **Ars Nouveau:** Wilden Chimera.
- **Friends & Foes:** Wildfire.
- **Cataclysm:** Amethyst Crab, Kobolediator y Wadjet, más la lista de mini-jefes.
- **Legendary Monsters:** Ancient Guardian, Frostbitten Golem, Lava Eater y Withered Abomination.
- **Saint's Dragons:** Atroxiia y Cindervane, con los dragones domesticables.
- **Deep Dark Regrowth:** Stalker y su fauna.
- **Wither Reincarnated:** nota de que no añade jefe, sino que rehace el Wither vanilla.

## ⌨️ Controles: teclas verificadas

Revisamos tecla por tecla contra los archivos de cada mod:

- **Combat Roll = Caps Lock.** Es la esquiva: cancela caídas y saca de un golpe.
- **Skill Tree = K**, **mochila = B**, **Ping Wheel = Mouse 5**, **Wall Jump = Shift**.
- **G** es la habilidad especial de **Alex's Caves**, no de RPG Series.
- **Simply Swords** (mainhand/offhand) y **Spell Engine** (hotbar 1-9) vienen **sin asignar**.
- Conflictos documentados: **C, X, V, G, R, B y T**.

## ⚠️ Notas

- Actualización centrada en la guía: no cambia misiones, botín, calendario ni economías.
- Si un render no carga al entrar, pulsa **F3+T** o reinicia el cliente.
- El libro se ve bien en mundos ya creados; no hace falta empezar de cero.

## 📦 Instalación

- Actualiza normalmente desde CurseForge o Prism Launcher.
- Si usas Prism y los packs ARR no aparecen, instálalos manualmente en `resourcepacks/`.

---

Panas RPG v1.9 — Crónicas de los Panas y nuevas expediciones

**Fecha de publicación:** 27 de octubre de 2026
**Estado:** Publicado

## 🆕 Novedades

### 🧭 FASE IX — Crónicas de los Panas
- Seis misiones cooperativas: **Mapa de la expedición**, **Provisiones para los panas**, **Siete amaneceres**, **Dos semanas en equipo**, **Un mes de aventuras** y **Ruta de regreso**.
- Hitos compartidos al alcanzar 7, 14 y 30 días de Minecraft.

### 🚂 FASE X — Ingeniería en movimiento
- Un recorrido de Create por vías, estaciones, paneles de destino, horarios y viajes largos en tren.
- Las misiones acompañan al grupo desde la construcción de la infraestructura hasta completar un viaje ferroviario.

### 🍲 FASE XI — La despensa de los Panas
- Objetivos de agricultura, pesca y cocina con Farmer’s Delight y Aquaculture.
- Prepara ingredientes y comidas para sostener las expediciones del equipo.

### 🛡️ FASE XII — Maestría de clase
- Metas de equipo para las cuatro clases: arquero, paladín, pícaro y mago.
- Incluye un objetivo para invertir un punto en el árbol de habilidades. Como el mod del árbol no expone ese avance a FTB Quests, el jugador marca esa tarea manualmente después de gastar el punto.

### 🗺️ FASE XIII — Atlas de tierras salvajes
- Explora biomas de Regions Unexplored y Terralith con objetivos de viaje y descubrimiento.
- El reto final de explorar 71 biomas es opcional; algunas ubicaciones pueden requerir recorrer terreno nuevo.

### 🕰️ Calendario cooperativo del mundo
- Paxi anuncia los nuevos días del mundo y registra hitos compartidos de 7, 14 y 30 días para las misiones de la Fase IX.
- En mundos existentes, el calendario continúa desde el día actual del mundo.

### 📍 Ping Wheel
- Marca temporalmente lugares y criaturas para coordinar al grupo durante la exploración y el combate.
- Tecla predeterminada: **Mouse 5**. Puedes cambiarla en **Options → Controls**.
- Mantén **Tab** para mostrar información de los jugadores asociados a las marcas.

### 📖 Guía de Supervivencia
- Nueva entrada **“Expediciones y Cooperación”**, con consejos sobre el calendario, preparación, rutas, Ping Wheel y ajustes gráficos opcionales.
- La guía acompaña la progresión ampliada de las misiones.

## 🧹 Limpieza de mensajes al entrar
- Se desactivó el anuncio automático de JourneyMap en el chat al entrar al mundo.
- Se añadió un mensaje personalizado de bienvenida de Panas RPG: **“¡Bienvenido a Panas RPG! Prepárate para explorar, construir y sobrevivir en equipo. Abre FTB Quests y tu guía Patchouli para comenzar. ¡Juega con tus panas!”**

## 🪙 Economía cooperativa entre panas
- Las monedas nuevas proceden de las recompensas de FTB Quests y de los contratos de caza Bountiful. Se desactivan la acuñación, los botines de criaturas y cofres, y las recompensas y sustituciones de botín de eventos estacionales.
- Los contratos de caza entregan el objeto distintivo del jefe cazado, entre 1 y 6 diamantes y exactamente 1 manzana dorada; la paga monetaria escala con la dificultad: 4 monedas de hierro (rara), 1 de oro (épica) y 1 de esmeralda (legendaria). Los discos de Cataclysm son recuerdos coleccionables y evitan sumar equipo de alto poder a esos jefes.
- Los jugadores pueden montar tiendas de Lightman's Currency para vender artículos y comprar lo que ofrecen los demás con las monedas obtenidas en las misiones.
- No hace falta un servidor dedicado: el comercio funciona en el mundo compartido mientras el anfitrión lo tenga abierto.
- Las monedas que ya existían en un mundo se conservan; el cambio limita las nuevas emisiones una vez cargada la configuración.

## 📦 Instalación
- Actualiza normalmente desde CurseForge o Prism Launcher; Paxi carga el calendario, el mensaje de bienvenida y las funciones de recompensa de caza desde los datapacks incluidos.
- En un servidor dedicado, instala Paxi y conserva los datapacks de Panas RPG en la configuración del servidor.
- Ping Wheel debe estar instalado en el servidor y en cada cliente que vaya a usar las marcas.
- Para las misiones de biomas, explora el mundo; no hace falta crear un mundo nuevo.

## ℹ️ Notas
- Los hitos cuentan días de Minecraft, no días reales.
- La fase de árbol de habilidades se confirma manualmente en FTB Quests.
- Las misiones de las fases nuevas están agrupadas como desplegables, siguiendo el diseño de las fases anteriores.


Panas RPG v1.8.2 - Libro: contenido nuevo, fix, limpieza y rebalanceo de botin

Release Date: October 16, 2026
Status: Release • Testers needed • Feedback appreciated

🆕 What's New
📖 Guia de Supervivencia — contenido nuevo
- Nueva entrada "Habilidades y Arbol de Skills": como abrir el arbol (tecla K), las 4 pestanas (Combat, Mining, Class Skills, Weapon Skills), como se ganan puntos y experiencia, y el listado de clases y especializaciones de arma.

⚖️ Botin de mazmorras rebalanceado (nuevo datapack global panas-loot)
- Diamantes: peso reducido a un tercio (minimo 1) y cantidad maxima de 1 por tirada.
- Encantamientos: nivel maximo III (antes llegaban a V+). Los rolls de mayor nivel se recortan y los aleatorios usan un cap menor.
- Encantamientos solo en hierro: el equipo encantado de diamante/oro/netherite se convierte a su version de hierro; el de cuero/malla ya no sale encantado.
- Manzana encantada: mucho mas rara (peso 1 y probabilidad de tirada 0.3).
- Se sobreescriben las 131 loot tables de Dungeons Arise. Aplica a cofres nuevos o sin abrir de cualquier mundo.

🔧 Fixes
- Datapacks ahora se cargan correctamente: se agrego Paxi para cargar datapacks globales desde config/paxi/datapacks/. El datapack panas-loot estaba en una ruta invalida y no aplicaba; restaurado a su ubicacion correcta.
- Limpieza de datapacks invalidos: eliminada la carpeta inerte datapacks/data (sin pack.mcmeta, no aplicaba).
- El libro "Cronicas de Panas RPG" no se abria (el item decia "Invalid book: patchouli:guia_supervivencia"): estaba en la carpeta equivocada. Restaurado a su ruta correcta (patchouli_books/ en la raiz del juego) y eliminada la copia inutil en config/patchouli_books/.
- No hay que recrear el mundo: basta con actualizar y recargar.

🧹 Limpieza de UI y mensajes automaticos
- Icono de libro (Field Guide) desactivado: ya no aparece en el menu de pausa ni en el inventario (config/fieldguide-client.json).
- Mensajes de entrada desactivados: SecurityCraft (sayThanksMessage=false), Streams Reflowing (welcomeMessage=false) y Cataclysm (showLoginNotice=false).
- JourneyMap: desactivado el anuncio automatico del mod en el chat (announceMod=false).
- Terralith: desactivado el mensaje de bienvenida mediante el datapack terralith-no-toast (sin modificar el jar).

⚙️ Changed
- Texto del libro: reemplazado el color amarillo por naranja (#FF8000) para mejor visibilidad.

📦 Installation
- Los cambios del libro se aplican solos, sin pasos manuales.
- Paxi va incluido en el modpack (mod nuevo) y el datapack vive en config/paxi/datapacks/. No requiere pasos manuales.
- Si el libro no abre tras actualizar, recarga con F3+T o reinicia el cliente.

⚠️ Known Issues
- El rebalanceo de botin solo afecta cofres nuevos o sin abrir. Los cofres ya abiertos conservan su contenido anterior.

---

Panas RPG v1.8.1 - Guia de Jefes & Fix de Combate

Release Date: October 16, 2026
Status: Release • Testers needed • Feedback appreciated

🆕 What's New
📖 Guia de Supervivencia — seccion "Jefes" + explicacion de "Habilidades"
- Nueva categoria + 13 entradas que cubren TODOS los jefes del pack, agrupados por mod: Vanilla/Wither Reincarnated, Cataclysm (8), Legendary Monsters, Mowzie's Mobs, Born in Chaos, Mutant Monsters, Myths & Legends, The Graveyard, The Undergarden, Alex's Caves, Alex's Mobs, Saint's Dragons y varios (Ars Nouveau, Friends & Foes, Deep Dark Regrowth).
- Cada jefe indica QUE HACE, COMO ENCONTRARLO/INVOCARLO y su RECOMPENSA real (extraida de los loot tables), con paginas que renderizan el modelo del mob.
- Nueva entrada "Habilidades y Arbol de Skills": como abrir el arbol (tecla K), las 4 pestanas (Combat, Mining, Class Skills, Weapon Skills), como se ganan puntos y experiencia, y el listado de clases y especializaciones de arma.
- Libro en su ruta correcta (patchouli_books/ en la raiz del juego).

🔧 Fixes
- Animacion de ataque en primera persona (Punchy × Better Combat): con bettercombatCompat activado, Punchy cancelaba la animacion de Better Combat en cada golpe (el daño entraba pero no se veia el ataque). Ahora conviven: Punchy mantiene movimiento/manos y Better Combat maneja el ataque en primera persona.
- Mision FTB "Quimica verde" (FASE VIII): apuntaba a un item inexistente (mutantmonsters:chemical_x); corregida al advancement correcto (mutantmonsters:gunpowder_spice).

⚡ Performance
- RAM mas nivelada: la memoria ahora se estabiliza (sin picos de GC de varios segundos).

⚙️ Changed
- Punchy 2.7e → 2.8f (ultima para Forge 1.20.1).
- config/punchy/punchy_config.json: bettercombatCompat → false.
- config/bettercombat/client.json5: firstPersonAnimations → "YES" (brazos visibles en primera persona).
- JVM/memoria (Prism): ajuste G1GC + MaxMemAlloc=8064, MinMemAlloc=512; eliminado watermedia.toml.

🖥️ Recommended setup for this update
- RAM: 6 GB (8 GB PC) o 8 GB (16 GB PC) — no asignarla toda.
- JVM flags: -Xms8G -Xmx8G -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 (ajusta al tamaño de tu RAM).
- Cierra apps en segundo plano (navegador, Discord, launchers).

⚠️ Known Issues
1. GeckoLib animations — Saint's Dragons / Myths & Legends tienen animaciones rotas (solo visual, sin crash).
2. Skill Tree: 3 bonus de skill inactivos (critical_strike:chance sin provider aun — el juego funciona bien).
3. FancyMenu resource errors — cosmetico, sin impacto en el juego.
4. StructureEssentials — "Non-unique structure_set salt" (preexistente, solapamiento ocasional de estructuras).
5. Biome stability — Oh The Biomes packs pueden chocar con la generacion de Terralith.
6. FPS impact — 237 mods activos — se recomiendan 6–8 GB de RAM.

📦 Installation
- Haz copia de seguridad de worlds/ antes de actualizar.
- Borra la carpeta mods/ antigua para evitar conflictos.
- Los cambios de configs/guia se aplican solos, sin pasos manuales.
- Se recomienda mundo nuevo para quien juegue por primera vez.

📈 Version History
- v1.8.2 (Oct 2026): contenido nuevo y fix del libro, color naranja
- v1.8.1 (Oct 2026): seccion Jefes + explicacion de habilidades en el libro, fix Punchy × Better Combat, fix mision Quimica verde, ajuste de RAM
- v1.8 (Oct 2026): FASE VIII quests, optimizacion CPU, fixes GeckoLib, Combat Roll
- v1.7.3 (Oct 2026): icono de ventana FancyMenu, libro guia funcional, anuncio de optimizacion
- v1.7.2 (Oct 2026): bundle manifest 234 + overrides, 240 mods cargados
- v1.7.1 (Sep 2026): +4 mods RPG Series, fix dependencia skill tree, 219 mods
- v1.7 (Sep 2026): +7 mods, +43 quests (FASE VII), fix load order, fixes de atributos, 215 mods
- v1.6.1 (Sep 2026): menus estaticos, Watermedia eliminado, Upgrader Items añadidos
- v1.6.0 (Sep 2026): menus cinematicos + pantallas de carga con video, fix crash Chloride
- v1.5.2 (Sep 2026): set completo de mods restaurado (206), lineup de texture packs
- v1.5.1 (Sep 2026): 8 mods restaurados, backend Fabric API, fixes deepslate + Eating Animation
- v1.5.0 (Sep 2026): 19 mods nuevos, update VoiceChat, expansion de biomas
- v1.4.0 (Aug 2026): release inicial – 179 mods, Terralith + Cultural Delights, Create suite
