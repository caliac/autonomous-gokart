#open popup that has several images of the same frame: raw, contours, vertical line drawn, etc

import cv2
import numpy as np

def vision_debug(frame): #this outputs 3 images: raw_img, filtered_img, and lined_img
    ################ 1. raw frame ############################################################
    raw_img = frame

    ########### 2. masked, blurred, threshed ########################################################

    #turn it to gray, blur, etc
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    #sets boundaries of the color blue to use in masking
    lower_blue = np.array([80,60,40])
    upper_blue = np.array([130,255,255])

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    mblur = cv2.medianBlur(mask, 5)
    gblur = cv2.GaussianBlur(mblur, (5,5), 0)
    _, thresh = cv2.threshold(gblur, 0, 255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)

    filtered_img = thresh

    ##################### 3. the above but with vertical line drawn ###################################

    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        largest = max(contours, key=cv2.contourArea) #finds largest object based on contour area

        cv2.drawContours(thresh, [largest], -1, (0, 255, 0), 3)

        M = cv2.moments(largest)
        cx = int(M["m10"] / M["m00"]) #cx = coordinate x

        height, _, _ = thresh.shape

        startpt = (cx, height)
        endpt = (cx, 0)
        line_color = (0, 255, 0)
        line_thickness = 5
        
        cv2.line(thresh, startpt, endpt, line_color, line_thickness)

        lined_img = thresh

    else:
        print("No line detected.") 


#################### display imgs #########################################################





    