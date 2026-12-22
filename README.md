<img src="assets/icon.svg" width="64" height="64" alt="">

# Almost Normal Labs

Estudio independiente en México: apps tranquilas (hibi., zen., mori.) e investigación abierta.

## Identidad · «Doble tinta»

Dos modos con la misma lógica: **Riso** (día, papel) y **Nocturno** (noche, pantallas).
Regla de la marca: *todo es regular salvo una cosa.*

| Carpeta | Qué hay |
| --- | --- |
| `web/` | Sitio del estudio, estático y listo para subir (se genera con `py -3.14 identidad/generador/web.py`) |
| `web/versiones/` | Tres versiones animadas del sitio (A · Imprenta, B · Frecuencia, C · Cartel); se generan con `py -3.14 identidad/generador/web_versiones.py` |
| `web/diseno/` | A y B rehechas con la guía de diseño, más dos versiones con el orden de «Frecuencias» (`versiones/`); se generan con `py -3.14 identidad/generador/web_diseno.py` |
| `web/diseno/c-excepcion.html` | Primera versión de «Salvo una cosa» y base de la portada actual: cada pieza es un campo regular con una excepción que se puede tocar. Un solo archivo editado a mano, sin generador |
| `web/diseno/ronda-2/` | Once versiones para elegir (`index.html` es la galería). `a6` es la portada actual y `publicar.py` la pone en la raíz. `a1`–`a6` parten de `c-excepcion.html` y se generan con `py -3.14 identidad/generador/ronda2.py`; `b1`–`b5` son diseños nuevos editados a mano. Salvo `a6`, están sin publicar |
| `.github/workflows/publicar.yml` | Publica el sitio solo: cada cambio en `main` que toque la web se arma con `ronda2.py` y `publicar.py` y se sube a Cloudflare Pages. Usa los secretos `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID` |
| `identidad/kit/` | Kit completo: marca, color, gráficos, plantillas, objetos, digital, fuentes y `Manual.pdf` |
| `identidad/kit/Ver-kit.html` | Galería para ver todo el kit en el navegador |
| `identidad/generador/` | Scripts que generan el kit (`kit3.py`) y la galería (`showcase.py`) |
| `identidad/exploracion/` | `00-primera-propuesta.html` (la libreta de puntos, origen de la idea «casi normal») y `Refinamiento.html` (las propuestas W, U, L y D que llevaron a la decisión) |
| `identidad/exploracion/kits-refinados/` | Kits completos de la ronda anterior: W (solo Riso), L · Sello y D · Cuadernos, cada uno con su manual |

### Regenerar el kit

```bash
py -3.14 identidad/generador/kit3.py          # todo (≈20 s)
py -3.14 identidad/generador/kit3.py quick    # sin exportar PNG
```

Requiere Python con `fontTools`, `playwright` y `pymupdf`. `uharfbuzz` va incluido en `identidad/generador/.deps`.
Para cambiar colores o textos, edita `RISO`, `NOCT` y `STUDIO` en `kit3.py`.

### GitHub

El perfil de la organización (`almost-normal-labs/.github`) usa los banners de `identidad/kit/08-GitHub-perfil`.
