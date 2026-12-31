import cv2

img = cv2.imread("input.jpg")
if img is None:
    raise SystemExit("Image not found")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)   # reduces noise
edges = cv2.Canny(blur, 50, 150)           # lower and upper thresholds

cv2.imshow("Original", img)
cv2.imshow("Canny Edges", edges)
cv2.imwrite("edges.jpg", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()