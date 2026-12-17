import marimo

app = marimo.App(width="full", app_title="Elution profiling")


@app.cell
def _():
    import sys

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy  # Discover NumPy when loading packages in the browser.
    from src.modules.common import figure_bytes, read_data
    if sys.platform == "emscripten":
        # Marimo exports sibling files as top-level modules.
        from graphing import plot_elution
    else:
        from src.modules.elution.graphing import plot_elution
    return mo, plt, figure_bytes, read_data, plot_elution


@app.cell
def _(mo):
    elution_csv = mo.ui.text_area(value='Fraction,Group,PCTA 1,PCTA 2\r\nFT,FT,57.7,49.91\r\nW-1,Wash,12.8,10.57\r\nW-2,Wash,0.61,0.49\r\nW-3,Wash,0.21,0.18\r\nW-4,Wash,0.11,0.11\r\nW1-1,W1,0.66,0.59\r\nW1-2,W1,8.67,9.48\r\nW1-3,W1,8.78,8.69\r\nW1-4,W1,5.6,4.99\r\nW1-5,W1,3.27,7.65\r\nW1-6,W1,2.52,2.98\r\nW1-7,W1,2.04,2.59\r\nW1-8,W1,1.73,0.89\r\nW1-9,W1,1.55,3.11\r\nW1-10,W1,1.46,5.33\r\nW2-1,W2,1.62,1.15\r\nW2-2,W2,2.76,0.69\r\nW2-3,W2,3.2,1.18\r\nW2-4,W2,2.53,2.6\r\nW2-5,W2,1.98,3.68\r\nW2-6,W2,1.65,0.56\r\nW2-7,W2,1.35,0.94\r\nW2-8,W2,1.1,0.71\r\nW2-9,W2,0.98,0.36\r\nW2-10,W2,0.0,0.28\r\nW3-1,W3,1.34,0.78\r\nW3-2,W3,2.33,0.58\r\nW3-3,W3,1.57,1.0\r\nW3-4,W3,0.93,0.14\r\nW3-5,W3,0.55,0.19\r\nW3-6,W3,0.43,0.38\r\nW3-7,W3,0.38,0.27\r\nW3-8,W3,0.33,0.24\r\nW3-9,W3,0.34,0.51\r\nW3-10,W3,0.32,0.25\r\nW4,W4,0.53,0.58\r\n', rows=11, label="Fraction data · CSV", full_width=True)
    elution_upload = mo.ui.file(filetypes=[".csv"], label="Or upload CSV (overrides pasted data)")
    y_label = mo.ui.text(value="Signal", label="Y-axis label", full_width=True)
    y_cap = mo.ui.number(start=0, value=12, label="Y-axis maximum (0 = automatic)")
    elution_form = mo.ui.dictionary({"csv": elution_csv, "upload": elution_upload, "ylabel": y_label, "cap": y_cap}).form(submit_button_label="Update profiles", bordered=False)
    return (elution_form,)


@app.cell
def _(elution_form, read_data, plot_elution, plt, mo, figure_bytes):
    elution_result = mo.callout("The example is ready. Select Update profiles to plot it.", kind="info")
    if elution_form.value is not None:
        try:
            _v = elution_form.value
            _names, _labels, _groups, _data = read_data(_v["csv"], _v["upload"], True)
            _fig, _summary = plot_elution(_names, _labels, _groups, _data, _v["ylabel"], _v["cap"])
            elution_result = mo.vstack([mo.md("### Elution profiles\nShaded bands follow the Group column; all measurements are retained in the downloads."), _fig, mo.ui.table(_summary, selection=None), mo.hstack([mo.download(figure_bytes(_fig, "svg"), filename="elution-profiles.svg", label="Download SVG"), mo.download(figure_bytes(_fig, "png"), filename="elution-profiles.png", label="Download PNG")], justify="start")])
            plt.close(_fig)
        except ValueError as _exc:
            elution_result = mo.callout(str(_exc), kind="warn")
    return (elution_result,)


@app.cell
def _(mo, elution_form, elution_result):
    mo.vstack([
        mo.md("[← Back to tools](../)").style({
            "display": "inline-block",
            "padding": "0.25rem 0.75rem",
            "border": "1px solid currentColor",
            "border-radius": "0.5rem",
        }),
        mo.md("# Elution profiling\nPaste fraction measurements below. Use one column per sample and a Group column for wash stages."),
        mo.hstack([mo.vstack([elution_form, mo.md("**CSV format:** `Fraction,Group,Sample A,Sample B`\n\nSet the axis maximum to 0 to show the full range, including flow-through peaks.")]), elution_result], widths=[1, 2], align="start", gap=2),
    ])
    return


if __name__ == "__main__":
    app.run()
