import cv2
import cv2.data
path = cv2.data.haarcascades+"haarcascade_frontalface_default.xml"

model=cv2.CascadeClassifier(path)

image=cv2.imread("./images.jpg")
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

faces = model.detectMultiScale(gray,1.1,3)
for oneFace in faces:
    x ,y, h,w=oneFace
    image =cv2.rectangle(image,(x,y),(x+w,y+h),(255,255,255),3)

cv2.imshow("sir ji",image)
cv2.waitKey(0)

