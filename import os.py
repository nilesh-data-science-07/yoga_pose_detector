import os

dataset_path = "test"

image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp')

for folder in os.listdir(dataset_path):
    folder_path = os.path.join(dataset_path, folder)

    if os.path.isdir(folder_path):
        count = 0

        for root, dirs, files in os.walk(folder_path):
            count += sum(
                1 for file in files
                if file.lower().endswith(image_extensions)
            )

        print(f"{folder}: {count}")