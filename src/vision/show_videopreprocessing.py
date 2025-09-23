import cv2
import numpy as np
import argparse
from pathlib import Path
from src.vision.videopreprocess import VideoProcessor

def visualize_preprocessing(video_path, output_dir=None, frame_interval=10, max_frames=20):
    """
    Visualize the video preprocessing pipeline with detailed information.
    
    Args:
        video_path: Path to the video file
        output_dir: Directory to save processed faces (optional)
        frame_interval: Process every nth frame
        max_frames: Maximum number of frames to process
    """
    processor = VideoProcessor(target_size=(256, 256))
    
    # Create output directory if specified
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        rgb_dir = Path(output_dir) / "rgb"
        gray_dir = Path(output_dir) / "grayscale"
        rgb_dir.mkdir(exist_ok=True)
        gray_dir.mkdir(exist_ok=True)
    
    print(f"Processing video: {video_path}")
    print(f"Frame interval: {frame_interval}, Max frames: {max_frames}")
    
    frame_count = 0
    processed_faces = 0
    
    for frame_num, frame in processor.extract_frames(video_path, frame_interval, max_frames):
        frame_count += 1
        
        # Create visualization frame
        vis_frame = frame.copy()
        
        # Detect faces
        bounding_boxes = processor.detect_faces(frame)
        
        # Draw bounding boxes and info
        face_count = 0
        for i, (x, y, w, h) in enumerate(bounding_boxes):
            # Draw bounding box
            cv2.rectangle(vis_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Extract and process face
            face_rgb = processor.extract_face(frame, (x, y, w, h))
            if face_rgb is not None:
                rgb_processed, gray_processed = processor.preprocess_face(face_rgb)
                
                # Save processed faces if output directory specified
                if output_dir:
                    face_id = f"frame_{frame_num:04d}_face_{i:02d}"
                    rgb_path = rgb_dir / f"{face_id}.jpg"
                    gray_path = gray_dir / f"{face_id}.jpg"
                    
                    cv2.imwrite(str(rgb_path), cv2.cvtColor(rgb_processed, cv2.COLOR_RGB2BGR))
                    cv2.imwrite(str(gray_path), gray_processed)
                    processed_faces += 1
                
                # Draw face number and create side-by-side view
                cv2.putText(vis_frame, f"Face {i}", (x, y - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                
                # Create a small preview of the processed face
                face_preview = cv2.resize(rgb_processed, (100, 100))
                face_preview_bgr = cv2.cvtColor(face_preview, cv2.COLOR_RGB2BGR)
                
                # Place preview in top-right corner
                preview_x = vis_frame.shape[1] - 110
                preview_y = 10 + i * 110
                if preview_y + 100 < vis_frame.shape[0]:
                    vis_frame[preview_y:preview_y+100, preview_x:preview_x+100] = face_preview_bgr
                    cv2.rectangle(vis_frame, (preview_x, preview_y), 
                                 (preview_x+100, preview_y+100), (255, 0, 0), 2)
            
            face_count += 1
        
        # Display frame information
        info_text = [
            f"Frame: {frame_num}",
            f"Faces: {face_count}",
            f"Total processed: {processed_faces}",
            "Press 'q' to quit, 'p' to pause"
        ]
        
        for i, text in enumerate(info_text):
            cv2.putText(vis_frame, text, (10, 30 + i * 25),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Show the visualization
        cv2.imshow("Video Preprocessing Pipeline", vis_frame)
        
        # Handle key presses
        key = cv2.waitKey(25) & 0xFF
        if key == ord('q'):  # Quit
            break
        elif key == ord('p'):  # Pause
            cv2.waitKey(0)
        elif key == ord('s'):  # Save current frame
            frame_path = f"frame_{frame_num:04d}.jpg"
            cv2.imwrite(frame_path, vis_frame)
            print(f"Saved frame to {frame_path}")
    
    cv2.destroyAllWindows()
    print(f"Processing complete. Processed {frame_count} frames, {processed_faces} faces.")

def compare_preprocessing_modes(video_path, frame_interval=30, max_frames=10):
    """
    Compare different preprocessing modes side by side.
    """
    processor = VideoProcessor()
    
    frames = list(processor.extract_frames(video_path, frame_interval, max_frames))
    if not frames:
        print("No frames extracted from video")
        return
    
    frame_num, frame = frames[0]
    bounding_boxes = processor.detect_faces(frame)
    
    if not bounding_boxes:
        print("No faces detected in the first frame")
        return
    
    # Extract the first face
    x, y, w, h = bounding_boxes[0]
    face_region = frame[y:y+h, x:x+w]
    
    # Apply different preprocessing techniques
    # 1. Original face
    original = cv2.resize(face_region, (256, 256))
    
    # 2. RGB conversion only
    rgb_only = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
    
    # 3. Grayscale only
    gray_only = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
    
    # 4. CLAHE on grayscale
    gray_clahe = processor.clahe.apply(gray_only)
    
    # 5. Full preprocessing (RGB + CLAHE grayscale)
    rgb_processed, gray_processed = processor.preprocess_face(face_region)
    
    # Create comparison visualization
    comparisons = [
        ("Original BGR", cv2.cvtColor(original, cv2.COLOR_BGR2RGB)),
        ("RGB Only", rgb_only),
        ("Grayscale", cv2.cvtColor(gray_only, cv2.COLOR_GRAY2RGB)),
        ("CLAHE Grayscale", cv2.cvtColor(gray_clahe, cv2.COLOR_GRAY2RGB)),
        ("Full Preprocessing RGB", rgb_processed),
        ("Full Preprocessing Gray", cv2.cvtColor(gray_processed, cv2.COLOR_GRAY2RGB))
    ]
    
    # Create a grid of comparisons
    rows = 2
    cols = 3
    cell_size = 256
    grid = np.zeros((rows * cell_size, cols * cell_size, 3), dtype=np.uint8)
    
    for i, (title, img) in enumerate(comparisons):
        row = i // cols
        col = i % cols
        
        # Resize if needed and place in grid
        if img.shape[:2] != (cell_size, cell_size):
            img = cv2.resize(img, (cell_size, cell_size))
        
        # Convert to 3 channels if needed
        if len(img.shape) == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        
        # Place in grid
        y_start = row * cell_size
        y_end = y_start + cell_size
        x_start = col * cell_size
        x_end = x_start + cell_size
        grid[y_start:y_end, x_start:x_end] = img
        
        # Add title
        cv2.putText(grid, title, (x_start + 10, y_start + 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Show comparison
    cv2.imshow("Preprocessing Comparison", grid)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Visualize video preprocessing pipeline")
    parser.add_argument("video_path", help="Path to the video file")
    parser.add_argument("--output", "-o", help="Output directory for processed faces")
    parser.add_argument("--interval", "-i", type=int, default=10, 
                       help="Frame processing interval (default: 10)")
    parser.add_argument("--max-frames", "-m", type=int, default=50,
                       help="Maximum frames to process (default: 50)")
    parser.add_argument("--compare", "-c", action="store_true",
                       help="Compare preprocessing modes instead of processing video")
    
    args = parser.parse_args()
    
    if not Path(args.video_path).exists():
        print(f"Error: Video file not found: {args.video_path}")
        exit(1)
    
    if args.compare:
        compare_preprocessing_modes(args.video_path, args.interval, min(args.max_frames, 1))
    else:
        visualize_preprocessing(
            args.video_path, 
            args.output, 
            args.interval, 
            args.max_frames
        )