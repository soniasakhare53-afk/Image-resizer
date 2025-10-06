import cv2

image = cv2.imread("camera.jpeg.jpg", cv2.IMREAD_UNCHANGED)
#cv2.imshow("title" , image)

# percentage by which the image is resized
scale_percent = 30

# calculate the 500 percent of original dimensions
new_width = int(image.shape[1] * scale_percent/100)
new_height = int(image.shape[0] * scale_percent/100)

# dsize
dsize = (new_width, new_height) # made a tuple

# resize image
output = cv2.resize(image, dsize)  # object with a tuple

print("Original size:", image.shape)
print("Resized size:", output.shape)

cv2.imwrite('resized_image.jpg', output)
cv2.waitKey(0)