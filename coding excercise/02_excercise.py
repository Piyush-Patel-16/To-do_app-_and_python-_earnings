filenames = ['doc.txt', 'report.txt', 'presentation.txt']

for i in filenames:
    f = open(f"{i}",'w')
    f.write("hello")
    f.close()
    