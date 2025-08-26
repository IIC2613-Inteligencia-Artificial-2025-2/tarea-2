"""
Uso:
    python visualizer.py [archivo.lp] [test.lp] [salida.html]
    Flags opcionales:
        --fast        -> busca una solución rápida (no óptima)
        --timeout N   -> tiempo máximo para clingo en segundos

IMPORTANTE: NO MODIFICAR ESTE ARCHIVO.
"""

import re
import sys
import html
import subprocess
import os
from collections import defaultdict

# ======== Config por defecto ========
DEFAULT_GRID_W = 10
DEFAULT_GRID_H = 10
# Mapeo de colores ASP -> CSS
COLOR_MAP = {
    'azul': '#209cee',
    'amarillo': '#ffdd57',
    'rojo': '#ff3860',
    'verde': '#23d160'
}
PATTERNS = {
    0: "none",
    1: "repeating-linear-gradient(45deg, transparent, transparent 2px, rgba(0,0,0,0.3) 2px, rgba(0,0,0,0.3) 4px)",
    2: "repeating-linear-gradient(-45deg, transparent, transparent 2px, rgba(0,0,0,0.3) 2px, rgba(0,0,0,0.3) 4px)",
    3: "radial-gradient(circle, rgba(0,0,0,0.3) 20%, transparent 20%)",
    4: "repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.3) 2px, rgba(0,0,0,0.3) 4px)",
}
DEFAULT_COLOR = '#b5b5b5'
OVERLAP_TEXT = 'X'
OVERLAP_BG = '#111'  # negro
TEXT_COLOR_ON_DARK = '#fff'
BORDER_COLOR = '#000'
BORDER_WIDTH = '2px'

# ======== Regex ========
RE_COLOC = re.compile(r"colocacion\((\d+),(\d+),(\d+),([a-zA-Z0-9_]+),([a-zA-Z0-9_]+)\)")
RE_BLOQUE = re.compile(r"bloque\(([a-zA-Z0-9_]+),(-?\d+),(-?\d+)\)")
RE_COLOR_SUPERIOR = re.compile(r"color_superior\((\d+),(\d+),([a-zA-Z_]+)\)")
RE_ANCHO_ANY = re.compile(r"\bancho\((\d+)\)")
RE_ALTO_ANY  = re.compile(r"\balto\((\d+)\)")

def shape_label(t: str) -> str:
    # Línea recta
    if t.startswith('lineal'):
        return 'I'
    # Cuadrado 2x2
    if t.startswith('cuadrado'):
        return '□'
    # Piezas en L 2x3
    if t.startswith('l2x3'):
        return 'L'
    # Fallback
    return t[0].upper()

def extract_last_model(clingo_output):
    lines = clingo_output.splitlines()
    answer_indices = [i for i, line in enumerate(lines) if line.startswith('Answer:')]
    if not answer_indices:
        print("⚠️  No se encontraron modelos (Answer:) en el output")
        return clingo_output
    last_answer_idx = answer_indices[-1]
    model_lines = []
    for i in range(last_answer_idx + 1, len(lines)):
        line = lines[i].strip()
        if not line or line.startswith(('Optimization:', 'SATISFIABLE', 'OPTIMUM FOUND')):
            break
        model_lines.append(line)
    last_model = ' '.join(model_lines)
    return last_model

