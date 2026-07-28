# 📁 Advanced File Extension Checker

def check_extension(filename):
    if "." in filename:
        return filename.split(".")[-1]
    else:
        return None

def get_file_type(ext):
    types = {
        "py": "Python file",
        "txt": "Text file",
        "jpg": "JPEG Image",
        "png": "PNG Image",
        "pdf": "PDF Document",
        "docx": "Word Document",
        "xlsx": "Excel File",
        "json": "JSON Data",
        "html": "HTML Webpage",
        "mp3": "Audio File",
        "mp4": "Video File",
        "zip": "Compressed Folder",
    }
    return types.get(ext, "Unknown file type")

print("=" * 45)
print("📁 FILE EXTENSION CHECKER")
print("=" * 45)

while True:
    filename = input("\n📂 Enter filename (or 'exit' to quit): ")
    
    if filename.lower() == "exit":
        print("\n👋 Goodbye!")
        break
    
    ext = check_extension(filename)
    
    if ext:
        print(f"✅ Extension: .{ext}")
        print(f"📌 Type: {get_file_type(ext)}")
    else:
        print("❌ No extension found!")
    
    print("-" * 45)
