import os
import shutil

SOURCE_FOLDER = "mixed_files"  # Change this to your folder path

CATEGORIES = {
    "images":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "documents": [".pdf", ".txt", ".docx", ".doc"],
    "csv":       [".csv"],
    "audio":     [".mp3", ".wav", ".aac", ".flac"],
    "video":     [".mp4", ".avi", ".mov", ".mkv"],
}

def get_category(extension):
    for folder, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return folder
    return "others"

def organize(source_folder):
    for file in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file)
        if not os.path.isfile(file_path):
            continue
        _, extension = os.path.splitext(file)
        category = get_category(extension)
        destination_folder = os.path.join(source_folder, category)
        os.makedirs(destination_folder, exist_ok=True)
        shutil.move(file_path, os.path.join(destination_folder, file))
        print(f"{file} → {category}")

organize(SOURCE_FOLDER)