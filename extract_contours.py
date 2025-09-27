import cv2

# Load the saved edges image (grayscale)
edges = cv2.imread('edges_output.jpg', cv2.IMREAD_GRAYSCALE)

# Find contours
contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

print(f"Number of contours found: {len(contours)}")

# Optional: Draw contours on a blank image for visualization
contour_image = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
cv2.drawContours(contour_image, contours, -1, (0,255,0), 2)

# Save the contour visualization image
cv2.imwrite('contours_output.jpg', contour_image)

print("Contours image saved as contours_output.jpg")
