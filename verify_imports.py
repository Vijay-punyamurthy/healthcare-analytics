import sys
import importlib
packages = [
    'pandas', 'numpy', 'matplotlib.pyplot', 'seaborn',
    'sklearn.model_selection', 'sklearn.preprocessing',
    'sklearn.ensemble', 'sklearn.linear_model', 'sklearn.metrics',
    'warnings', 'os', 'datetime'
]
failed = []
for pkg in packages:
    try:
        importlib.import_module(pkg)
    except Exception as e:
        failed.append((pkg, str(e)))
print('PYTHON', sys.version)
if failed:
    print('FAILED IMPORTS:')
    for pkg, err in failed:
        print(pkg, err)
    raise SystemExit(1)
else:
    print('ALL IMPORTS OK')
