import os
import time
import requests
from PIL import Image
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

# ===========================
# CONFIGURATION
# ===========================

DATASET_PATH = "test"          # <-- Change
URL_FILES_PATH ="yoga_dataset_links"         # <-- Change

TARGET_IMAGES = 150

MAX_THREADS = 16

MIN_WIDTH = 200
MIN_HEIGHT = 200

TIMEOUT = 15

# ===========================


def count_images(folder):

    exts = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

    return len([
        f for f in os.listdir(folder)
        if f.lower().endswith(exts)
    ])


def get_next_number(folder):

    nums = []

    for f in os.listdir(folder):

        name = os.path.splitext(f)[0]

        if name.isdigit():
            nums.append(int(name))

    if len(nums) == 0:
        return 1

    return max(nums) + 1


def download_image(url, save_path):

    try:

        r = requests.get(
            url,
            timeout=TIMEOUT,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        if r.status_code != 200:
            return False

        image = Image.open(BytesIO(r.content)).convert("RGB")

        if image.width < MIN_WIDTH or image.height < MIN_HEIGHT:
            return False

        image.save(save_path, quality=95)

        return True

    except:
        return False


# ======================================

txt_files = sorted([
    f for f in os.listdir(URL_FILES_PATH)
    if f.endswith(".txt")
])

print(f"\nFound {len(txt_files)} pose files.\n")

for txt in txt_files:

    pose_name = os.path.splitext(txt)[0]

    dataset_folder = os.path.join(DATASET_PATH, pose_name)

    if not os.path.exists(dataset_folder):

        print(f"Folder not found: {pose_name}")

        continue

    current = count_images(dataset_folder)

    if current >= TARGET_IMAGES:

        print(f"{pose_name} : {current} images (Skipped)")

        continue

    need = TARGET_IMAGES - current

    next_num = get_next_number(dataset_folder)

    print("\n----------------------------------")
    print(f"Pose : {pose_name}")
    print(f"Current : {current}")
    print(f"Need : {need}")

    txt_path = os.path.join(URL_FILES_PATH, txt)

    urls = []

    with open(txt_path, "r", encoding="utf-8", errors="ignore") as f:

        for line in f:

            parts = line.strip().split()

            if len(parts) < 2:
                continue

            urls.append(parts[-1])

    downloaded = 0

    futures = []

    with ThreadPoolExecutor(MAX_THREADS) as executor:

        for url in urls:

            if downloaded + current >= TARGET_IMAGES:
                break

            save_path = os.path.join(
                dataset_folder,
                f"{next_num}.jpg"
            )

            futures.append(
                executor.submit(
                    download_image,
                    url,
                    save_path
                )
            )

            next_num += 1

        for future in tqdm(as_completed(futures), total=len(futures)):

            if future.result():
                downloaded += 1

            if downloaded + current >= TARGET_IMAGES:
                break

    print(f"Downloaded : {downloaded}")

print("\nDataset Download Complete.")