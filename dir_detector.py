import cv2, math, numpy as np
from canny_obj_detector import process_frame, getArrowContour, drawArrow

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("no camera :(")
    exit()

def get_dir_vector(contour):
    reshaped = contour.reshape(-1, 2).astype(np.float64)

    #Find the centroid and center
    mean = np.mean(reshaped, axis=0)
    centered = reshaped - mean

    #Do an SVD
    _, _, Vt = np.linalg.svd(centered, full_matrices=False)
    direction_vector = Vt[0]

    return direction_vector

def draw_vector(vector, center):
    arrow_len = 50
    startPoint = center
    endPoint = (int(center[0] + vector[0] * arrow_len), int(center[1] + vector[1] * arrow_len))
    cv2.arrowedLine(
    frame, startPoint, endPoint, color=(0, 255, 0), thickness=3, tipLength=0.2
)

last_contour = [[], (0, 0)]

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("no frame")
        break

    #Process the frame using functions defined in canny_obj_detector
    newFrame = process_frame(frame) # type: ignore
    #Get the arrow's contour
    arrow_contour, simple_arrow_contour, arrow_center = getArrowContour(newFrame) # type: ignore

    #Drawn the arrow's contour and update the last seen contour
    if (arrow_contour is not None):
        drawArrow(arrow_contour, frame) # type: ignore
        last_contour = [arrow_contour, arrow_center]
        direction_vector = get_dir_vector(arrow_contour)
        print(direction_vector)
        draw_vector(direction_vector, arrow_center)
    else:
        if len(last_contour[0])>0:
            drawArrow(last_contour[0], frame, (255, 0, 0)) # type: ignore
            cv2.circle(frame, last_contour[1], 3, (0, 0, 255), 5)

       
    cv2.imshow('Computer Camera', frame)
    # Press 'q' to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break