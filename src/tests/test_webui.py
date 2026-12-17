"""Exercise calculations and submitted notebook views without a browser."""
import ast
import inspect
import unittest
from pathlib import Path
from types import SimpleNamespace

from datetime import datetime

from src.modules.common import read_data
from src.modules.elution import ui as elution
from src.modules.growth import ui as growth
from src.modules.growth.graphing import elapsed_hours


class NotebookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cells = {}
        for notebook in (elution, growth):
            _, defs = notebook.app.run()
            tree = ast.parse(Path(notebook.__file__).read_text())
            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    node.decorator_list = []
                    scope = {}
                    exec(compile(ast.Module(body=[node], type_ignores=[]), '<cell>', 'exec'), scope)
                    fn = scope[node.name]
                    for returned in ast.walk(node):
                        if isinstance(returned, ast.Return) and isinstance(returned.value, ast.Tuple):
                            for name in returned.value.elts:
                                if isinstance(name, ast.Name):
                                    cls.cells[name.id] = fn, defs

    def render(self, result, form, value):
        fn, defs = self.cells[result]
        args = {key: defs[key] for key in inspect.signature(fn).parameters if key != form}
        args[form] = SimpleNamespace(value=value)
        return fn(**args)[0].text

    def test_growth_prediction(self):
        html = self.render('growth_result', 'growth_form', {'csv': 'Time,Flask\n18:00,0\n11:09+1,0.08\n13:51+1,0.11\n16:12+1,0.18', 'upload': [], 'start': '2026-11-16 18:00', 'target': .6, 'from': 0})
        self.assertIn('Download predictions', html)
        self.assertNotIn('unable to predict', html)
        self.assertNotIn('No cultures could be fitted', html)

    def test_elution_plot(self):
        html = self.render('elution_result', 'elution_form', {'csv': 'Fraction,Group,A\nFT,FT,50\nW1,Wash,2', 'upload': [], 'ylabel': 'Signal', 'cap': 12})
        self.assertIn('Download PNG', html)

    def test_bad_numeric_data(self):
        for value in ['nan', '-1', 'abc']:
            with self.assertRaises(ValueError):
                read_data(f'Time,A\n18:00,{value}\n19:00,1', [])

    def test_many_samples_and_trailing_commas(self):
        for grouped in (False, True):
            prefix = "Fraction,Group" if grouped else "Time"
            row1 = "FT,FT" if grouped else "18:00"
            row2 = "W1,Wash" if grouped else "19:00"
            names = [f"Sample {i}" for i in range(20)]
            text = prefix + "," + ",".join(names) + ",\n"
            text += row1 + "," + ",".join(["0"] * 20) + ",\n"
            text += row2 + "," + ",".join(["1"] * 20) + ",\n"
            parsed, _, _, values = read_data(text, [], grouped)
            self.assertEqual(parsed, names)
            self.assertEqual(values.shape, (2, 20))

    def test_overnight_times(self):
        start = datetime(2026, 11, 16, 18)
        hours = elapsed_hours(['18:00', '11:00+1'], start)
        self.assertEqual(list(hours), [0, 17])
        with self.assertRaises(ValueError):
            elapsed_hours(['18:00', '11:00'], start)

    def test_non_growing_culture(self):
        html = self.render('growth_result', 'growth_form', {'csv': 'Time,Flask\n18:00,0.3\n19:00,0.2\n20:00,0.1', 'upload': [], 'start': '2026-11-16 18:00', 'target': .6, 'from': 0})
        self.assertIn('No positive growth trend', html)


if __name__ == '__main__':
    unittest.main()
