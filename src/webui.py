import marimo

__generated_with = "0.26.0"
app = marimo.App(width="full", app_title="Bench · Bio tools")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.Html('''<style>
    .bench-hero {padding:30px 34px;background:linear-gradient(115deg,#103c40,#17665f);border-radius:20px;color:#fff;margin-bottom:20px}
    .bench-hero h1 {font-size:38px;letter-spacing:-1.5px;margin:8px 0;color:white}
    .bench-hero p {color:#d0e8e2;margin:0;max-width:680px;font-size:16px}
    .bench-tag {font-size:11px;letter-spacing:2px;font-weight:700;color:#9ed7bc}
    </style><div class="bench-hero"><span class="bench-tag">BENCH / BIO TOOLS</span><h1>From measurements to insight.</h1><p>Explore your elution fractions and plan your next culture measurement. Two small tools for everyday bench work.</p></div>''')
    return


@app.cell
def _(mo):
    mo.Html("""
    <style>
      .bench-tools {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(min(100%, 19rem), 1fr));
        gap: 1rem;
      }
      .bench-tool, .bench-tool:visited {
        --accent: #168577;
        display: grid;
        grid-template-columns: 1fr auto;
        gap: .5rem 1rem;
        align-content: start;
        padding: 1.5rem;
        border: 1px solid color-mix(in srgb, currentColor 20%, transparent);
        border-top: 4px solid var(--accent);
        border-radius: 1rem;
        background: color-mix(in srgb, var(--accent) 7%, transparent);
        color: inherit;
        text-decoration: none;
        transition: background .15s, box-shadow .15s;
      }
      .bench-tool--growth, .bench-tool--growth:visited { --accent: #c77638; }
      .bench-tool:hover, .bench-tool:focus-visible {
        background: color-mix(in srgb, var(--accent) 14%, transparent);
        box-shadow: 0 4px 16px #0002;
      }
      .bench-tool:focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }
      .bench-tool h3 { margin: 0; font-size: 1.25rem; }
      .bench-tool p { grid-column: 1 / -1; margin: 0; line-height: 1.5; }
      .bench-tool-arrow { font-size: 1.25rem; line-height: 1; }
      @media (prefers-reduced-motion: reduce) {
        .bench-tool { transition: none; }
      }
    </style>
    <nav aria-labelledby="bench-tools-title">
      <h2 id="bench-tools-title">Choose a tool</h2>
      <div class="bench-tools">
        <a class="bench-tool" href="./elution/">
          <h3>Elution profiling</h3>
          <span class="bench-tool-arrow" aria-hidden="true">→</span>
          <p>Plot fraction measurements and compare peak signals.</p>
        </a>
        <a class="bench-tool bench-tool--growth" href="./growth/">
          <h3>OD600 time predictor</h3>
          <span class="bench-tool-arrow" aria-hidden="true">→</span>
          <p>Fit growth curves and estimate when cultures reach a target OD600.</p>
        </a>
      </div>
    </nav>
    """)
    return


if __name__ == "__main__":
    app.run()
