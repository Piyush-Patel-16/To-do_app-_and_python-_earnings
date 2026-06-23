import glob

myfiles = glob.glob("Glob_folder/*.txt")
for filepath in myfiles:
    with open(filepath,'r') as file:
        print(file.read()) # we can capitalise the content using .upper()