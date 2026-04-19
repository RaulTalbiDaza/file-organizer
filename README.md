# File Organizer

Python script that automatically sorts all files from a messy folder
into categorized subfolders based on file type.

## How to use
1. Clone the repository
```bash
git clone https://github.com/RaulTalbiDaza/file-organizer.git
```
2. Open `main.py` and set your folder path:
```python
SOURCE_FOLDER = "your_folder_path_here"
```
3. Run:
```bash
python main.py
```

## Categories
| Folder    | Extensions                       |
|-----------|----------------------------------|
| images    | .jpg .jpeg .png .gif .bmp .webp  |
| documents | .pdf .txt .docx .doc             |
| csv       | .csv                             |
| audio     | .mp3 .wav .aac .flac             |
| video     | .mp4 .avi .mov .mkv              |
| others    | anything else                    |

## Features
- Subfolders inside the source folder are ignored
- Unknown file types go to `others`
- Case-insensitive (.JPG and .jpg both work)

## Technologies
- Python 3
