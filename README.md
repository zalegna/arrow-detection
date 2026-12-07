# OpenCV Arrow Detector
As of 12-6-26, the program is only able to detect contours. Further updates will involve determining arrow direction.
Runs on Python 3.9 and OpenCV 5

My first attempt was on hsv_arrow_finder.py, second was AT_arrow_detector.py, and most recent is canny_arrow_detector.
I have found that the canny detector is better for a moving arrow, but adaptive threshold may be more consistent for a stationary one. HSV is super finnicky and annoying to deal with. Most work will be done on the canny detector.
