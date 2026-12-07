import cv2

# Cascade load karo
face_cascade = cv2.CascadeClassifier("haarcascade_eye (1).xml")

# Image read karo
img = cv2.imread("img")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect faces
faces = face_cascade.detectMultiScale(gray, 1.3, 5)

# Rectangle draw karo
for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)

# Output show karo
cv2.imshow("Face Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()



