# Software de terceros

Este repo no copia el código de estas skills: el marketplace apunta a sus repos oficiales o `/videomaker:preparar` las instala desde su fuente. Cada una conserva su licencia.

| Skill o plugin | Fuente | Licencia | Cómo llega |
| --- | --- | --- | --- |
| hyperframes, hyperframes-cli, hyperframes-registry, media-use, reverse-any-video, style-sampling | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | Plugin del marketplace (solo la carpeta `skills/`) |
| gsap-core, gsap-timeline, gsap-plugins, gsap-utils, gsap-performance y demás | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT | Plugin del marketplace |
| 3dviz-pro-max (opcional) | [viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max) | MIT | Plugin del marketplace (solo `skills/`) |
| anatomy (opcional) | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | MIT | Plugin del marketplace |
| claude-banana | [Hainrixz/claude-banana](https://github.com/Hainrixz/claude-banana) | MIT | `/videomaker:preparar` lo clona y aplica `parches/claude-banana-imageconfig.patch` |
| claude-video-vision | [jordanrendric/claude-video-vision](https://github.com/jordanrendric/claude-video-vision) | Ver su repo | `/videomaker:preparar` |
| last30days | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Ver su repo | `/videomaker:preparar` |
| animate, animation-performance, animation-vocabulary, apple-design, emil-design-eng, review-animations | [emilkowalski/skill](https://github.com/emilkowalski/skill) | Ver su repo | `/videomaker:preparar` |
| huashu-design | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | Ver su repo | `/videomaker:preparar` |
| svg-animations | [supermemoryai/skills](https://github.com/supermemoryai/skills) | Ver su repo | `/videomaker:preparar` |
| svg-animation | [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills) | Ver su repo | `/videomaker:preparar` |
| motion-design | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | Ver su repo | `/videomaker:preparar` |
| watch | [bradautomates/claude-video](https://github.com/bradautomates/claude-video) | MIT | Plugin del marketplace |
| video (MCP Video Analyzer) | [guimatheus92/mcp-video-analyzer](https://github.com/guimatheus92/mcp-video-analyzer) | MIT | Plugin del marketplace |
| add-sfx y woven-sfx-mcp (Woven SFX) | [woven-video/skills](https://github.com/woven-video/skills), [woven-video/woven-sfx](https://github.com/woven-video/woven-sfx) | MIT (código), CC0 1.0 (sonidos) | Plugin del marketplace (solo `skills/add-sfx`, con su MCP por npx) |
| earshot | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) | MIT (sonidos generados: tuyos) | Plugin del marketplace + `uv tool install` de su herramienta |
| real-sfx | [Clipwing/skills](https://github.com/Clipwing/skills) | Scripts MIT; uisfx: código MIT, sonidos CC0 | `/videomaker:preparar` copia `skills/real-sfx` a `~/.claude/skills` |
| Openverse (API) | [openverse.org](https://openverse.org) | Cada imagen o audio trae su licencia; por defecto solo CC0 y dominio público | Skill propia `openverse` del plugin (script sin dependencias) |
| gflow (opcional) | [ffroliva/gflow-cli](https://github.com/ffroliva/gflow-cli) | MIT (no cubre Flow ni lo que genera Veo: aplican los términos de Google) | Plugin del marketplace (solo `plugins/gflow`) + `uv tool install gflow-cli` |
| MCP de Apify | [@apify/actors-mcp-server](https://www.npmjs.com/package/@apify/actors-mcp-server) | Ver el paquete | `/videomaker:preparar --carpeta` lo registra en la carpeta makervideo |

Las fichas de `referencias-video/` son análisis propios de reels de otras cuentas, citadas por su autor. Los reels no se incluyen.
