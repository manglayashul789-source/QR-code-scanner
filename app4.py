import cv2
import winsound

# Open webcam
cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# QR detector
detector = cv2.QRCodeDetector()

while True:
    success, frame = cam.read()
    if not success:
        break

    # Detect and decode QR
    data, bbox, _ = detector.detectAndDecode(frame)
    if data:
        print("QR Code Data:", data)

        # Draw bounding box
        if bbox is not None:
            bbox=bbox.astype(int)
            for i in range(len(bbox)):
                pt1 = tuple(bbox[i][0])
                pt2 = tuple(bbox[(i+1) % len(bbox)][0])
                cv2.line(frame, pt1, pt2, (0,255,0), 2)

        winsound.Beep(1000, 500)
        break
    # Show camera feed
    cv2.imshow("QR Scanner", frame)
    
    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
