from pathlib import Path
for stage in ['init','fabric','views','service','sections','check']:
 path=Path('TRAZE-D1/Source')/(stage+'.py')
 exec(compile(path.read_text(),str(path),'exec'))
