import os
if os.path.exists("abc.txt"):
    os.remove("abc.txt")
    print("file deleted")
else :
    print("file does not exit")