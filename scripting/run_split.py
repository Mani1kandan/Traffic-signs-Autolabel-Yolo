from dataset.split_dataset import split_dataset

if __name__ == "__main__":
    split_dataset(
        images_dir="data/labeled/images",
        labels_dir="data/labeled/labels",
        output_dir="data/splits",
        train_ratio=0.8
    )
