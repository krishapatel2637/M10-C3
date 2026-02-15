import os

with open("Myself.txt", "w") as f:
    f.write("My name is Krisha.")

with open("Myself.txt", "r") as f:
    text = f.read()
    print(text.split())

if os.path.exists("My_File.txt"):
    print("My_File exists")
else:
    print("My_File not exists")

    with open("My_File.txt", "w") as f:
        f.write("My name is Krisha.")

if os.path.exists("delete.txt"):
    os.remove("delete.txt")
