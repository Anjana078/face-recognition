import cv2
from cvzone.FaceDetectionModule import FaceDetector


image_to_display = cv2.imread("C:/Users/hp/Desktop/Project/download.jpg")  
if image_to_display is None:
    print("Failed to load the image.")
else:
    print("Image loaded successfully.")


cv2.namedWindow("Image")


cap = cv2.VideoCapture(1)

detector = FaceDetector()
while True:
    success, img = cap.read()
    img, bboxs = detector.findFaces(img)
    cv2.imshow("Video", img)
    
    if bboxs:
        
        cv2.imshow("Image", image_to_display)
    else: 
        cv2.destroyWindow("Image")
    if cv2.waitKey(0) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
