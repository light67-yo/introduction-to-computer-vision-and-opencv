import cv2

# load the image

image = cv2.imread('example.jpg')

# convert the image to grayscale

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#Resize the grayscale image to 224x224

resized_image = cv2.resize(gray_image, (224, 224))

# Display the resized grayscale image in a singe window

cv2.imshow('Processed Image', resized_image)

# wait for a key  press

key = cv2.waitKey(0) # wait indefinitely for a key press

# check if the "S" key was pressed (ASCII for 's' is pressed)

if key == ord('s'):
    
    # Save the processed image when "s" is pressed
    cv2.imwrite('grayscale_resized_image.jpg', resized_image)
    
    print("Image saved as grayscale_resized_imagee.jpg")
    
else:
    
    print("Image not saved")
    
    # Close the window
    
cv2.destroyAllWindows()

# print processed image properties

print(f"processed Image Diensions: {resized_image.shape}")