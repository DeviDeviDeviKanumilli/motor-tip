from pathlib import Path
for stage in ['start','gear','neck','sleeve','finish','explode']:
 path=Path('TRAZE-D/Source')/(stage+'.py')
 exec(compile(path.read_text(),str(path),'exec'))
