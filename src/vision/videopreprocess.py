import cv2
import numpy as np
import mediapipe as mp
from pathlib import Path
from typing import Generator, Tuple, List, Optional
import os

class VideoProcessor:
    def __init__(self, 
                 target_size: Tuple[int, int] = (256, 256),
                 min_detection_confidence: float = 0.5):
        """
        Initialize the video processor with face detection capabilities.
        
        Args:
            target_size: Target size for processed faces (width, height)
            min_detection_confidence: Minimum confidence for face detection
        """
        self.target_size = target_size
        self.min_detection_confidence = min_detection_confidence
        
        # Initialize MediaPipe Face Detection
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_drawing = mp.solutions.drawing_utils
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=1, 
            min_detection_confidence=self.min_detection_confidence
        )
        
        # Initialize CLAHE for contrast enhancement
        self.clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    
    def extract_frames(self, video_path: str, 
                      frame_interval: int = 1,
                      max_frames: Optional[int] = None) -> Generator[Tuple[int, np.ndarray], None, None]:
        """
        Extract frames from a video file.
        
        Args:
            video_path: Path to the video file
            frame_interval: Extract every nth frame (1 = all frames)
            max_frames: Maximum number of frames to extract (None for all)
            
        Yields:
            Tuple of (frame_number, frame_image)
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        frame_count = 0
        extracted_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            if frame_count % frame_interval == 0:
                yield frame_count, frame
                extracted_count += 1
                
                if max_frames and extracted_count >= max_frames:
                    break
                    
            frame_count += 1
            
        cap.release()
    
    def detect_faces(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Detect faces in a frame using MediaPipe.
        
        Args:
            frame: Input frame in BGR format
            
        Returns:
            List of bounding boxes (x, y, width, height)
        """
        # Convert to RGB for MediaPipe
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_detection.process(frame_rgb)
        
        bounding_boxes = []
        if results.detections:
            h, w, _ = frame.shape
            for detection in results.detections:
                bbox = detection.location_data.relative_bounding_box
                x = int(bbox.xmin * w)
                y = int(bbox.ymin * h)
                width = int(bbox.width * w)
                height = int(bbox.height * h)
                
                # Ensure bounding box is within frame boundaries
                x = max(0, x)
                y = max(0, y)
                width = min(width, w - x)
                height = min(height, h - y)
                
                bounding_boxes.append((x, y, width, height))
                
        return bounding_boxes
    
    def extract_face(self, frame: np.ndarray, bbox: Tuple[int, int, int, int]) -> np.ndarray:
        """
        Extract and preprocess a face region from a frame.
        
        Args:
            frame: Input frame in BGR format
            bbox: Bounding box (x, y, width, height)
            
        Returns:
            Preprocessed face image
        """
        x, y, w, h = bbox
        
        # Extract face region
        face_region = frame[y:y+h, x:x+w]
        
        if face_region.size == 0:
            return None
            
        # Resize to target size
        face_resized = cv2.resize(face_region, self.target_size)
        
        # Convert to RGB
        face_rgb = cv2.cvtColor(face_resized, cv2.COLOR_BGR2RGB)
        
        return face_rgb
    
    def preprocess_face(self, face_image: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """
        Preprocess a face image for feature extraction.
        
        Args:
            face_image: Face image in RGB format
            
        Returns:
            Tuple of (RGB image, contrast-enhanced grayscale image)
        """
        # Convert to grayscale
        gray = cv2.cvtColor(face_image, cv2.COLOR_RGB2GRAY)
        
        # Apply CLAHE for contrast enhancement
        gray_eq = self.clahe.apply(gray)
        
        return face_image, gray_eq
    
    def process_video(self, video_path: str, 
                     frame_interval: int = 10,
                     max_frames: Optional[int] = 100,
                     output_dir: Optional[str] = None) -> List[Tuple[np.ndarray, np.ndarray]]:
        """
        Process a video file to extract and preprocess faces.
        
        Args:
            video_path: Path to the video file
            frame_interval: Process every nth frame
            max_frames: Maximum number of frames to process
            output_dir: Directory to save processed faces (optional)
            
        Returns:
            List of preprocessed face tuples (RGB, grayscale)
        """
        processed_faces = []
        
        # Create output directory if specified
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
            rgb_dir = os.path.join(output_dir, "rgb")
            gray_dir = os.path.join(output_dir, "grayscale")
            os.makedirs(rgb_dir, exist_ok=True)
            os.makedirs(gray_dir, exist_ok=True)
        
        # Process each frame
        for frame_num, frame in self.extract_frames(video_path, frame_interval, max_frames):
            # Detect faces in the frame
            bounding_boxes = self.detect_faces(frame)
            
            if not bounding_boxes:
                print(f"No faces detected in frame {frame_num}")
                continue
                
            print(f"Found {len(bounding_boxes)} face(s) in frame {frame_num}")
            
            # Process each detected face
            for i, bbox in enumerate(bounding_boxes):
                # Extract face region
                face_rgb = self.extract_face(frame, bbox)
                
                if face_rgb is None:
                    continue
                    
                # Preprocess the face
                rgb_processed, gray_processed = self.preprocess_face(face_rgb)
                
                # Store the results
                processed_faces.append((rgb_processed, gray_processed))
                
                # Save to disk if output directory is specified
                if output_dir:
                    face_id = f"frame_{frame_num:04d}_face_{i:02d}"
                    rgb_path = os.path.join(rgb_dir, f"{face_id}.jpg")
                    gray_path = os.path.join(gray_dir, f"{face_id}.jpg")
                    
                    cv2.imwrite(rgb_path, cv2.cvtColor(rgb_processed, cv2.COLOR_RGB2BGR))
                    cv2.imwrite(gray_path, gray_processed)
        
        return processed_faces
    
    def visualize_processing(self, video_path: str, 
                           frame_interval: int = 30,
                           max_frames: int = 10):
        """
        Visualize the video processing pipeline with face detection.
        
        Args:
            video_path: Path to the video file
            frame_interval: Process every nth frame
            max_frames: Maximum number of frames to process
        """
        for frame_num, frame in self.extract_frames(video_path, frame_interval, max_frames):
            # Create a copy for visualization
            vis_frame = frame.copy()
            
            # Detect faces
            bounding_boxes = self.detect_faces(frame)
            
            # Draw bounding boxes and info
            for i, (x, y, w, h) in enumerate(bounding_boxes):
                # Draw bounding box
                cv2.rectangle(vis_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
                # Draw face number
                cv2.putText(vis_frame, f"Face {i}", (x, y - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            # Display frame info
            cv2.putText(vis_frame, f"Frame: {frame_num}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(vis_frame, f"Faces: {len(bounding_boxes)}", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Show the frame
            cv2.imshow("Video Processing - Press 'q' to quit", vis_frame)
            
            # Break on 'q' key press
            if cv2.waitKey(25) & 0xFF == ord('q'):
                break
                
        cv2.destroyAllWindows()


# Example usage
if __name__ == "__main__":
    # Initialize the video processor
    processor = VideoProcessor(target_size=(256, 256))
    
    # Process a video file
    video_path = "sample_video.mp4"  # Replace with your video path
    
    if os.path.exists(video_path):
        # Option 1: Process and save faces
        processed_faces = processor.process_video(
            video_path, 
            frame_interval=15,  # Process every 15th frame
            max_frames=50,      # Process maximum 50 frames
            output_dir="processed_faces"  # Save output to this directory
        )
        
        print(f"Processed {len(processed_faces)} faces")
        
        # Option 2: Visualize the processing
        processor.visualize_processing(video_path, frame_interval=30, max_frames=20)
    else:
        print(f"Video file not found: {video_path}")
        print("Please update the video_path variable with a valid video file.")