import cv2
import numpy as np


cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture frame.")
        break

    
    height, width = frame.shape[:2]

    # 1️⃣ Grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_display = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # 2️⃣ Crop (safe bounds)
    cropped = frame[100:min(300, height), 100:min(300, width)]
    cropped_display = cv2.resize(cropped, (width, height))

    # 3️⃣ Rotate
    center = (width // 2, height // 2)
    rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
    rotated = cv2.warpAffine(frame, rotation_matrix, (width, height))

    # 4️⃣ Brightness increase
    bright = cv2.add(frame, (50, 50, 50, 0))

   
    top_row = np.hstack((frame, gray_display))
    bottom_row = np.hstack((cropped_display, rotated))
    display = np.vstack((top_row, bottom_row))

   
    cv2.imshow("Real-Time Manipulation (Press Q to Exit)", display)

   
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()

