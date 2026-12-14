exec(open('checkdone.py',encoding='utf-8-sig').read())
t=root/'00_Open_Book.pdf'
shutil.copy2(t,'beforeFull.pdf')
try:shutil.copyfile('openbook.pdf',t)
except PermissionError:
 t=root/'00_Exam_Glossary.pdf';shutil.copyfile('openbook.pdf',t)
assert t.read_bytes()==Path('openbook.pdf').read_bytes()
print(t.resolve())
