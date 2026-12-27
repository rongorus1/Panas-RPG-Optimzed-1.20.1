# Panas RPG 2.1 — borrador para CurseForge

**Estado:** preparado para revisión editorial. El ZIP 2.1 y el RAR manual existen localmente; **faltan instalación limpia, prueba completa y publicación**. Minecraft 1.20.1 · Forge 47.4.10 · Java 17. Véase `VALIDATION-2.1.md`.

## Un mundo más vivo para jugar con tus panas

Desde el paquete manual 2.0.0 se han incorporado **43 JAR**: 36 mods de las tres olas documentadas en `REGISTRO-2.0.0.md`, cinco módulos EMF adicionales y Hands-On Delight + Diegesis. La instancia pasa de 246 a 289 JAR sin retiradas. Este número describe archivos JAR, no proyectos del manifest ni mods cargados en juego. Los 43 nombres exactos están en `INVENTARIO-2.1-MODS-NUEVOS.md`.

### Exploración, estructuras y criaturas

- YUNG's Cave Biomes, Bridges, Better End Island y Extras; Moog's End Structures y Structure Lib; Structory, Project Vibrant Journeys y Better Archeology amplían rutas y lugares por descubrir.
- Deeper and Darker, Enderman Overhaul, Aquamirae, Guard Villagers y Goblin Traders suman encuentros. Nature's Compass y Explorer's Compass ayudan a planear expediciones.
- Immersive Aircraft añade viaje aéreo; su uso en misiones está integrado con una confirmación manual del vuelo.

### Vida cotidiana, cooperación e interacción

- Hands-On Delight con Diegesis permite interactuar de forma más directa con la cocina de Farmer's Delight. Immersive Melodies, WATUT, Chat Heads y Chat Animation dan más presencia al grupo.
- Easy Anvils, Easy Magic, Double Doors y Visual Workbench simplifican tareas frecuentes. 3D Skin Layers, indicadores de daño y las mejoras ambientales afinan la presentación visual.
- Siete módulos EMF están presentes en total; los cinco añadidos frente a 2.0.0 son Core, Create, Carry On, Better Combat y Supplementaries. Los módulos de WATUT e Immersive Melodies ya figuran en el inventario actual. La compatibilidad funcional se comprobará con el orden final de resource packs.
- Fast Furnace, Fast Leaf Decay y Fast Paintings están instalados; no se promete una mejora de FPS o creación de mundos sin medición comparativa.

### Cuatro misiones nuevas en capítulos ya existentes

- **Fase X — Taller de precisión:** preparar un Precision Mechanism y un Mechanical Crafter para avanzar en Create.
- **Fase XI — Cocina a la vista:** cocinar con Hands-On Delight, entregar dos Beef Stew y marcar la interacción manualmente. La misión depende de «Sabor de casa».
- **Fase XI — Pescado de la costa al plato:** entregar cuatro Fish and Chips de Aquaculture Delight después de «Del agua al sartén».
- **Fase XIII — Aeronave para explorar:** preparar un Airship y confirmar manualmente un vuelo de reconocimiento después de la misión de mapas.

La revisión estática arroja **14 capítulos, 187 misiones, 701 IDs y cero IDs duplicados o dependencias sin resolver**. El último log registró 183 misiones porque fue generado antes de editar los capítulos. La carga de estas cuatro misiones en juego y el reparto cooperativo de recompensas siguen pendientes.

## Configuración y correcciones locales

- Structurify tiene ajustes de prevención de solapamiento y frecuencia de estructuras para terreno nuevo. Aún no existe una medición de densidad final ni de tiempo de creación del primer mundo.
- Se prepararon correcciones Paxi puntuales en `panas-fix-recetas.zip` y una receta para recuperar el libro en `panas-libro.zip`. Persisten errores de datos detectados en logs; este trabajo no declara saneamiento total.
- El perfil local de teclas deja **H** para recoger objetos con Better Looting, **F** para cambiar de mano y la tecla de JourneyMap «seguir jugador» sin asignar. Las teclas solo se ofrecerán como parte de 2.1 si el export final las incluye y se prueban en una instalación limpia.
- El panorama de Aquamirae quedó desactivado localmente para respetar el arte del menú; `loading.png` se guardó como PNG real. Falta comprobar el resultado visual tras empaquetar.

## Antes de publicar

El ZIP ya quedó limpio de los 52 respaldos/vistas previas y pasó auditoría estática con 0 FAIL/0 WARN. Se dejaron los ajustes gráficos y las teclas actuales tal como estaban. Antes de publicar: decidir el perfil gráfico y el orden de resource packs; cargar el libro, las 187 misiones, recetas y datapacks en juego nuevo y existente; probar servidor cooperativo y un equipo de 8 GB. Los ajustes personales de 10 GB de RAM y la visibilidad de mochila de un jugador no deben presentarse como configuración universal del pack. El RAR manual omite 3D Skin Layers por su restricción de redistribución; revisar permisos de resource packs antes de subirlo a GitHub.

**Fuentes internas:** `D:\mine\modpack\changelog\REGISTRO-2.0.0.md`, historial maestro de changelogs, RAR 2.0.0 publicado e instancia principal. Los cambios que 2.0.0 ya distribuía deben retirarse del texto final 2.1 tras comparación archivo por archivo.
