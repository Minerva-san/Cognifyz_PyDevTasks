import os
import shutil

folder_path = "TestFolder"
os.makedirs(folder_path + "/Images", exist_ok=True)
os.makedirs(folder_path + "/PDFs", exist_ok=True)
os.makedirs(folder_path + "/TextFiles", exist_ok=True)

files = os.listdir(folder_path)

for file in files:
    source = os.path.join(folder_path, file)
    if os.path.isdir(source):
        continue
    if file.endswith(".jpg") or file.endswith(".png") or file.endswith(".jpeg"):
        destination = os.path.join(folder_path, "Images", file)
    elif file.endswith(".pdf"):
        destination = os.path.join(folder_path, "PDFs", file)
    elif file.endswith(".txt"):
        destination = os.path.join(folder_path, "TextFiles", file)
    else:
        continue
    shutil.move(source, destination)

print("Files organized successfully.")