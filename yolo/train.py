from ultralytics import YOLO

def train():
    model = YOLO("yolov8n.pt") 

    model.train(
        data="dataset.yaml",
        epochs=50,
        imgsz=640,
        batch=16,
        device="cpu",   
        project="runs",
        name="traffic_signs"
    )

if __name__ == "__main__":
    train()
