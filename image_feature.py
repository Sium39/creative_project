import cv2
import cv2


image = cv2.imread('/home/sium/Desktop/creative_project/image.png')
cv2.imshow('Robot Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Use Canny edge detection
edges = cv2.Canny(gray, 50, 150)

# Display edges
cv2.imshow('Edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()