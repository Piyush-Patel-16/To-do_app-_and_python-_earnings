contents = ["All corrots are to be sliced longitudinally.","The carrots were reportedly sliced"]

filenames = ['doc.txt','report.txt','presentation.txt']

for i in filenames:
    file = open(f"../files/{i}","w")
    for j in contents:
        file.write(j)
        
    file.close()
    
    
    
    
# could have also done this


#contents = ["All carrots are to be sliced "
 #           "longitudinally.",
  #          "The carrots were reportedly sliced.",
   #         "The slicing process was well presented."]

#filenames = ["doc.txt", "report.txt", "presentation.txt"]

#for content, filename in zip(contents, filenames):
 #   file = open(f"../files/{filename}", 'w')
  #  file.write(content)


#a = "I am a string " \
#    "on my " \
 #   "own"