# Validación de Panas RPG 2.0.0

Estado: **candidato local; no publicado**. No usar esta lista para declarar que el release está listo hasta completar los controles de partida.

## Artefactos

- ZIP candidato: `D:\mine\modpack\Panas RPG 2.0.0-candidate.zip`
- SHA-256: `3f9c61e47681c8e9033af386a272886648de0c39a83b04c107b1958468b3a369`
- Versión pública estable verificada: 1.9.4.
- RAR manual obligatorio para releases de GitHub: guardar por versión en `D:\mine\modpack\modpack all mod` con nombre `Panas.RPG.<versión>-Mods.Completo.rar`. No crear ni subir el RAR 2.0 hasta aprobar las pruebas y revisar permisos de redistribución.

## Revisión estática ya completada

- [x] ZIP íntegro; 0 errores CRC.
- [x] 408 JSON de datos válidos; 329 JSON de configuración excluidos del parser estricto por usar formatos/modos propios.
- [x] 14 capítulos FTB Quests; 686 IDs declarados, sin colisiones; 76 dependencias resueltas.
- [x] 1 libro Patchouli, 6 categorías y 28 entradas; referencias de categorías resueltas.
- [x] Seis datapacks Paxi con metadatos; funciones Panas y referencias de imágenes de FancyMenu presentes.
- [x] 52 respaldos, prototipos y previews de FancyMenu omitidos solo del ZIP candidato; los archivos de la instancia y el ZIP original se conservaron.
- [x] Comparación con la instancia: 1,274 overrides iguales, 0 diferencias, 0 ausentes.
- [x] Los IDs FTB existentes se conservaron; la ruta de inicio es una entrada Patchouli nueva y las descripciones de bienvenida, monedas y comida se ampliaron.

## Instancia limpia y guía de inicio

- [ ] Importar el candidato como una instancia nueva de Prism, sin sustituir `panas principal`.
- [ ] Iniciar en título y crear un mundo temporal nuevo.
- [ ] Confirmar entrega del libro y navegación a `Primeros Pasos > Ruta de los primeros 30 minutos`.
- [ ] Seguir los cinco puntos: controles, clase, comida, economía y Ponder/Create.
- [ ] Abrir la misión inicial, revisar sus referencias y cobrar su recompensa.
- [ ] Confirmar que `panas-hojas` se instala y que ambos perfiles gráficos se muestran como se describe.
- [ ] Abrir el menú de FancyMenu después de recargar el pack y revisar tamaños, texturas y estados de los seis botones.
- [ ] Revisar el log tras salir; registrar errores de Patchouli, FTB Quests, Paxi o FancyMenu.

## Mundo existente y cooperativo

- [ ] Abrir una copia de un mundo existente y confirmar que las misiones ya completadas siguen completas.
- [ ] Probar LAN/servidor con dos jugadores: guía, quests, calendario, contrato de Bountiful, monedas y tienda de Lightman's Currency.
- [ ] Confirmar quién recibe cada recompensa y que repetir/morir/desconectarse no duplica monedas u objetos.
- [ ] Verificar los premios de jefes por tier en partida; el chequeo estático solo confirmó archivos y funciones.

## Rendimiento en equipo de 8 GB

Usar el mismo portátil de referencia y comparar 1.9.4 con el candidato. No cambiar heap, estructuras ni mods entre rondas.

- [ ] Medir al menos tres arranques y creaciones de mundo por versión con el mismo Java, launcher, seed y configuración.
- [ ] Registrar por separado: inicio del launcher, carga de recursos, carga de datapacks, apertura del mundo y generación de la zona inicial.
- [ ] Guardar `latest.log` y capturar CPU por proceso, memoria comprometida, heap, fallos de página y mensajes `Can't keep up!`.
- [ ] Si se prueba una opción gráfica o número de hilos, cambiar una sola variable y repetir la serie.
- [ ] Comparar mediana y variación; no afirmar que 2.0 mejora worldgen si el cambio no supera la variación entre corridas.

## Sincronización y cierre del release

Solo después de completar los controles anteriores:

- [ ] Actualizar versión pública de CurseForge y su archivo principal.
- [ ] Publicar GitHub Release con ZIP manifest/overrides y el RAR completo de instalación manual.
- [ ] Actualizar README, sitio web y datos/feed del launcher a la misma versión, fecha y enlaces.
- [ ] Publicar ambos changelogs con la fecha real; anotar límites y problemas conocidos.
- [ ] Registrar hashes finales de ZIP y RAR en la ficha del release; verificar los enlaces después de publicar.
