import os
import shutil
from pathlib import Path

sort_folder = input("Please enter the adress of the folder containing the files you would like to sort: ").strip().strip('"')
if not Path(sort_folder).is_dir():
    print("That folder doesn't exist")
    raise SystemExit
#"/home/doggo/Documents/Python/Automation/OS/Sort"


for file in os.listdir(sort_folder):
    if Path(sort_folder, file).is_file() == True:
        file_name, extension = os.path.splitext(file)
        extension = extension[1:].lower()

        if Path(sort_folder, extension).is_dir():
            source = Path(sort_folder, file)
            destination = Path(sort_folder, extension, file) 
            if destination.exists():
                print(f"Skipped {file}: already exists in {extension}")
                continue
            shutil.move(source, destination) 
            print(f"{file} moved to folder: {extension}")  
        elif extension == "":
            Path(sort_folder, "no-ext").mkdir(exist_ok=True)
            source = Path(sort_folder, file)
            destination = Path(sort_folder, "no-ext", file)
            if destination.exists():
                print(f"Skipped {file}: already exists in no-ext")
                continue
            shutil.move(source, destination)    
        
        else:
            Path(sort_folder, extension).mkdir(exist_ok=True)
            source = Path(sort_folder, file)
            destination = Path(sort_folder, extension, file) 
            if destination.exists():
                print(f"Skipped {file}: already exists in {extension}")
                continue   
            shutil.move(source, destination) 
            print(f"folder: {extension} created, file: {file} moved to folder: {extension}")        

    else:
        continue

input("Done. Press Enter to exit.")