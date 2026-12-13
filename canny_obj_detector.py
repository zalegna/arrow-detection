import cv2, numpy as np, time

print(cv2.__version__)

# cap = cv2.VideoCapture(0)

# if not cap.isOpened():
#     print("no camera :(")
#     exit()

#Camera dimensions
HEIGHT=640
WIDTH=480  
center = (320, 240)

minArea = 1000

def process_frame(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    #This is a sharpening kernal for a convolution
    kernel = np.array([[0, -1, 0],
                        [-1, 5, -1],
                        [0, -1, 0]])
    sharpened = cv2.filter2D(blurred, -1, kernel)
    cleaned = cv2.medianBlur(sharpened, 9)
    return cleaned

def getArrowContour(frame):
    binary_map = cv2.Canny(frame, 70, 150)
    # binary_map = cv2.adaptiveThreshold(frame, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 9, 4)

    #Define a kernel
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    #Apply morphological closing to seal small gaps
    closed = cv2.morphologyEx(binary_map, cv2.MORPH_CLOSE, kernel)

    # cv2.imshow('blurred', blurred)
    cv2.imshow('binary map', closed)

    #Find contours!
    contours, _=cv2.findContours(binary_map.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if (len(contours)>0):
        maxContour=contours[0]
        for contour in contours:
            if (cv2.contourArea(contour)>cv2.contourArea(maxContour)):
                maxContour=contour
        
        if cv2.contourArea(maxContour)>minArea:
            perimeter = cv2.arcLength(maxContour, True)
            # Approximate the contour to a closed polygon
            approx = cv2.approxPolyDP(maxContour, 0.02 * perimeter, True)
            moments = cv2.moments(approx)
            if moments["m00"]>0:
                cX = int(moments["m10"] / moments["m00"])
                cY = int(moments["m01"] / moments["m00"])

            return maxContour, approx, (cX, cY)
    return None, None, None

def drawArrow(contour, frame, color = (0, 0, 255)):
    contour = np.array(contour)
    points = contour.squeeze().tolist()
    
    for i in range (len(points)):
        points[i]=tuple(points[i])

    cv2.line(frame, points[0], points[-1], color, 5)
    for i in range (len(points) - 1):
        cv2.line(frame, points[i], points[i+1], color, 5)

def displayText(text, frame):
    coordinates = (200, 250)  
    font = cv2.FONT_HERSHEY_SIMPLEX 
    font_scale = 1 
    color = (0, 0, 0)  
    thickness = 2  
    cv2.putText(
        frame, text, coordinates, font, font_scale, color, thickness, cv2.LINE_AA)

# last_contour = [[], (0, 0)]

# while True:
#     ret, frame = cap.read()
    
#     if not ret:
#         print("no frame")
#         break

#     newFrame = process_frame(frame)
#     arrow_contour, simple_arrow_contour, arrow_center = getArrowContour(newFrame)

#     if (arrow_contour is not None):
#         drawArrow(arrow_contour)
#         cv2.circle(frame, arrow_center, 3, (0, 0, 255), 5)
#         last_contour = [arrow_contour, arrow_center]
#     else:
#         if len(last_contour[0])>0:
#             drawArrow(last_contour[0], (255, 0, 0))
#             cv2.circle(frame, last_contour[1], 3, (0, 0, 255), 5)
       
#     cv2.imshow('Computer Camera', frame)
#     # Press 'q' to exit the loop
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# # Release resources
# cap.release()
# cv2.destroyAllWindows()