def run_clingo(asp_files, find_optimum=True, time_limit=300):
    try:
        if find_optimum:
            cmd = ['clingo', *asp_files, '--opt-mode=optN', '-t', '4']
            print("Buscando solución óptima...")
        else:
            cmd = ['clingo', *asp_files, '-n', '1']
            print("Buscando una solución rápida...")

        print(f"Ejecutando: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=time_limit)
        output = result.stdout

        # Códigos “normales” de clingo: 0(ok), 10(SAT), 20(UNSAT), 30(OPT)
        if result.returncode in (0, 10, 20, 30):
            if "UNSATISFIABLE" in output:
                print("❌ Problema insatisfacible (sin modelos).")
                # Devolvemos el stdout para que el resto del flujo siga (render vacío).
                return output
            # SAT/OPT: extraer último modelo
            if find_optimum:
                return extract_last_model(output)
            # En modo rápido, si quieres también extraer el último:
            return extract_last_model(output)
        else:
            # Error real (no UNSAT)
            print(f"Error de clingo (código {result.returncode}): {result.stderr.strip()}")
            sys.exit(1)

    except subprocess.TimeoutExpired:
        print(f"⏰ Tiempo agotado ({time_limit}s)")
        if find_optimum:
            print("Prueba con: python visualizer.py --fast")
        sys.exit(1)

def read_dimensions_from_asp(asp_files):
    """Intenta leer ancho/alto del archivo ASP. Devuelve (W,H) o (None,None) si no se encuentran."""
    W = H = None
    for path in asp_files:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                txt = f.read()
            mW = RE_ANCHO_ANY.search(txt)
            mH = RE_ALTO_ANY.search(txt)
            if mW: W = int(mW.group(1))
            if mH: H = int(mH.group(1))
        except Exception:
            pass
    return W, H

def read_dimensions_from_model(model_txt):
    """Lee ancho/alto del TEXTO DEL MODELO (por #show)."""
    mW = RE_ANCHO_ANY.search(model_txt)
    mH = RE_ALTO_ANY.search(model_txt)
    W = int(mW.group(1)) if mW else None
    H = int(mH.group(1)) if mH else None
    return W, H

def parse_atoms(txt):
    coloc = []  # (x,y,z,t,c)
    bloques = defaultdict(list)  # t -> [(dx,dy), ...]
    colores_superiores = []  # (x,y,c)

    for m in RE_COLOC.finditer(txt):
        x, y, z = map(int, m.group(1, 2, 3))
        t = m.group(4)
        c = m.group(5)
        coloc.append((x, y, z, t, c))

    for m in RE_BLOQUE.finditer(txt):
        t = m.group(1)
        dx, dy = int(m.group(2)), int(m.group(3))
        bloques[t].append((dx, dy))

    for m in RE_COLOR_SUPERIOR.finditer(txt):
        x, y = map(int, m.group(1, 2))
        c = m.group(3)
        colores_superiores.append((x, y, c))

    return coloc, bloques, colores_superiores

def infer_grid_size(coloc, bloques, colores_superiores, fallback_W, fallback_H):
    """Si no hay ancho/alto explícitos, infiere tamaño mínimo que cubra todos los átomos."""
    max_x = -1
    max_y = -1

    # Expandir colocaciones con bloques para cubrir todas las celdas pintadas
    for (x0, y0, z, t, c) in coloc:
        offs = bloques.get(t, [(0,0)])
        for dx, dy in offs:
            max_x = max(max_x, x0 + dx)
            max_y = max(max_y, y0 + dy)

    for x, y, _ in colores_superiores:
        max_x = max(max_x, x)
        max_y = max(max_y, y)

    # si no encontramos nada, usar fallback
    if max_x < 0 or max_y < 0:
        return fallback_W or DEFAULT_GRID_W, fallback_H or DEFAULT_GRID_H

    # como índices van de 0..max, el tamaño es max+1
    W = max_x + 1
    H = max_y + 1
    return W, H

def build_layers(coloc, bloques, grid_w, grid_h, layers_present):
    # patrón por *instancia de pieza* (no solo por forma)
    inst_pattern = {}
    for i, inst in enumerate(coloc):
        inst_pattern[inst] = (i % len(PATTERNS))

    # grids[z][y][x] = dict(text, bg, fg, border, pattern)
    grids = {z: [[{'text': '', 'bg': '', 'fg': '', 'border': '', 'pattern': ''}
                 for _ in range(grid_w)] for _ in range(grid_h)] for z in layers_present}

    def place(z, x, y, color_css, pattern, label='', piece_id=None):
        if not (0 <= x < grid_w and 0 <= y < grid_h and z in grids):
            return
        cell = grids[z][y][x]
        if cell['bg'] and cell['bg'] != OVERLAP_BG:
            # ya ocupado -> tope
            cell['text'] = OVERLAP_TEXT
            cell['bg'] = OVERLAP_BG
            cell['fg'] = TEXT_COLOR_ON_DARK
            cell['border'] = ''
            cell['pattern'] = ''
        elif not cell['bg']:
            cell['text'] = label
            cell['bg'] = color_css
            cell['fg'] = ''
            cell['border'] = BORDER_COLOR if piece_id is not None else ''
            cell['pattern'] = pattern

    for i, (x0, y0, z, t, c) in enumerate(coloc):
        color_css = COLOR_MAP.get(c, DEFAULT_COLOR)
        pattern_id = i % len(PATTERNS)
        pattern_css = PATTERNS[pattern_id]
        label = shape_label(t)
        offs = bloques.get(t, [(0, 0)])
        for dx, dy in offs:
            place(z, x0 + dx, y0 + dy, color_css, pattern_css, label, pattern_id)

    return grids

def build_top_layer(colores_superiores, grid_w, grid_h):
    top_grid = [[{'text': '', 'bg': '', 'fg': ''} for _ in range(grid_w)] for _ in range(grid_h)]
    for x, y, c in colores_superiores:
        if 0 <= x < grid_w and 0 <= y < grid_h:
            color_css = COLOR_MAP.get(c, DEFAULT_COLOR)
            top_grid[y][x]['bg'] = color_css
            top_grid[y][x]['text'] = c[0].upper()
    return top_grid

def render_table_with_headers(grid, grid_w, grid_h):
    """Renderiza una tabla con encabezado de columna (X) y encabezado de fila (Y)."""
    rows = []

    # Header row: esquina vacía + X indices
    header_cells = ["<th class='hdr corner'>&nbsp;</th>"]
    for x in range(grid_w):
        header_cells.append(f"<th class='hdr xhdr'>{x}</th>")
    rows.append("<tr>" + "".join(header_cells) + "</tr>")

    # Body rows with Y header
    for y in range(grid_h):
        tds = [f"<th class='hdr yhdr'>{y}</th>"]
        for x in range(grid_w):
            cell = grid[y][x]
            bg = cell.get('bg','') or ''
            fg = cell.get('fg','') or ''
            border = cell.get('border','') or ''
            pattern = cell.get('pattern','') or ''
            text = html.escape(cell.get('text','') or '')

            style = []
            if bg:
                style.append(f"background:{bg}")
            if pattern and pattern != "none":
                style.append(f"background-image:{pattern}")
            if border:
                style.append(f"border: {BORDER_WIDTH} solid {border}")
            if fg:
                style.append(f"color:{fg}")

            tds.append(f"<td style='{';'.join(style)}'>{text or '&nbsp;'}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")

    return "<table class='grid table is-bordered is-narrow is-hoverable'>" + "".join(rows) + "</table>"

def render_html(grids, top_grid, out_html_path, grid_w, grid_h, layers_present):
    css = f"""
    .grid {{ border-collapse: collapse; }}
    .grid td, .grid th {{
        width: 28px;
        height: 28px;
        border: 1px solid #ddd;
        text-align: center;
        vertical-align: middle;
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
        font-size: 12px;
        position: relative;
    }}
    .grid th.hdr {{
        background: rgba(0,0,0,0.04);
        font-weight: 700;
    }}
    .grid th.corner {{ background: transparent; border: none; }}
    .layer-title {{ margin: 0.75rem 0 0.5rem; font-weight: 700; }}
    .wrap {{ padding: 1rem; max-width: 1200px; margin: 0 auto; }}
    .legend {{ display: flex; gap: .75rem; align-items: center; flex-wrap: wrap; margin-bottom: .75rem; }}
    .chip {{ display: inline-flex; align-items: center; gap: .4rem; padding: .15rem .5rem; border-radius: 999px; border: 1px solid #e5e5e5; }}
    .swatch {{ width: 14px; height: 14px; border-radius: 3px; display: inline-block; border: 1px solid rgba(0,0,0,.1); }}
    .pattern-demo {{ width: 20px; height: 20px; display: inline-block; border: 1px solid #ccc; margin-right: 5px; }}
    .axes-note {{ margin:.25rem 0 .75rem; font-size: 12px; opacity:.8; }}
    .layer-controls .button {{ padding: .2rem .5rem; }}
    @media (prefers-color-scheme: dark) {{ body {{ background:#0b0b0c; color:#f1f1f1; }} .grid td, .grid th {{ border-color:#333; }} .chip {{ border-color:#333; }} }}
    """

    # Leyenda de colores
    legend_items = ''.join(
        f"<span class='chip'><span class='swatch' style='background:{css}'></span>{html.escape(name)}</span>"
        for name, css in COLOR_MAP.items()
    )
    legend_items += f"<span class='chip'><span class='swatch' style='background:{OVERLAP_BG}'></span>tope (X)</span>"

    # Leyenda de patrones
    pattern_legend = "<div style='margin-top: 6px;'><strong>Patrones:</strong> "
    for i, pattern in PATTERNS.items():
        if i > 0:
            pattern_legend += f"<span class='chip'><span class='pattern-demo' style='background-image: {pattern}; background-color:white'></span>Patrón {i}</span>"
    pattern_legend += "</div>"

    # Nota de ejes
    axes_note = "<div class='axes-note'>Ejes: X → (crece hacia la derecha), Y ↓ (crece hacia abajo). Indices 0..N-1.</div>"

    # Nota de ejes
    axes_note = "<div class='axes-note'>Ejes: X → (crece hacia la derecha), Y ↓ (crece hacia abajo). Indices 0..N-1.</div>"

    # Todas las tablas de capas (una por Z), ocultas salvo la visible
    layer_tables_html = ''.join(
        f"<div class='layer-table' data-z='{z}' style='display:none'>{render_table_with_headers(grids[z], grid_w, grid_h)}</div>"
        for z in layers_present
    )

    # Controles de navegación de capas
    controls_html = f"""
    <div class='layer-controls' style='display:flex;align-items:center;gap:.5rem;margin:.5rem 0 0'>
      <button id='prevLayer' class='button is-small'>Anterior</button>
      <span id='layerIndicator' class='tag is-info is-light'></span>
      <button id='nextLayer' class='button is-small'>Siguiente</button>
      <input id='layerSlider' type='range' min='0' max='{len(layers_present)-1}' value='0' style='width:160px;margin-left:.5rem'>
    </div>
    """

    # Vista superior (top view)
    converted_top = [[{'text': cell['text'], 'bg': cell['bg'], 'fg': cell.get('fg','')} for cell in row] for row in top_grid]
    top_table_html = render_table_with_headers(converted_top, grid_w, grid_h)

    # Dos columnas: izquierda navegable por capas, derecha top view
    columns_html = f"""
    <div class="columns is-variable is-5">
      <div class="column">
        <h2 class="layer-title">Capas</h2>
        {axes_note}
        <div id="layerViewer">
          {layer_tables_html}
        </div>
        {controls_html}
      </div>
      <div class="column">
        <h2 class="layer-title">Vista superior</h2>
        {axes_note}
        {top_table_html}
      </div>
    </div>
    """

    # Script de navegación de capas
    nav_js = """
<script>
(function(){
  const layers = Array.from(document.querySelectorAll('.layer-table'));
  const prev = document.getElementById('prevLayer');
  const next = document.getElementById('nextLayer');
  const ind  = document.getElementById('layerIndicator');
  const rng  = document.getElementById('layerSlider');
  if (!layers.length) return;

  let ix = 0;
  function show(i){
    ix = Math.max(0, Math.min(i, layers.length - 1));
    layers.forEach((el,j) => el.style.display = (j === ix ? 'block' : 'none'));
    const z = layers[ix].dataset.z;
    ind.textContent = `Capa z=${z} (${ix+1}/${layers.length})`;
    if (rng) rng.value = ix;
    if (prev) prev.disabled = ix === 0;
    if (next) next.disabled = ix === layers.length - 1;
  }
  if (prev) prev.onclick = () => show(ix - 1);
  if (next) next.onclick = () => show(ix + 1);
  if (rng)  rng.oninput  = (e) => show(+e.target.value);

  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft')  show(ix - 1);
    if (e.key === 'ArrowRight') show(ix + 1);
  });

  show(0);
})();
</script>
"""

    html_doc = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Visualización Clingo</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bulma@1.0.2/css/bulma.min.css">
  <style>{css}</style>
</head>
<body>
  <section class="section">
    <div class="wrap">
      <h1 class="title is-4">Visualización de capas</h1>
      <div class="legend">{legend_items}{pattern_legend}</div>
      {columns_html}
    </div>
  </section>
  {nav_js}
</body>
</html>"""

    with open(out_html_path, 'w', encoding='utf-8') as f:
        f.write(html_doc)

def main():
    # Args
    find_optimum = True
    time_limit = 300
    asp_files = []
    out_file = 'visualizacion.html'

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == '--fast':
            find_optimum = False
        elif args[i] == '--timeout' and i + 1 < len(args):
            time_limit = int(args[i + 1])
            i += 1
        elif args[i].endswith('.lp'):
            asp_files.append(args[i])
        elif args[i].endswith('.html'):
            out_file = args[i]
        i += 1

    if not asp_files:
        print("❌ No se especificó archivo .lp y refactor_graph.lp no existe")
        sys.exit(1)

    print(f"🎯 Modo: {'Óptimo' if find_optimum else 'Rápido'}")
    print(f"⏱️  Timeout: {time_limit} s")
    print("📦 Archivos ASP:", ", ".join(asp_files))
    # Ejecutar clingo y extraer último modelo
    model_txt = run_clingo(asp_files, find_optimum, time_limit)
    if "UNSATISFIABLE" in model_txt:
        print("➡️  Renderizaré el tablero vacío con el tamaño definido (o inferido).")

    # Parsear átomos
    coloc, bloques, colores_superiores = parse_atoms(model_txt)
    print(f"📊 Piezas colocadas: {len(coloc)}")
    print(f"🧱 Bloques definidos: {len(bloques)}")
    print(f"🎨 Colores superiores: {len(colores_superiores)}")

    # Determinar dimensiones
    model_W, model_H = read_dimensions_from_model(model_txt)
    asp_W, asp_H = read_dimensions_from_asp(asp_files)
    # 3) Decidir
    if model_W is not None and model_H is not None:
        grid_w, grid_h = model_W, model_H
        src = "(modelo)"
    elif asp_W is not None and asp_H is not None:
        grid_w, grid_h = asp_W, asp_H
        src = "(ASP)"
    else:
        grid_w, grid_h = infer_grid_size(coloc, bloques, colores_superiores, None, None)
        src = "(inferido)"

    print(f"🗺️  Tamaño del tablero: {grid_w}×{grid_h} {src}")

    # Determinar capas presentes
    layers_present = sorted({z for (_,_,z,_,_) in coloc}) or [0]
    print(f"🧭 Capas presentes: {layers_present}")

    # Construir grids y top view
    grids = build_layers(coloc, bloques, grid_w, grid_h, layers_present)
    top_grid = build_top_layer(colores_superiores, grid_w, grid_h)

    # Render HTML
    render_html(grids, top_grid, out_file, grid_w, grid_h, layers_present)
    print(f"📄 Visualización generada en: {out_file}")

if __name__ == '__main__':
    main()