"""-----------------------------------------------------------------------------------------------------------------------------------
LaTeXManager.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import pandas as pd


class LaTeXManager:
    def _generateLaTeXTable(self, df):
        LaTeX_code = "\\begin{table}[h]\n"
        LaTeX_code += "\\centering\n"
        LaTeX_code += "\\caption{Prediction results of screen components px and py.}\n"
        LaTeX_code += "\\begin{tabular}{ccccccccc}\n"
        LaTeX_code += "\\toprule\n"
        LaTeX_code += "\\multicolumn{1}{c}{} & \\multicolumn{2}{c}{\\textbf{Real}} & \\multicolumn{2}{c}{\\textbf{Predicted (mean) }} & \\multicolumn{2}{c}{\\textbf{ Std }} & \\multicolumn{2}{c}{\\textbf{Absolute Error }}\\\\\n"
        LaTeX_code += "\\cmidrule(rl){2-3} \\cmidrule(rl){4-5} \\cmidrule(rl){6-7} \\cmidrule(rl){8-9}\n"
        LaTeX_code += "\\textbf{Point ID} & {px} & {py} & {px} & {py} & {px} & {py}  & {px} & {py} \\\\\n"
        LaTeX_code += "\\midrule\n"

        for _, row in df.iterrows():
            LaTeX_code += " {} & {} & {} & {} & {} & {} & {} & {} & {} \\\\\n".format(
                row['Point ID'], row['px (Real)'], row['py (Real)'],
                row['px (Predicted)'], row['py (Predicted)'],
                row['px (Std)'], row['py (Std)'],
                row['px (Absolute Error)'], row['py (Absolute Error)']
            )

        LaTeX_code += "\\bottomrule\n"
        LaTeX_code += "\\end{tabular}\n"
        LaTeX_code += "\\end{table}\n"

        return LaTeX_code

    def _getLaTeXTable(self, predicted_px, predicted_py, px_std, py_std, px_abs, py_abs):
        data = {
            'Point ID': [1, 2, 3, 4, 5, 6, 7, 8, 9],
            'px (Real)': [-1, 1, 0, 1, -1, 0, 1, -1, 0],
            'py (Real)': [1, 0, -1, 1, 0, 1, -1, -1, 0],
            'px (Predicted)': predicted_px.round(3).astype(str),
            'py (Predicted)': predicted_py.round(3).astype(str),
            'px (Std)': px_std.round(3).astype(str),
            'py (Std)': py_std.round(3).astype(str),
            'px (Absolute Error)': px_abs.round(3).astype(str),
            'py (Absolute Error)': py_abs.round(3).astype(str)
        }

        df = pd.DataFrame(data)
        df[['Point ID', 'px (Real)', 'py (Real)']] = df[['Point ID', 'px (Real)', 'py (Real)']].astype(str)
        LaTeXTable = self._generateLaTeXTable(df)
        return LaTeXTable

    def writeLaTeXTable(self, filePath, fileName, predicted_px, predicted_py, px_std, py_std, px_abs, py_abs):
        LaTeXTable = self._getLaTeXTable(predicted_px, predicted_py, px_std, py_std, px_abs, py_abs)

        with open(filePath + '/' + fileName, 'w') as file:
            file.write(LaTeXTable)
