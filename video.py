import cv2
camera = cv2.VideoCapture(0)
#print( camera.read()) #status ,
#s,image = camera.read() #status , 
#print(s,image)

while True:
    s,image = camera.read() #status , 

    #print( camera.read()) #status , 

    gimage= cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    bimage= cv2.cvtColor(image,cv2.COLOR_BGR2RGBA)


    cv2.imshow("video",gimage)
    cv2.waitKey(400)
    cv2.imshow("video",bimage)
    cv2.waitKey(401)
    cv2.imshow("video",image)
    cv2.waitKey(401)
    