import os
print("merging two files together")
if os.path.exists("abc.txt"):
    print("the file already exit")
else :
    print("the file doesnt exit")
line=""
with open("lmnop.txt","r")as f:
    line+="my detals//////////////////////////////////////////////////////////////////////////////////////////////////////////////////\n"
    line+=f.read()+"\n"

with open("qrs.txt","r")as f:
    line+="my school detals//////////////////////////////////////////////////////////////////////////////////////////////////////////////////\n"
    line+=f.read()+"\n"
with open("abc.txt","w")as f:
    f.write(line)
    print("all the contents have bin saved  to abc.txt")