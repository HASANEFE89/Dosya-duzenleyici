import os
import shutil



FOLDER_MAP = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".mp4": "Videos",
}



def organize_files(path):
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)


        if not os.path.isfile(file_path):
            continue


        extension = os.path.splitext(filename)[1].lower()
        folder_name = FOLDER_MAP.get(extension)


        if not folder_name:
            continue


        destination_folder = os.path.join(path, folder_name)
        os.makedirs(destination_folder, exist_ok=True)


        destination_path = os.path.join(destination_folder, filename)



        if os.path.exists(destination_path):
            print(f"Skipping '{filename}': already exists in {folder_name}/")
            continue


        shutil.move(file_path, destination_path)
        print(f"Moved '{filename}' → {folder_name}/")