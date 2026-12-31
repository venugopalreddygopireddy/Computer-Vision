import cv2

img = cv2.imread("input.jpg")
if img is None:
    raise SystemExit("Image not found")

# (15, 15) is the kernel size (odd numbers); bigger means more blur
blur = cv2.GaussianBlur(img, (15, 15), 0)

cv2.imshow("Original", img)
cv2.imshow("Gaussian Blur", blur)
cv2.imwrite("blur.jpg", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()