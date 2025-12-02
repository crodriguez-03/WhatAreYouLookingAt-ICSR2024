"""-----------------------------------------------------------------------------------------------------------------------------------
WebcamImage.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import cv2

'''+++++++++++++
Project imports
+++++++++++++'''
from Model.business.Camera import Camera


class WebcamImage(Camera):
    NUM_STABILIZATION_FRAMES = 10
    CAMERA_INDEX = 0

    def __init__(self):
        self.capture = cv2.VideoCapture(self.CAMERA_INDEX)

        # Capture and discard a few frames for stabilization:
        for _ in range(self.NUM_STABILIZATION_FRAMES):
            self.capture.read()

    def getFrame(self):
        ret, frame = self.capture.read()

        if ret:
            return frame
        else:
            raise RuntimeError("Failed to capture frame from camera webcam.")

    def release(self):
        self.capture.release()


if __name__ == "__main__":
    webcam = WebcamImage()
    frame = webcam.getFrame()

    # Display the captured frame
    cv2.imshow("Captured Webcam Image", frame)
    cv2.waitKey(0)  # Wait until a key is pressed
    cv2.destroyAllWindows()

    webcam.release()
