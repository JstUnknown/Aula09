import cv2
import numpy as np

img=cv2.imread("image.png")
cv2.imshow("vanila",img)
print(img)

greyimg=cv2.cvtColor(img,cv2.COLOR_RGB2GRAY)
cv2.imshow("vanila cinza",greyimg)
print(greyimg)
print("##########################################################################")
#rato=img[120:360,400:500]
text="vanila"
cv2.putText(img,text,(20,220),fontFace=cv2.FONT_HERSHEY_COMPLEX_SMALL,fontScale=0.6,color=(0,0,0))
cv2.imshow("result",img)
print("##########################################################################")
black=np.zeros([6,6])
print(black)
cv2.waitKey(0)