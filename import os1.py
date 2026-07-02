import os

dataset_path = "test"  # Change this

image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp')

total_images = 0

print(f"{'Folder':<30}{'Images':>10}")
print("-" * 40)

for folder in sorted(os.listdir(dataset_path)):
    folder_path = os.path.join(dataset_path, folder)

    if os.path.isdir(folder_path):
        image_count = sum(
            1 for file in os.listdir(folder_path)
            if file.lower().endswith(image_extensions)
        )

        total_images += image_count
        print(f"{folder:<30}{image_count:>10}")

print("-" * 40)
print(f"{'TOTAL':<30}{total_images:>10}")

import os

dataset_path = r"YOUR_DATASET_FOLDER_PATH"

print(f"{'Folder':<30}{'Size (MB)':>15}")
print("-" * 45)

total_size = 0

for folder in sorted(os.listdir(dataset_path)):
    folder_path = os.path.join(dataset_path, folder)

    if os.path.isdir(folder_path):
        folder_size = 0

        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                folder_size += os.path.getsize(file_path)

        total_size += folder_size
        print(f"{folder:<30}{folder_size / (1024*1024):>15.2f}")

print("-" * 45)
print(f"{'TOTAL':<30}{total_size / (1024*1024):>15.2f} MB")