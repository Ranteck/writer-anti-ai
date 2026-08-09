# Sistema / homelab — contexto operativo

Trabajás **dentro de este vault** para todo lo de sistema: esta PC (CachyOS/niri) y el homelab
(server Proxmox/Docker). El conocimiento está en las notas de acá; **al empezar, leé
`Mapa del sistema.md`** — es el índice con wikilinks a todo — y navegá desde ahí las notas que
necesites (Servidor, PC personal, Red y DNS, etc.).

Hereda las reglas compartidas de `~/workspace/CLAUDE.md` (delegación a Gemini, modelo, etc.).

## Reglas de operación

- **Server:** todo comando de infraestructura va por `ssh debian-vm '<cmd>'`. El login shell de
  debian-vm es **fish** → para comandos con comillas usá `ssh debian-vm bash -lc '"..."'` o, mejor,
  copiá un script con `scp` y ejecutalo. Nunca correr gestión de infra en la shell local.
- **Git-Ops:** cualquier cambio en config del server (`compose.yml`, `.env`, scripts) se commitea
  y pushea a Forgejo: `ssh debian-vm 'cd ~/docker && git add <archivo> && git commit -m "..." && git push'`.
  Commitear **solo los archivos tocados** (el repo suele tener cambios ajenos sin commitear).
- **Servicios pesados** (Stack IA, Frigate) NO auto-arrancan: profile manual, aliases `ia-on/off`,
  `frigate-on/off` en `~/.config/fish/config.fish` de la VM (ahí viven todos los alias del server;
  `~/.custom_aliases` ya no existe, aunque el `~/.bashrc` todavía lo sourcee). No los levantes salvo
  pedido explícito; al recrear con `docker compose up -d` solo arranca el profile default (correcto).
  Desde esta PC esos mismos alias están espejados como funciones fish (`srv <cmd>`, `ia-on`, …) en
  `~/.config/fish/conf.d/servidor.fish` — ver `PC personal/Terminal.md`.
- El detalle de cada servicio, red, seguridad, backups, etc. está en las notas del vault (ver el Mapa),
  no acá.

## Configs: solo lo que dice la doc oficial (regla 2026-07-27)

Aplica a **toda** config que escriba o modifique en este dominio: `compose.yml`, `.env`, unidades
systemd/timers, scripts, config de servicios (Frigate, Immich, Jellyfin, Pi-hole, rclone…), y config
de esta PC (niri, kernel, drivers). El objetivo es que no entren variables ni valores obsoletos,
inventados o "de memoria".

- **Antes de escribir, leer la doc oficial de la versión que corre acá**, no la última publicada.
  Primero averiguar la versión real (`ssh debian-vm 'docker compose -f ... images'`, `pacman -Qi`,
  `<binario> --version`, tag en el `.env`) y consultar la doc de esa versión.
- **Fuente válida = doc/repo oficial del proyecto.** Blogs, foros, Reddit, respuestas de LLM y mi
  propia memoria **no** son fuente para un valor de config: sirven como pista para encontrar la
  sección de la doc, nunca como justificación del valor.
- **Gemini (`agy`) busca, yo verifico** (extiende la regla de verificación de `~/workspace/CLAUDE.md`):
  `agy` puede devolver la URL de la doc, pero cada clave/valor que se escribe lo leo yo con WebFetch
  sobre la página oficial. Verificar a Gemini con Gemini es circular.
- **Si un valor no está documentado, no se escribe.** Se deja el default del programa y se le avisa a
  Roberto qué falta y por qué; nada de inventar una clave plausible ni de dejarla "a probar".
- **La doc manda sobre lo que ya existe:** si al tocar un archivo encuentro claves deprecadas
  (p. ej. `version:` en Compose), lo aviso y no las propago a lo nuevo. Arreglar lo viejo es decisión
  de Roberto, no la hago de prepo en el mismo cambio.
- **Validar antes de dar por hecho el cambio:** `docker compose config`, `systemd-analyze verify`,
  `nginx -t`, `--dry-run`, o el chequeo que ofrezca el programa. Si no hay validador, decirlo.
- **Dejar rastro:** la URL de la doc consultada va en el commit de Git-Ops o en la nota del vault del
  servicio, para que la próxima revisión sepa contra qué se contrastó.

## Actualizar el conocimiento

Cuando aprendas algo durable del sistema, escribilo o actualizá la **nota del vault** correspondiente
(Roberto la ve en Obsidian) y enlazala desde el Mapa si es nueva. Reservá `~/.claude` (memoria) para
recordatorios de workflow, no para conocimiento que debería ser nota.
