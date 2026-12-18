
"""Integration tests for webcam capture.

These tests require a physical webcam to be connected.
"""

import time

import cv2
import pytest

from packages.vision.camera import Camera


@pytest.fixture
def camera():
    """Initialize webcam and release it after testing."""

    cam = Camera(width=640, height=480, fps=30)

    try:
        cam.start()
    except RuntimeError:
        pytest.skip("No accessible webcam found.")

    yield cam

    cam.stop()


def test_camera_initializes(camera):
    """Verify that the webcam initializes successfully."""

    assert camera.capture is not None
    assert camera.capture.isOpened()


def test_camera_captures_frame(camera):
    """Verify that the webcam returns a valid frame."""

    frame = camera.get_frame()

    assert frame is not None
    assert frame.size > 0
    assert len(frame.shape) == 3
    assert frame.shape[2] == 3


def test_camera_resolution(camera):
    """Verify actual camera resolution."""

    info = camera.get_camera_info()

    assert info["width"] > 0
    assert info["height"] > 0

    # Allow the camera to negotiate a different resolution.
    assert info["width"] <= 1280
    assert info["height"] <= 720


def test_camera_frame_dimensions(camera):
    """Verify captured frame dimensions match camera settings."""

    frame = camera.get_frame()

    height, width = frame.shape[:2]

    assert width == int(camera.capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    assert height == int(camera.capture.get(cv2.CAP_PROP_FRAME_HEIGHT))


def test_camera_captures_multiple_frames(camera):
    """Verify that multiple frames can be captured."""

    frames = []

    for _ in range(10):
        frame = camera.get_frame()
        frames.append(frame)

    assert len(frames) == 10

    for frame in frames:
        assert frame is not None
        assert frame.size > 0


def test_camera_capture_performance(camera):
    """Measure average capture FPS over a short period."""

    frame_count = 0
    duration = 5

    start_time = time.perf_counter()

    while time.perf_counter() - start_time < duration:
        frame = camera.get_frame()

        assert frame is not None
        frame_count += 1

    elapsed = time.perf_counter() - start_time
    actual_fps = frame_count / elapsed

    print(f"\nMeasured camera FPS: {actual_fps:.2f}")

    # Basic performance threshold, not a strict 30 FPS guarantee.
    assert actual_fps >= 10, (
        f"Camera performance too low: {actual_fps:.2f} FPS"
    )


def test_camera_releases_resources():
    """Verify that stopping the camera releases resources."""

    cam = Camera(width=640, height=480, fps=30)

    try:
        cam.start()
        assert cam.capture is not None
        assert cam.capture.isOpened()

        cam.stop()

        assert cam.capture is None

    finally:
        cam.stop()
