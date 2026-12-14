hint={}
for row in Path('hints.txt').read_text(encoding='utf-8-sig').splitlines():
 name,num,ex,why=row.split('|');assert name in keys,name
 hint[name]=(num,ex,why)
