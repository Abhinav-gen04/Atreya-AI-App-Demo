import cv2
import numpy as np
import unittest
from pathlib import Path
from src.vision.videopreprocess import VideoProcessor
import tempfile
import os

class TestVideoPreprocessing(unittest.TestCase):
    """Test cases for video preprocessing functionality"""
    
    def setUp(self):
        """Set up test environment"""
        self.processor = VideoProcessor(target_size=(128, 128))
        self.test_video_path = self._create_test_video()
        
    def tearDown(self):
        """Clean up after tests"""
        if os.path.exists(self.test_video_path):
            os.remove(self.test_video_path)
    
    def _create_test_video(self):
        """Create a simple test video with a colored square"""
        temp_dir = tempfile.gettempdir()
        video_path = os.path.join(temp_dir, "test_video.avi")
        
        # Create a simple video with a moving colored square
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        out = cv2.VideoWriter(video_path, fourcc, 20.0, (640, 480))
        
        for i in range(30):  # 30 frames
            frame = np.zeros((480, 640, 3), dtype=np.uint8)
            # Draw a moving square
            cv2.rectangle(frame, (50+i*5, 50+i*3), (150+i*5, 150+i*3), (0, 255, 0), -1)
            out.write(frame)
        
        out.release()
        return video_path
    
    def test_video_processor_initialization(self):
        """Test that VideoProcessor initializes correctly"""
        self.assertIsNotNone(self.processor.face_detection)
        self.assertEqual(self.processor.target_size, (128, 128))
        self.assertEqual(self.processor.min_detection_confidence, 0.5)
    
    def test_extract_frames(self):
        """Test frame extraction from video"""
        frames = list(self.processor.extract_frames(self.test_video_path, frame_interval=10, max_frames=3))
        self.assertEqual(len(frames), 3)
        
        for frame_num, frame in frames:
            self.assertIsInstance(frame_num, int)
            self.assertIsInstance(frame, np.ndarray)
            self.assertEqual(frame.shape[2], 3)  # 3 channels
    
    def test_detect_faces_in_test_video(self):
        """Test face detection in our test video (should find no faces)"""
        frames = list(self.processor.extract_frames(self.test_video_path, max_frames=1))
        frame_num, frame = frames[0]
        
        bounding_boxes = self.processor.detect_faces(frame)
        # Our test video has no faces, so should return empty list
        self.assertEqual(len(bounding_boxes), 0)
    
    def test_preprocess_face(self):
        """Test face preprocessing function"""
        # Create a test face image
        test_face = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
        
        rgb_processed, gray_processed = self.processor.preprocess_face(test_face)
        
        # Check output types and shapes
        self.assertIsInstance(rgb_processed, np.ndarray)
        self.assertIsInstance(gray_processed, np.ndarray)
        self.assertEqual(rgb_processed.shape, (128, 128, 3))  # Resized to target
        self.assertEqual(gray_processed.shape, (128, 128))    # Grayscale
    
    def test_process_video_with_output(self):
        """Test full video processing with output directory"""
        with tempfile.TemporaryDirectory() as temp_dir:
            processed_faces = self.processor.process_video(
                self.test_video_path,
                frame_interval=15,
                max_frames=5,
                output_dir=temp_dir
            )
            
            # Check that output directories were created
            rgb_dir = os.path.join(temp_dir, "rgb")
            gray_dir = os.path.join(temp_dir, "grayscale")
            self.assertTrue(os.path.exists(rgb_dir))
            self.assertTrue(os.path.exists(gray_dir))
            
            # Check that some files were created (though no faces in our test video)
            rgb_files = os.listdir(rgb_dir)
            gray_files = os.listdir(gray_dir)
            
            # Our test video has no faces, so no files should be created
            self.assertEqual(len(rgb_files), 0)
            self.assertEqual(len(gray_files), 0)

# Additional test with a real face video (if available)
class TestWithRealFaceVideo(unittest.TestCase):
    """Test with a real video containing faces (if available)"""
    
    @classmethod
    def setUpClass(cls):
        """Check if test face video exists"""
        cls.face_video_path = "tests/test_face_video.mp4"
        cls.has_face_video = os.path.exists(cls.face_video_path)
    
    def setUp(self):
        """Set up processor"""
        self.processor = VideoProcessor()
    
    def test_with_real_face_video(self):
        """Test with a real video containing faces (if available)"""
        if not self.has_face_video:
            self.skipTest("Test face video not available")
        
        # Test frame extraction
        frames = list(self.processor.extract_frames(self.face_video_path, max_frames=2))
        self.assertEqual(len(frames), 2)
        
        # Test face detection on first frame
        frame_num, frame = frames[0]
        bounding_boxes = self.processor.detect_faces(frame)
        
        # Should detect at least one face
        self.assertGreater(len(bounding_boxes), 0)
        
        # Test face extraction
        face_img = self.processor.extract_face(frame, bounding_boxes[0])
        self.assertIsNotNone(face_img)
        self.assertEqual(face_img.shape[:2], self.processor.target_size[::-1])
        
        # Test preprocessing
        rgb_processed, gray_processed = self.processor.preprocess_face(face_img)
        self.assertEqual(rgb_processed.shape, (256, 256, 3))
        self.assertEqual(gray_processed.shape, (256, 256))

if __name__ == "__main__":
    # Run tests
    unittest.main(verbosity=2)