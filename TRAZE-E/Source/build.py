from pathlib import Path
for stage in ['init','parts','bend','bent','output','verify','catalog']:
 path=Path('TRAZE-E/Source')/(stage+'.py')
 exec(compile(path.read_text(),str(path),'exec'))
