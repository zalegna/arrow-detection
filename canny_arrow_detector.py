import cv2
import numpy as np

# 0 is usually the built-in webcam, try 1 or 2 for external USB cameras
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("no camera :(")
    exit()

#Camera dimensions
HEIGHT=640
WIDTH=480  
center = (320, 240)

minArea = 1000

def getArrowContour(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    canny_map = cv2.Canny(blurred, 70, 150)

    # cv2.imshow('blurred', blurred)
    cv2.imshow('canny map', canny_map)

    contours, _=cv2.findContours(canny_map.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if (len(contours)>0):
        maxContour=[contours[0]]
        for contour in contours:
            if (cv2.contourArea(contour)>cv2.contourArea(maxContour[0])):
                maxContour[0]=contour
        if cv2.contourArea(maxContour[0])>minArea:
            return [cv2.contourArea(maxContour[0]), maxContour[0]]
    return [None, None]

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("no frame")
        break

    contour_size, arrow_contour=getArrowContour(frame)
    if (arrow_contour is not None):
        cv2.drawContours(frame, arrow_contour, -1, (0, 255, 0), 3)
        # cv2.circle(frame, arrow_contour[0][0], 2, (0, 255, 255), thickness=-1)

    else:
        text = "No contours detected"

        coordinates = (200, 250)  
        font = cv2.FONT_HERSHEY_SIMPLEX 
        font_scale = 1 
        color = (0, 0, 0)  
        thickness = 2  
        cv2.putText(
            frame, text, coordinates, font, font_scale, color, thickness, cv2.LINE_AA)
    cv2.imshow('Computer Camera', frame)
    # Press 'q' to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
