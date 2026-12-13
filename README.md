# OpenCV Arrow Detector
As of 12-6-26, the program is only able to detect contours. Further updates will involve determining arrow direction.
Runs on Python 3.9 and OpenCV 5

My first attempt was on hsv_arrow_finder.py, second was AT_arrow_detector.py, and most recent is canny_obj_detector.
I have found that the canny detector is overall more consistent and doesn't drop the contour as much. HSV is super finnicky and annoying to deal with. Most work will be done on the canny detector.

I use an SVD to find the center line of the arrow. As of now, the vector it provides me with does not accurately represent the direction. 

This is what it looks like:
![image showing what the arrow detection looks like](image.png)