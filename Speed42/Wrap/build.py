from pathlib import Path
folder=Path('Speed42/Wrap')
exec((folder/'route.py').read_text())
exec((folder/'fold.py').read_text())
exec((folder/'export.py').read_text())
