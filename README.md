# Bench · Bio tools

A marimo WebAssembly app with two GUIs, based on the supplied Obsidian examples:

- **Elution profiling:** CSV paste/upload, any number of samples, stage shading, adjustable axis limits, peak summaries, PNG and SVG export.
- **OD600 predictor:** independent nonlinear exponential fits for each flask, target timestamps, doubling times, growth rates, R² and CSV/SVG downloads. Excludes zeros and supports a selectable fit window to omit lag-phase readings.

## Run

Install [uv](https://docs.astral.sh/uv/) and use Python 3.11+. uv installs the project dependencies from `uv.lock` automatically.

```bash
./script/run_webui.sh
```

The script runs without interactive prompts and serves the app until stopped with Ctrl+C. Set `PORT` to change the default port. Open <http://localhost:8000>. The exported app runs Python in the browser using Pyodide. Initial loading needs internet access for the marimo runtime and scientific packages. Input data stays in the browser; download results before closing or refreshing. Form submissions update each tool independently.

The home page links to both standalone apps. To edit one directly, use `uv run marimo edit src/modules/growth/ui.py` or `uv run marimo edit src/modules/elution/ui.py`. Replace `edit` with `run` for a local Python-backed preview.

## Build and host

```bash
./script/build_webui.sh
```

Serve the generated `web_ui/` directory from any static HTTP host (including GitHub Pages). Use HTTP rather than opening HTML as a local file. No Python server is required in production. The build follows [marimo's WASM export workflow](https://docs.marimo.io/guides/exporting/webassembly_html/).

## Data formats

Elution CSV starts with `Fraction,Group,Sample A,Sample B`; every subsequent row contains a fraction label, wash-stage label, and numeric measurements. Add as many sample columns as needed in either tool. A trailing comma on every row is accepted. The example defaults to a y maximum of 12, as in the original script: higher values remain in the data and are counted in the summary. Set the maximum to zero for automatic scaling.

Growth CSV starts with `Time,Flask 1,Flask 2`. Times use `HH:MM` on the culture-start date, `HH:MM+1` on the next day, and so on. Enter the culture start as `YYYY-MM-DD HH:MM`. Supply at least three positive readings per flask in the fit window. The fit minimizes OD-space residuals, matching the original SciPy approach, with the time origin shifted for numerical stability. Predictions assume continued exponential growth and do not model lag or saturation; R² measures agreement with included observations, not forecast certainty. Chart extrapolation is capped at seven days; the table still reports the calculated target time.

The launcher is in `src/webui.py`. Each tool has its own `ui.py` and `graphing.py` in `src/modules/`. The original example notebooks are in `src/examples/`.
