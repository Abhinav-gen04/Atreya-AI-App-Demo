import cv2
import numpy as np
from pathlib import Path
import mediapipe as mp
from src.vision.preprocess import preprocess_image

def show_preprocessing(image_path: str):
    # Initialize MediaPipe Face Detection
    mp_face_detection = mp.solutions.face_detection
    mp_drawing = mp.solutions.drawing_utils
    
    # Read image bytes
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    # Apply your preprocessing pipeline
    rgb, gray = preprocess_image(image_bytes)

    # Convert arrays back for display
    rgb_display = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    
    # Process with MediaPipe Face Detection
    with mp_face_detection.FaceDetection(
        model_selection=1, min_detection_confidence=0.5) as face_detection:
        
        # Convert to RGB for MediaPipe
        rgb_for_mp = cv2.cvtColor(rgb_display, cv2.COLOR_BGR2RGB)
        results = face_detection.process(rgb_for_mp)
        
        # Draw face detections on the RGB image
        if results.detections:
            for detection in results.detections:
                # Get bounding box coordinates
                h, w, c = rgb_display.shape
                bbox = detection.location_data.relative_bounding_box
                x = int(bbox.xmin * w)
                y = int(bbox.ymin * h)
                width = int(bbox.width * w)
                height = int(bbox.height * h)
                
                # Draw rectangle around face
                cv2.rectangle(rgb_display, (x, y), (x + width, y + height), (0, 255, 0), 2)
                
                # Draw keypoints (eyes, nose, mouth)
                keypoints = detection.location_data.relative_keypoints
                for keypoint in keypoints:
                    kx = int(keypoint.x * w)
                    ky = int(keypoint.y * h)
                    cv2.circle(rgb_display, (kx, ky), 3, (0, 0, 255), -1)
                
                # Display confidence score
                confidence = detection.score[0]
                cv2.putText(rgb_display, f'Conf: {confidence:.2f}', (x, y - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Display number of faces detected
        num_faces = len(results.detections) if results.detections else 0
        cv2.putText(rgb_display, f'Faces detected: {num_faces}', (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Stack side-by-side for visualization
    stacked = np.hstack((rgb_display, cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)))

    # Show in window
    cv2.imshow("Preprocessing: RGB with Face Detection (left) vs Gray-CLAHE (right)", stacked)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Example usage
    img_path = "tests/sample_face.jpg"  # 👈 Replace with your photo path
    if not Path(img_path).exists():
        raise FileNotFoundError(f"Image not found: {img_path}")
    show_preprocessing(img_path)