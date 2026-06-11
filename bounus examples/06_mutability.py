filenames = ['1.Raw Data.txt','2.Reports.txt','3.Presentation.txt']

for filename in filenames:
    filename = filename.replace('.','_',1)
    
    # will raise an erroe as string data type does mot support data assignment
    
    # so we create a new string using .replace()
    
    print(filename)