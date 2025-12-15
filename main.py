import cv2
from detector.yolo_detector import YoloPersonDetector

def run_camera():
    detector = YoloPersonDetector(conf=0.5)

    cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

    if not cap.isOpened():
        print("[ERROR] Camera not accessible. Enable camera permissions in:")
        print("System Settings → Privacy & Security → Camera → Python / Terminal")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Can't read frame from camera.")
            break

        people = detector.detect(frame)

        # Отрисовка детекций
        for (x1, y1, x2, y2, conf) in people:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"person {conf:.2f}", (x1, y1 - 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        cv2.putText(
            frame,
            f"People: {len(people)}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.imshow("Mac Camera People Detector", frame)

        # 'q' — выход
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_camera()
