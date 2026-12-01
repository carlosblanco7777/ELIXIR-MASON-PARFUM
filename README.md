# MAISON ÉLIXIR — Catálogo de perfumería

## Inicio fácil en Windows
1. Descomprime el ZIP.
2. Abre la carpeta `maison_elixir_catalogo` en VS Code o en el Explorador.
3. Haz doble clic en `INICIAR_MAISON_ELIXIR.bat`.
4. La primera vez necesita conexión a internet para instalar Flask.
5. Abre Chrome en http://127.0.0.1:5000.
6. Para apagar la tienda, vuelve a la ventana negra y pulsa CTRL+C.

## Inicio manual desde VS Code
En PowerShell, dentro de esta carpeta:
```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```
Después visita http://127.0.0.1:5000.

## Contenido
- Catálogo con 90 fragancias.
- Búsqueda y filtros por género, colección y ocasión.
- Página individual por perfume.
- Descripciones y notas olfativas.
- Diseño adaptable a móvil y computador.
- Botones para volver al catálogo.
- Video promocional incluido.
- Flask (Python), HTML, CSS y JavaScript.

## Antes de vender
Las imágenes de frascos son ilustraciones genéricas, no fotografías oficiales de cada referencia. Sustitúyelas por fotografías propias o autorizadas.
Algunas notas son perfiles orientativos: verifica cada ficha con el fabricante o distribuidor antes de publicarla como información definitiva.
El video es una pieza genérica de presentación; puedes reemplazarlo por un video propio autorizado conservando el nombre `experiencia-perfume.mp4`.
Completa contacto, precios, disponibilidad, envíos, cambios y políticas comerciales antes de publicar.
