import cv2
#opening the image
image = cv2.imread("./images.jpg")
print(image)
print(image.ndim)
print(image.shape)
#applying the filters
gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
blue_image=cv2.cvtColor(image,cv2.COLOR_BGR2RGBA)
#showing image
cv2.imshow("cutie sir",blue_image)
cv2.waitKey(0)
cv2.imshow("favorite",gray_image)
cv2.imshow("cutie sir jii",image)
cv2.waitKey(0)
#creating it as video 
while True:
    cv2.imshow("video",blue_image)
    cv2.waitKey(3600)
    cv2.imshow("video",gray_image)
    cv2.waitKey(3600)
    cv2.imshow("video",image)
    cv2.waitKey(3600)
#creating a box 
reactangle_image=cv2.rectangle(image,(100,120),(200,220),(255,255,255),3)
cv2.imshow("image",image)
cv2.waitKey(0)


    


