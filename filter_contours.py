import cv2
import json
# Load the contours image and edges
edges = cv2.imread('edges_output.jpg', cv2.IMREAD_GRAYSCALE)
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

filtered_contours = []

for cnt in contours:
    area = cv2.contourArea(cnt)
    if area > 500:  # Threshold area to filter small contours
        filtered_contours.append(cnt)

print(f"Filtered contours count: {len(filtered_contours)}")

# Draw filtered contours
image_with_filtered = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
cv2.drawContours(image_with_filtered, filtered_contours, -1, (0, 0, 255), 2)
cv2.imwrite('filtered_contours.jpg', image_with_filtered)
print("Filtered contours saved as filtered_contours.jpg")

contour_data = [cnt.squeeze().tolist() for cnt in filtered_contours]

with open('contours.json', 'w') as f:
    json.dump(contour_data, f)

print("Contour coordinates saved as contours.json")

