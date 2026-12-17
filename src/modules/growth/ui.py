import marimo

app = marimo.App(width="full", app_title="OD600 time predictor")


@app.cell
def _():
    import sys

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy  # Discover NumPy when loading packages in the browser.
    import csv
    import io
    from datetime import datetime
    import scipy  # Discover SciPy when loading packages in the browser.
    from src.modules.common import figure_bytes, read_data
    if sys.platform == "emscripten":
        # Marimo exports sibling files as top-level modules.
        from graphing import plot_growth
    else:
        from src.modules.growth.graphing import plot_growth
    return mo, plt, figure_bytes, read_data, plot_growth, csv, io, datetime


@app.cell
def _(mo):
    growth_csv = mo.ui.text_area(value="Time,Flask 1,Flask 2\n18:00,0,0\n11:09+1,0.08,0.11\n13:51+1,0.11,0.14\n16:12+1,0.18,0.23", rows=8, label="Culture measurements · CSV", full_width=True)
    growth_upload = mo.ui.file(filetypes=[".csv"], label="Or upload CSV (overrides pasted data)")
    start_text = mo.ui.text(value="2026-11-16 18:00", label="Culture start · YYYY-MM-DD HH:MM", full_width=True)
    target = mo.ui.number(start=0.001, value=0.6, step=0.05, label="Target OD600")
    fit_from = mo.ui.number(start=0, value=0, step=1, label="Fit measurements from elapsed hour")
    growth_form = mo.ui.dictionary({"csv": growth_csv, "upload": growth_upload, "start": start_text, "target": target, "from": fit_from}).form(submit_button_label="Predict target times", bordered=False)
    return (growth_form,)


@app.cell
def _(growth_form, read_data, plot_growth, plt, mo, figure_bytes, csv, io, datetime):
    growth_result = mo.callout("Select Predict target times to fit the example cultures.", kind="info")
    if growth_form.value is not None:
        try:
            _v = growth_form.value
            _start = datetime.strptime(_v["start"], "%Y-%m-%d %H:%M")
            _names, _labels, _groups, _data = read_data(_v["csv"], _v["upload"])
            _fig, _rows, _messages = plot_growth(_names, _labels, _data, _start, _v["target"], _v["from"])
            _buffer = io.StringIO()
            if _rows:
                _writer = csv.DictWriter(_buffer, fieldnames=list(_rows[0]))
                _writer.writeheader()
                _writer.writerows(_rows)
            growth_result = mo.vstack([mo.md("### Target-time predictions\nExponential fits use positive readings in the fit window. Extrapolations assume continued exponential growth; the chart extends at most 7 days beyond the latest reading."), *[mo.callout(_message, kind="warn") for _message in _messages], mo.ui.table(_rows, selection=None) if _rows else mo.md("No cultures could be fitted."), _fig, mo.hstack([mo.download(_buffer.getvalue().encode(), filename="od600-predictions.csv", label="Download predictions"), mo.download(figure_bytes(_fig, "svg"), filename="od600-growth.svg", label="Download SVG")], justify="start")])
            plt.close(_fig)
        except ValueError as _exc:
            growth_result = mo.callout(str(_exc), kind="warn")
    return (growth_result,)


@app.cell
def _(mo, growth_form, growth_result):
    mo.vstack([
        mo.md("[← Back to tools](../)").style({
            "display": "inline-block",
            "padding": "0.25rem 0.75rem",
            "border": "1px solid currentColor",
            "border-radius": "0.5rem",
        }),
        mo.md("# OD600 time predictor\nFit each flask independently and estimate when it will reach your target OD600."),
        mo.hstack([mo.vstack([growth_form, mo.md("**CSV format:** `Time,Flask 1,Flask 2`\n\nUse `11:09+1` for the following day. Zero readings appear on the plot but are excluded from fitting. Choose a later fit start to omit the lag phase. Times use your entered local clock.")]), growth_result], widths=[1, 2], align="start", gap=2),
    ])
    return


if __name__ == "__main__":
    app.run()
