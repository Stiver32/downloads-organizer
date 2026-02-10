# Watches Downloads folder and moves files into subfolders based on extension (e.g., .jpg to /Images, .exe to /Installers)

from pathlib import Path 
import shutil
import os


# Set the path to your Downloads folder'
# Create a dictionary mapping file extensions to folder names (e.g., {'.jpg': 'Images', '.exe': 'Installers'})
# Continuously monitor the Downloads folder for new files
# When a new file is detected, check its extension and move it to the corresponding folder based on the dictionary
# If the folder does not exist, create it before moving the file


# Define file type categories 
FILE_CATEGORIES = {
    "Images" : ['.jpg, .jpeg, .png, .gif, .bmp, .tiff'],
    "Documents" : ['.pdf, .docx, .txt, .xlsx, .pptx'],
    "Videos" : ['.mp4, .avi, .mkv, .mov, .flv'],
    "Audio" : ['.mp3, .wav, .aac, .flac, .ogg'],
    "Archives" : ['.zip, .rar, .7z, .tar, .gz'],
    "Installers" : ['.exe, .msi, .dmg, .pkg, .deb'],
    "Programming" : ['.py, .js, .html, .css, .java, .cpp, .c, .rb, .php'],
    "Code" : ['.py, .js, .html, .css, .java, .cpp, .c, .rb, .php']
}

# Category for any unrecognized file types 
DEFAULT_CATEGORY = "Other"


# Find path to current user Downloads folder
downloads_path = Path.home() / "Downloads"

# Check each file in Downloads. Move to appropriate folder based on extension. If no match, move to "Other"

def organize_downloads():
    #iterate over all items in downloads folder
    for item in downloads_path.iterdir():
        # Get file extension
        file_extension = item.suffix.lower()
        
        # Match file extension to category
        file_category = DEFAULT_CATEGORY  # Default category if no match found
        
        for category, extensions in FILE_CATEGORIES.items():
            if file_extension in extensions:
                file_category = category 
                break
        
        # If category folder doesn't exist, create it
        target_folder = downloads_path / file_category
        target_folder.mkdir(exist_ok=True)
        
        # Create path to move file to
        target_path = target_folder / item.name
        
        # Move file to target folder
        if not target_path.exists():  # Avoid overwriting existing files
            shutil.move(str(item), str(target_path)) # shutil str(item) = current location, str(target_path) = new location
            print(f"Moved {item.name} to {file_category} /")
        else:
            print(f"File {item.name} already exists in {file_category} /. Skipping move.")
        
if __name__ == "__main__":
    organize_downloads()
        
        