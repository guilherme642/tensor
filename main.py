from mss import mss
import numpy
import sys

numpy.set_printoptions(threshold=sys.maxsize)
import pyautogui as pg
import cv2


def main():
    with mss() as sct:
        # Use the 1st monitor
        monitor = sct.monitors[1]

        # Capture a bbox using percent values
        left = (
            monitor["left"] + monitor["width"] * 50 // 100
        ) - 96  # 50% from the left
        top = (monitor["top"] + monitor["height"] * 50 // 100) - 54  # 50% from the top
        right = left + 192  # 400px width
        lower = top + 108  # 400px height
        bbox = (left, top, right, lower)

        while True:
            # Get raw pixels from screen and save to numpy array
            img = numpy.array(sct.grab(bbox))
            img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

            mask1 = cv2.inRange(img, (0, 114, 145), (2, 161, 186))
            mask2 = cv2.inRange(img, (176, 63, 52), (180, 114, 118))
            mask_combined = mask1 + mask2

            pixel_map = numpy.where(mask_combined == 255)

            if pixel_map[0].size > 0:
                x_pos = pixel_map[1][0] + left
                y_pos = pixel_map[0][0] + top
                print(x_pos, y_pos)
                pg.moveTo(x_pos, y_pos, duration=1)


if __name__ == "__main__":
    main()
