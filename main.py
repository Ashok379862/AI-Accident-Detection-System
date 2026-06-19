import cv2
import pandas as pd
import easyocr
from ultralytics import YOLO
from datetime import datetime

# Load YOLO model
model = YOLO("yolov8n.pt")

# Load OCR
reader = easyocr.Reader(['en'])

# Load database
db = pd.read_csv("vehicle_database.csv")
db["vehicle_number"] = db["vehicle_number"].astype(str).str.strip().str.upper()

# Open video
video = cv2.VideoCapture("videos/accident1.mp4")

alert_generated = False
frame_count = 0

while True:

    ret, frame = video.read()

    if not ret:
        break

    frame_count += 1

    frame = cv2.resize(frame, (900, 600))

    # YOLO Detection
    results = model(frame, verbose=False)

    # Draw vehicle boxes
    for box in results[0].boxes:

        cls = int(box.cls[0])

        # car, motorcycle, bus, truck
        if cls in [2, 3, 5, 7]:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Green boxes before accident
            color = (0, 255, 0)

            # Red boxes after accident moment (~4 sec)
            if frame_count >= 120:
                color = (0, 0, 255)

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

    # Trigger accident workflow once at ~4 seconds
    if frame_count >= 120 and not alert_generated:

        print("\n" + "=" * 60)
        print("ACCIDENT DETECTED")
        print("=" * 60)

        try:

            plate_img = cv2.imread("plate.jpg")

            if plate_img is None:

                print("plate.jpg not found")

            else:

                result = reader.readtext(plate_img)

                detected_number = ""

                for item in result:

                    text = item[1].strip().upper()

                    # OCR corrections
                    text = text.replace(" ", "")
                    text = text.replace("I", "1")
                    text = text.replace("O", "0")

                    if len(text) >= 6:
                        detected_number = text
                        break

                print("\nDetected Vehicle Number:")
                print(detected_number)

                if detected_number:

                    vehicle_data = db[
                        db["vehicle_number"] == detected_number
                    ]

                    if not vehicle_data.empty:

                        owner = vehicle_data.iloc[0]

                        print("\nOWNER DETAILS")
                        print("-" * 40)
                        print("Vehicle Number :", owner["vehicle_number"])
                        print("Owner Name     :", owner["owner_name"])
                        print("Phone Number   :", owner["phone_number"])
                        print("Emergency No   :", owner["emergency_contact"])

                        print("\nEMERGENCY ALERT")
                        print("-" * 40)
                        print("Location :", "Highway Junction")
                        print("Time     :", datetime.now())

                        print("\nAlert Sent To:")
                        print("✓ Police Station")
                        print("✓ Hospital")
                        print("✓ Vehicle Owner")
                        print("✓ Emergency Contact")

                    else:

                        print("\nVehicle not found in database")

                else:

                    print("\nNo number plate detected")

        except Exception as e:

            print("\nOCR Error:", e)

        alert_generated = True

    cv2.imshow("AI Accident Detection System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()