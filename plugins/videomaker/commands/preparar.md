---
description: Instala o repara lo que el plugin videomaker necesita fuera del plugin (skills de animación y de sonido) y, si se pide, la carpeta de trabajo makervideo.
argument-hint: "[--carpeta RUTA] [--migrar] [--sin-mcp] [--flow] [--sin-plugins]"
---

Prepara este equipo para el Creador de videos.

1. Explica en dos líneas qué va a hacer: instalar en `~/.claude/skills` las skills que no son plugins (Emil, huashu-design, svg-animations, svg-animation, motion-design, last30days), instalar del marketplace videomaker los plugins de video y sonido (watch, video-analyzer, woven-sfx y earshot con su herramienta de Python), copiar real-sfx a `~/.claude/skills`, y apagar la telemetría de hyperframes. No borra nada.
2. Si los argumentos incluyen `--migrar`, avisa antes qué va a mover a `<carpeta>/respaldo/<fecha>/`: las copias viejas de skills que ahora trae el plugin y el CLAUDE.md largo de la carpeta (lo cambia por uno corto que apunta al plugin). Pide confirmación antes de correrlo.
3. Corre: `bash "${CLAUDE_PLUGIN_ROOT}/scripts/preparar.sh" $ARGUMENTS`
4. Resume el resultado: lo que quedó y lo que falló con su arreglo. Ya no se usan claves de API (ni Gemini ni Apify): no las pidas. Nunca le pidas usar la terminal ni Claude Code en su equipo: todo ocurre en hilos de la nube. Revisa también si este hilo tiene Claude in Chrome para entrar a Google Flow; si no, avisa en una línea que este hilo entregará los prompts para pegar en Flow. Si algún plugin o MCP nuevo no aparece todavía, dilo y sigue con lo que sí responde.
