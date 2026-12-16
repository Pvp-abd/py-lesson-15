print("word count")
with open ("qrs.txt","r")as f:
    for line in f:
        words=line.split()
        print("number of the words are",len(words),"the words are",line.strip())
        
