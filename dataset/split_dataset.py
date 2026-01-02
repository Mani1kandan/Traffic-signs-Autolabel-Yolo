import os
import shutil
from sklearn.model_selection import train_test_split


def split_dataset(
    dataset_dir: str,
    output_dir: str,
    train_ratio: float = 0.8,
    seed: int = 42
):
    train_dir = os.path.join(output_dir, "train")
    test_dir = os.path.join(output_dir, "test")

    os.makedirs(train_dir, exist_ok=True)
    os.makedirs(test_dir, exist_ok=True)

    label_folders = [
        f for f in os.listdir(dataset_dir)
        if os.path.isdir(os.path.join(dataset_dir, f))
    ]

    for label in label_folders:
        label_path = os.path.join(dataset_dir, label)

        images = [
            f for f in os.listdir(label_path)
            if f.lower().endswith((".jpg", ".png"))
        ]

        train_imgs, test_imgs = train_test_split(
            images,
            test_size=1 - train_ratio,
            random_state=seed
        )

        train_label_dir = os.path.join(train_dir, label)
        test_label_dir = os.path.join(test_dir, label)

        os.makedirs(train_label_dir, exist_ok=True)
        os.makedirs(test_label_dir, exist_ok=True)

        for img in train_imgs:
            shutil.copy(
                os.path.join(label_path, img),
                os.path.join(train_label_dir, img)
            )

        for img in test_imgs:
            shutil.copy(
                os.path.join(label_path, img),
                os.path.join(test_label_dir, img)
            )

    print("✅ Dataset split into train and test successfully.")
