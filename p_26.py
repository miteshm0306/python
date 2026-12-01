import os
import sys

print("current directory:", os.getcwd())
print("files in directory:", os.listdir())

os.mkdir("test_folder")
print("folder created")

os.rmdir("test_folder")
print("folder removed")

print("python version:", sys.version)
print("platform:", sys.platform)
