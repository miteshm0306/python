import shutil
import os

f = open("sample.txt", "w")
f.write("marwadi university mca")
f.close()

shutil.copy("sample.txt", "copy_sample.txt")
print("file copied")

os.mkdir("backup")
shutil.move("copy_sample.txt", "backup/copy_sample.txt")
print("file moved")

shutil.rmtree("backup")
os.remove("sample.txt")
print("files and folder deleted")
