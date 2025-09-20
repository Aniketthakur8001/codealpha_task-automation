import os 
import shutil

def move_jpg_files():
    # Current user ka home path (universal, har system pe chalega)
    home_dir = os.path.expanduser("~")

    # Source: Downloads folder
    source_folder = os.path.join(home_dir, "Downloads")

    # Destination: Desktop/JPG_Files folder
    destination_folder = os.path.join(home_dir, "Desktop", "JPG_Files")

    # Agar destination folder exist nahi karta to create kar do
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder, exist_ok=True)
        print(f"📂 Created destination folder: {destination_folder}")

    moved_files = 0  # counter for moved files

    # Loop through all files in source folder
    for filename in os.listdir(source_folder):
        # Check if file is image
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            source_path = os.path.join(source_folder, filename)
            dest_path = os.path.join(destination_folder, filename)

            # Move file
            shutil.move(source_path, dest_path)
            moved_files += 1
            print(f"✅ Moved: {filename}")

    if moved_files == 0:
        print("⚠️ No image files (.jpg/.jpeg/.png) found in Downloads.")
    else:
        print(f"\n🎉 Successfully moved {moved_files} image file(s) to '{destination_folder}'")


# -------- Main Program --------
if __name__ == "__main__":
    print("🚀 Starting image file transfer automation...\n")
    move_jpg_files()
    print("\n✅ Task Completed!")
