# Panas RPG 1.9.3 — borrador de changelog

> **Archivo local. No se sube a GitHub.**
> Última actualización: 2026-11-06
> Estado: changelog volcado a `CHANGELOG.md` y `CHANGELOG-CURSEFORGE.md`; pendiente bump del libro, export y publicación.

1.9.3 no añade ni quita mods. Corrige tres cosas que rompían lo más básico: la cama (bloqueo y espera de ~3 minutos), las mochilas en el libro/JEI y el drenaje de fatiga al dormir. El sueño vuelve a la transición y al tiempo de skip normales de Minecraft.

---

## Checklist de la release

- [ ] Confirmar en juego que ya no crashea "Mochilas, cofres y tuberías" (página 2 y JEI).
- [ ] Confirmar en juego que se puede dormir sin el mensaje "You're not tired yet".
- [ ] Confirmar que la noche pasa con la transición normal de Minecraft (fundido y ~5 s), sin acelerón del reloj ni espera de ~3 minutos.
- [ ] Confirmar que dormir **no baja la fatiga** y que el café sí la baja.
- [ ] Confirmar que se puede dormir con la armadura puesta.
- [ ] Confirmar que en cooperativo el sueño se comporta como vanilla (todos, o el porcentaje de la gamerule).
- [ ] Subir `macros.version` de `book.json` a `1.9.3`.
- [ ] Revisar si `macros.mods` sigue en 246 (en 1.9.3 no cambian mods).
- [ ] Exportar desde PrismLauncher.
- [ ] Auditar el ZIP (manifest, duplicados, configs, libro, sin logs/mundos/crashes).
- [ ] Regenerar el RAR manual completo.
- [x] Copiar la sección breve a `CHANGELOG.md`.
- [x] Copiar la sección larga a `CHANGELOG-CURSEFORGE.md`.
- [ ] Publicar release `v-1.9.3` como Latest con los dos assets.
- [ ] Subir a CurseForge y pegar el changelog largo.
- [ ] Actualizar README si cambia el recuento de mods o la versión visible.
- [ ] Actualizar las badges del README: versión `1.9.2` → `1.9.3` y nombre del ZIP descargable.
- [ ] Revisar la wiki: sigue en 1.7.3 con 240 mods y teclas viejas (ver deuda documental).
- [ ] (Opcional) decidir qué hacer con la rama `master`, parada 67 commits atrás.

---

## Versión breve (para `CHANGELOG.md`)

## [1.9.3] - 2026-11-06

### Fixed

- **La cama vuelve a funcionar y la noche pasa como en Minecraft.** Somnia exigía 20 de fatiga para dormir y mostraba "You're not tired yet". Ahora `minimumFatigueToSleep` es 0: la cama funciona en cuanto anochece. Además `fading = false` deja de retener el contador de sueño, así que Minecraft completa el descanso con su fundido y su skip normales (~5 s) en vez de la simulación de ~3 minutos. También se puede dormir con la armadura puesta (`sleepWithArmor = true`).
- **Crash al abrir "Mochilas, cofres y tuberías".** `AllTheLeaks` con `ingredientDedupe` activo bloqueaba el `ItemStack` de la mochila de Sophisticated Backpacks y lanzaba `ATLUnsupportedOperation` al renderizarla. Ahora `ingredientDedupe` queda en `false`; `resourceLocationDedupe` sigue activo.

### Changed

- **La fatiga ya no bloquea y ya no se cura durmiendo.** Se mantienen el contador, los efectos a 70/80/90/95 y el café. Dormir solo salta la noche (`fatigueReplenishRate = 0.0`); la fatiga baja únicamente con café. Si acumulas demasiadas horas despierto aparecen náuseas, lentitud y veneno, pero la cama nunca se niega.
- **Guía: nueva página "Ajustes y mobs"** en Controles Esenciales (10 páginas). Explica `Ctrl + K` / Dungeon Configs y que los mobs con nombre no desaparecen con Let Me Despawn.
- **Guía: "Descanso y fatiga" reescrita** para reflejar que la cama funciona en cuanto anochece, la noche pasa con el fundido y el skip normales, la armadura ya no estorba y la fatiga solo se cura con café.

---

## Versión larga (para `CHANGELOG-CURSEFORGE.md`)

Panas RPG v1.9.3 — La cama vuelve a ser la cama

**Fecha de publicación:** 6 de noviembre de 2026
**Estado:** Release
**Mods:** sin cambios respecto a 1.9.2

## 🛏️ La cama vuelve a ser la cama

En 1.9.2, Somnia pedía **20 de fatiga** para dejarte dormir. Si llevabas menos de ocho minutos despierto, la cama te respondía **"You're not tired yet"** y no había forma de pasar la noche. Después, aunque ya podías dormir, Somnia retenía el contador de sueño y simulaba el mundo tick a tick: había que esperar **casi 3 minutos** hasta que amanecía. Para un jugador de Minecraft eso no es una mecánica: es un bloqueo y una pérdida de tiempo.

En 1.9.3:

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

En 1.9.3:

- `"ingredientDedupe": false` en `config/alltheleaks.json`.
- `"resourceLocationDedupe": true` se mantiene: esa sí es segura y sigue ahorrando memoria.

## 📖 Guía actualizada

- **Controles Esenciales** pasa a 10 páginas con **"Ajustes y mobs"**: el botón **Dungeon Configs** (o `Ctrl + K`), qué hace Let Me Despawn y por qué ponerle nombre a un mob lo protege.
- **Descanso y fatiga** se reescribe: la cama funciona en cuanto anochece, la noche pasa con el fundido y el skip normales, la armadura ya no estorba y la fatiga solo se cura con café.
- **34 archivos JSON validados**, sin BOM.

