exec(open('pubopen.py').read().split('old=root')[0])
for p in d:
 if '기말 힌트' in p.get_text():print(p.number+1,p.get_text().count('기말 힌트'))
assert sum(p.get_text().count('기말 힌트') for p in d)==13
d[42].get_pixmap(matrix=fitz.Matrix(.55,.55)).save('hproof.jpg')
shutil.copy2(ix,'preHint.pdf')
shutil.copyfile('openbook.pdf',ix)
assert ix.read_bytes()==Path('openbook.pdf').read_bytes()
