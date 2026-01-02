from labelling.auto_label import auto_label_dataset

if __name__ == "__main__":
    RAW_IMAGES_DIR = "data/raw/images"
    LABELED_OUTPUT_DIR = "data/labeled"

    auto_label_dataset(
        raw_images_dir=RAW_IMAGES_DIR,
        labeled_output_dir=LABELED_OUTPUT_DIR
    )
