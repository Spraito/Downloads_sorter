import os, shutil

path = r"C:\Users\enric\Downloads\\"
files = os.listdir(path)
folder_names = {"System": [".exe",".msi",".bat", ".cmd", ".ps1",".dll",".sys",".iso"], 
                "Documents": [".pdf", ".txt", ".md", ".rtf", ".log",".docx", ".doc", ".odt",".xlsx", ".xls", ".csv",".pptx", ".ppt",".epub"] , 
                "Images":[".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".ico", ".heic", ".psd",] , 
                "Videos": [ ".mp4", ".mkv", ".mov", ".avi", ".webm", ".wmv", ".srt"] , 
                "Audio": [".mp3", ".wav", ".flac", ".m4a", ".aac", ".ogg"] , 
                "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".tgz",]
              }

for name in folder_names:
  if not os.path.exists(path +name):
    os.makedirs(path+name)

for file in files:
  source = os.path.join(path, file)
  for folder_name, types in folder_names.items():
    if os.path.splitext(file)[1].lower() in types:
      destination = os.path.join(path, folder_name, file)
      if not os.path.exists(destination):
        shutil.move(source, destination)
      else:
        print(f"Skipped (already exists) {file}")
      break