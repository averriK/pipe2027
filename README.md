# Textos de research curados

Repositorio de textos de research curados sobre diversos temas. Cada tema tiene
una base de conocimiento de fichas en Markdown y un master de NGR que las
renderiza a un documento HTML. Los documentos de research se escriben en inglés.

## Estructura

| Ruta | Contenido |
|---|---|
| `_master/<tema>.qmd` | Master del documento del tema: `title`, `lang` y los `include` de sus textos. Se renderiza con el perfil `html`. |
| `kb/<tema>/` | Fichas del tema, un archivo Markdown por ficha en el primer nivel de la carpeta. Es también la base de conocimiento de las corridas de oracle (`--kb kb/<tema>`). |
| `manifest.json` | Manifiesto de NGR: los recibos de los recursos incorporados (`scaffolds`) y la lista de documentos (`artifacts`). |
| `bib/` | `apa.csl` y `verri.bib`, de la base de NGR. |
| `yml/`, `styles/`, `lua/` | Recursos de formato del scaffold `sha`. Los administra `ngr pull`; no se editan a mano. |
| `html/<tema>/` | Salida renderizada (`index.html` y sus librerías). Git la ignora; se regenera con `ngr render`. |

oracle crea `sessions/`, `md/` y `bib/` en la raíz del repositorio cuando corre:
los prompts y los documentos compilados quedan en `md/`, y sus bibliografías en `bib/`.

## Temas

Cada tema lleva un código corto (`A1`, `A2`, ...), que es su nombre en
`_master/`, `kb/`, `html/` y el manifiesto. Esta tabla dice qué es cada uno.

| Tema | Documento | Master | Salida |
|---|---|---|---|
| `A1` | Remote Study Plan: Biomedical Engineering Foundation for a Computer Science Student | `_master/A1.qmd` | `html/A1/index.html` |

## Renderizar

Desde la raíz del repositorio:

```text
ngr render --manifest manifest.json --only <tema> --dry-run
ngr render --manifest manifest.json --only <tema>
```

Sin `--only` se renderizan todos los documentos del manifiesto. El render
necesita `quarto` y R con `knitr`, porque `yml/_quarto.yml` declara
`engine: knitr`.

## Agregar un tema

1. Crear `kb/<tema>/` con sus fichas. Cada ficha empieza con un título de nivel 1.
2. Crear `_master/<tema>.qmd` con `title`, `lang: en` y un `include` por ficha,
   con la ruta desde la raíz: `{{< include /kb/<tema>/<ficha>.md >}}`.
3. Agregar el documento a `artifacts` en `manifest.json`, sin tocar `scaffolds`:

   ```json
   {
     "alias": "<tema>",
     "kind": "quarto",
     "renderSource": "_master/<tema>.qmd",
     "profile": "html",
     "path": "html/<tema>",
     "required": true,
     "siteSlug": null,
     "domain": null
   }
   ```

4. Renderizar y abrir `html/<tema>/index.html`.

## Recursos de formato

```text
ngr status --check
ngr pull
```

`ngr status --check` compara `bib/`, `yml/`, `styles/` y `lua/` con sus
fuentes, y `ngr pull` los actualiza desde las fuentes que registra
`manifest.json`.

## Historia

Hasta el commit `087dec8` de la rama `main`, el repositorio contenía un
relevamiento de planes de estudio y programas de carreras (UNCUYO, UBA, UNER,
UM, Stanford y MIT). Ese material se lee desde Git:

```text
git ls-tree -r --name-only 087dec8
git show 087dec8:<ruta>
```
