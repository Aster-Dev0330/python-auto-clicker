import pyautogui
import cv2



full_path = 'targetimage.png'

template = cv2.imread(full_path)

print(template)

# print(template)

# image_location = pyautogui.locateOnScreen(full_path, confidence=0.5)

# print(image_location)