import cv2

# Load the robot image
image = cv2.imread('/home/sium/Desktop/creative_project/image.png')

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Perform Canny edge detection
edges = cv2.Canny(gray, 50, 150)

# Save the edges image to disk
cv2.imwrite('edges_output.jpg', edges)

print("Edges image saved as edges_output.jpg")