## 🔧 Cambios técnicos

- `config/alltheleaks.json`: `ingredientDedupe` de `true` a `false`.
- `config/somnia-common.toml`: `minimumFatigueToSleep` de `20` a `0`; `sleepWithArmor` de `false` a `true`; `fading` de `true` a `false` (Somnia deja de retener el contador de sueño); `fatigueReplenishRate` de `0.00833` a `0.0` (dormir no cura la fatiga); `wakeTimeSelectItem` de `minecraft:clock` a `""` (reloj de despertar desactivado); `enterSleepStart`/`enterSleepEnd` de `0`/`24000` a `12542`/`23460` (solo de noche); `validSleepStart`/`validSleepEnd` a `24000`/`24000` (ventana de simulación vacía).
- La ventana `validSleep` vacía desactiva la aceleración de Somnia (`isValidSleepTime` es lo único que la habilita): el reloj no se adelanta mientras duermes y el skip lo hace Minecraft con su transición normal.
- No se añaden datapacks: el salto de noche vuelve a ser el de Minecraft.
- `patchouli_books/guia_supervivencia/en_us/entries/controles_esenciales.json`: página nueva y nota de `Ctrl + K`.
- `patchouli_books/guia_supervivencia/en_us/entries/descanso_y_fatiga.json`: 5 páginas reescritas.
- README: problemas conocidos de AllTheLeaks, Let Me Despawn y fatiga actualizados.

## ⚠️ Si vienes de 1.9.2

Puedes arreglar el crash sin actualizar el pack: abre `config/alltheleaks.json`, pon `"ingredientDedupe": false` y reinicia el juego. Para la cama, actualiza a 1.9.3: en `config/somnia-common.toml` pon `minimumFatigueToSleep = 0`, `sleepWithArmor = true`, `fading = false`, `fatigueReplenishRate = 0.0`, `wakeTimeSelectItem = ""`, la ventana de entrada `12542–23460` y la de simulación `validSleepStart`/`validSleepEnd = 24000`. No hace falta ningún datapack.

---

## Apéndice: estado del trabajo

### Ya hecho en la instancia

- `config/alltheleaks.json` corregido. Backup: `D:\mine\modpack\respaldos\alltheleaks-fix-20261102-192602\`.
- `config/somnia-common.toml` corregido. Backups: `D:\mine\modpack\respaldos\cama-somnia-20261102-214829\` y `D:\mine\modpack\respaldos\somnia-sin-espera-20261103-194639\`.
- Datapack `panas-sleep-skip` retirado de `config/paxi/datapacks/` (se conserva en `D:\mine\modpack\respaldos\panas-sleep-skip-retirado-20261103-211902\`). La carpeta vuelve a tener los 6 datapacks de 1.9.2.
- Libro editado y validado (34 JSON). Backups: `D:\mine\modpack\respaldos\libro-mobs-20261102-140110\`, `cama-somnia-20261102-214829\`, `somnia-sin-espera-20261103-194639\` y `panas-sleep-skip-retirado-20261103-211902\`.
- README actualizado y pusheado a `main`: commits `5e155f7`, `beacdfd`, `2486e49`.
- Este borrador **no** está commiteado.

### Deuda documental detectada (2026-11-03)

La wiki (`Panas-RPG-Optimzed-1.20.1.wiki`) está anclada en 1.7.3 y contradice al pack actual:

- `Home.md`: "240 mods", "Versión actual: 1.7.3", y `K` como on/off de shaders (en el pack `K` abre el árbol de skills).
- `Instalacion.md`: 1.7.3, 240 mods, ZIP `Panas.RPG.1.7.2.zip`.
- `Misiones.md`: "91 quests en 7 fases"; faltan FASE XIV, los 51 bounties y las profesiones.
- `Clases-Skill-Tree.md`: describe Skill Tree (RPG Series) pero no las 4 profesiones de Puffish Skills.
- `FAQ.md`: repite las teclas viejas de shaders (`K`, `O`, `R`).
- El enlace del README a `wiki/Guía-de-Rendimiento` cae en la portada de la wiki (la página no existe con ese slug; la guía es `Home`).

No bloquea la release, pero conviene arreglarlo antes de anunciar 1.9.3 en CurseForge.

### Otros restos

- La rama `master` del repo está 67 commits detrás de `main` y 3 adelante; no se usa.
- El staging del RAR manual de 1.9.2 (`%TEMP%\opencode\panas-release-1.9.2\`) está viejo: el RAR de 1.9.3 se reconstruye desde la instancia.

### Pendiente

- Confirmación en juego de que la noche pasa con la transición y el tiempo normales, y de que dormir ya no baja la fatiga.
- Confirmación en juego del crash de mochilas y de la cama con armadura.
- Bump de `book.json` a `1.9.3`.
- Export, auditoría del ZIP, RAR manual, release y CurseForge.

### Decisiones abiertas

- **Ventana horaria:** se fijó en `12542–23460` (solo de noche), como vanilla. Dormir de día queda desactivado.
- **Dureza de la fatiga:** se mantiene la tasa actual (máximo a los 40 min) y ahora solo baja con café. Si resulta excesiva, se puede bajar `fatigueRate` o suavizar el tramo de 95.
- **Si el sueño no fuera como vanilla:** revisar que `fading` esté en `false` y que `validSleepStart`/`validSleepEnd` sigan en `24000` (sin aceleración). No se toca el jar de Somnia.
