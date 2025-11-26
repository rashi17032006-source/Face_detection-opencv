import cv2
import cv2.data
path = cv2.data.haarcascades+"haarcascade_frontalface_default.xml"

model=cv2.CascadeClassifier(path)


camera=cv2.VideoCapture(0)

while True:
    status,image = camera.read()

    if not status:
       print("error generated")
       break
    gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

    faces = model.detectMultiScale(gray,scaleFactor=1.1,minNeighbors = 3,minSize=(30,30))
    for oneFace in faces:
        x ,y, h,w=oneFace
        image =cv2.rectangle(image,(x,y),(x+w,y+h),(255,255,255),3)

    cv2.imshow("sir ji",image)
    if cv2.waitKey(1)==ord('q'):
        break


