import os
from organizer import organize_files



folder_path = input("Enter the folder path to organize: ").strip()



if not os.path.exists(folder_path):
    print("Error: The path does not exist.")
    
else:
    print("Organizing files...")
    organize_files(folder_path)
    print("Done!")