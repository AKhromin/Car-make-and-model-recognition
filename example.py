import cv2
import numpy as np

# Read the image file
img = cv2.imread("car.jpg")

# Convert the image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect edges in the image
edges = cv2.Canny(gray, 50, 150, apertureSize=3)

# Use Hough transform to detect lines in the image
lines = cv2.HoughLines(edges, 1, np.pi / 180, 200)

# Loop through the lines and draw them on the image
for line in lines:
    rho, theta = line[0]
    a = np.cos(theta)
    b = np.sin(theta)
    x0 = a * rho
    y0 = b * rho
    x1 = int(x0 + 1000 * (-b))
    y1 = int(y0 + 1000 * (a))
    x2 = int(x0 - 1000 * (-b))
    y2 = int(y0 - 1000 * (a))
    cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)

# Display the image with the detected lines
cv2.imshow("Image with lines", img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# DIFFERENT VERSION
# import cv2
# import numpy as np
# from keras.models import load_model
#
# # Load the trained CNN model
# model = load_model("car_make_model_cnn.h5")
#
# # Read the image file
# img = cv2.imread("car.jpg")
#
# # Preprocess the image
# img = cv2.resize(img, (224, 224))
# img = img / 255.0
#
# # Use the model to predict the make and model of the car
# predictions = model.predict(img)
#
# # Print the predicted make and model of the car
# print("Predicted make and model:", predictions)