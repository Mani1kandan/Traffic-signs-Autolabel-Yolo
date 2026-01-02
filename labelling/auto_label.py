import os
from autodistill_grounded_sam_2 import GroundedSAM2
from autodistill.detection import CaptionOntology


def auto_label_dataset(
    raw_images_dir: str,
    labeled_output_dir: str,
    box_threshold: float = 0.25
):
    """
    Auto-label class-wise image folders using Grounded SAM2.
    """

    class_folders = [
        d for d in os.listdir(raw_images_dir)
        if os.path.isdir(os.path.join(raw_images_dir, d))
    ]

    for class_name in class_folders:
        print(f"🔖 Auto-labeling class: {class_name}")

        image_dir = os.path.join(raw_images_dir, class_name)

        base_model = GroundedSAM2(
            ontology=CaptionOntology(
                {
                    "TrafficSigns":"Traffic signs"
                }
            ),
            model="Grounding DINO",
            grounding_dino_box_threshold=box_threshold
        )

        base_model.label(
            image_dir,
            output_dir=labeled_output_dir,
            extension="jpg"
        )

    print("✅ Auto-labeling completed for all classes.")
