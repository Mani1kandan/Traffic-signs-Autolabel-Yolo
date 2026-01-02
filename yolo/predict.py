from ultralytics import YOLO
import cv2

def predict(image_path):
    model = YOLO("runs/traffic_signs/weights/best.pt")

    results = model(image_path, conf=0.4)

    for r in results:
        img = r.plot()
        cv2.imshow("Prediction", img)
        cv2.waitKey(0)

if __name__ == "__main__":
    predict("test.jpg")
