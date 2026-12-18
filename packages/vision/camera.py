"""Camera capture and frame acquisition."""

import cv2
import time


def list_available_cameras(max_index: int = 4) -> list[int]:
    """Probe camera indices from 0 through max_index and print those available."""
    if max_index < 0:
        raise ValueError("max_index must be non-negative")

    available_indices = []
    for index in range(max_index + 1):
        capture = cv2.VideoCapture(index, cv2.CAP_DSHOW)
        try:
            if capture.isOpened():
                available_indices.append(index)
        finally:
            capture.release()

    print(f"Available camera indices (0-{max_index}): {available_indices}")
    return available_indices


class Camera:
    """Manages webcam initialization and frame acquisition."""

    def __init__(self, camera_index: int = 1, width: int = 640, height: int = 480, fps: int = 30,):
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self.fps = fps
        self.capture = None

    def start(self) -> None:
        """Initialize and configure the webcam."""

        self.capture = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)

        if not self.capture.isOpened():
            self.capture.release()
            self.capture = None
            raise RuntimeError("Unable to access camera.")

        self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        self.capture.set(cv2.CAP_PROP_FPS, self.fps)

    def get_camera_info(self) -> dict:
        """Return actual camera configuration."""

        if self.capture is None:
            raise RuntimeError("Camera is not initialized.")

        return {
            "width": int(self.capture.get(cv2.CAP_PROP_FRAME_WIDTH)),
            "height": int(self.capture.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            "fps": self.capture.get(cv2.CAP_PROP_FPS),
        }

    def get_frame(self):
        """Capture and return a single frame."""

        if self.capture is None or not self.capture.isOpened():
            raise RuntimeError("Camera is not initialized.")

        success, frame = self.capture.read()

        if not success:
            raise RuntimeError("Failed to capture camera frame.")

        return frame

    def show_video(self) -> None:
        """Display continuous webcam footage and measure FPS."""

        if self.capture is None:
            raise RuntimeError("Camera is not initialized.")

        frame_count = 0
        start_time = time.perf_counter()
        fps = 0.0

        while True:
            frame = self.get_frame()
            frame_count += 1

            elapsed = time.perf_counter() - start_time

            if elapsed >= 1.0:
                fps = frame_count / elapsed
                frame_count = 0
                start_time = time.perf_counter()

            cv2.putText(frame, f"FPS: {fps:.1f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv2.imshow("Guitar Teacher - Camera", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cv2.destroyAllWindows()


    def stop(self) -> None:
        """Release webcam resources."""

        if self.capture is not None:
            self.capture.release()
            self.capture = None

        cv2.destroyAllWindows()

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.stop()


if __name__ == "__main__":
    with Camera(width=640, height=480, fps=30) as camera:
        print(camera.get_camera_info())
        camera.show_video()
