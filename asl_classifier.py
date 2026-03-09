"""
Real-Time ASL (American Sign Language) Classifier
This script captures video from webcam and recognizes ASL letters in real-time.
Optionally converts recognized text to speech.
"""

import os
import sys
import cv2
import numpy as np
import tensorflow as tf
from gtts import gTTS
from pathlib import Path

# Optional: playsound for audio playback
try:
    from playsound import playsound as play_audio
    PLAYSOUND_AVAILABLE = True
except ImportError:
    PLAYSOUND_AVAILABLE = False
    play_audio = None


class ASLClassifier:
    """Real-time ASL recognition system using trained neural network."""
    
    def __init__(self, model_path='asl_classifier.h5'):
        """
        Initialize the ASL classifier.
        
        Args:
            model_path (str): Path to the trained model weights file.
        """
        self.model_path = model_path
        self.img_size = 128
        self.min_value = 70
        self.color_dict = (0, 255, 0)  # Green color for rectangle
        
        # ASL labels mapping (0-26 classes)
        self.labels_dict = {
            0: '0', 1: 'A', 2: 'B', 3: 'C', 4: 'D', 5: 'E', 6: 'F', 7: 'G',
            8: 'H', 9: 'I', 10: 'J', 11: 'K', 12: 'L', 13: 'M', 14: 'N',
            15: 'O', 16: 'P', 17: 'Q', 18: 'R', 19: 'S', 20: 'T', 21: 'U',
            22: 'V', 23: 'W', 24: 'X', 25: 'Y', 26: 'Z'
        }
        
        self.model = self._build_and_load_model()
    
    def _build_and_load_model(self):
        """Build the CNN model architecture and load pre-trained weights."""
        print("Building model architecture...")
        
        model = tf.keras.Sequential([
            tf.keras.layers.Conv2D(32, kernel_size=(3, 3), activation='relu', 
                                  input_shape=(128, 128, 1), name='conv2d_3'),
            tf.keras.layers.MaxPooling2D(pool_size=(2, 2), name='max_pooling2d_3'),
            tf.keras.layers.Conv2D(32, kernel_size=(3, 3), activation='relu', 
                                  name='conv2d_4'),
            tf.keras.layers.MaxPooling2D(pool_size=(2, 2), name='max_pooling2d_4'),
            tf.keras.layers.Flatten(name='flatten_2'),
            tf.keras.layers.Dense(128, activation='relu', name='dense_5'),
            tf.keras.layers.Dropout(0.5, name='dropout_3'),
            tf.keras.layers.Dense(96, activation='relu', name='dense_6'),
            tf.keras.layers.Dense(64, activation='relu', name='dense_7'),
            tf.keras.layers.Dropout(0.5, name='dropout_4'),
            tf.keras.layers.Dense(27, activation='softmax', name='dense_8')
        ])
        
        # Load pre-trained weights
        if os.path.exists(self.model_path):
            print(f"Loading weights from {self.model_path}...")
            model.load_weights(self.model_path, by_name=True)
            print("Model loaded successfully!")
        else:
            print(f"Warning: Model file '{self.model_path}' not found!")
            
        return model
    
    def preprocess_frame(self, gray_frame):
        """
        Preprocess a grayscale frame for model prediction.
        
        Args:
            gray_frame: Grayscale image patch
            
        Returns:
            Preprocessed image ready for prediction
        """
        # Apply Gaussian blur
        blur = cv2.GaussianBlur(gray_frame, (5, 5), 2)
        
        # Adaptive threshold
        th3 = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY_INV, 11, 2)
        
        # Threshold
        ret, res = cv2.threshold(th3, self.min_value, 255, 
                                cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        
        # Resize to model input size
        resized = cv2.resize(res, (self.img_size, self.img_size))
        
        # Normalize
        normalized = resized / 255.0
        
        # Reshape for model input (batch_size, height, width, channels)
        reshaped = np.reshape(normalized, (1, self.img_size, self.img_size, 1))
        
        return resized, reshaped
    
    def predict(self, preprocessed_frame):
        """
        Predict the ASL letter from preprocessed frame.
        
        Args:
            preprocessed_frame: Preprocessed frame ready for prediction
            
        Returns:
            Label predicted
        """
        result = self.model.predict(preprocessed_frame, verbose=0)
        label = np.argmax(result, axis=1)[0]
        return label
    
    def run_realtime(self, use_tts=False):
        """
        Run real-time ASL recognition from webcam.
        
        Args:
            use_tts (bool): Whether to convert recognized text to speech.
        """
        print("Starting real-time ASL recognition...")
        print("Press ESC to exit")
        print("-" * 50)
        
        source = cv2.VideoCapture(0)
        
        if not source.isOpened():
            print("Error: Cannot access webcam. Please check your device.")
            return
        
        count = 0
        recognized_string = " "
        prev_letter = " "
        prev_val = 0
        
        try:
            while True:
                ret, img = source.read()
                
                if not ret:
                    print("Error: Failed to capture frame. Exiting...")
                    break
                
                # Convert to grayscale
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                
                # Draw rectangle for capture region
                cv2.rectangle(img, (24, 24), (250, 250), self.color_dict, 2)
                
                # Extract region of interest
                crop_img = gray[24:250, 24:250]
                
                # Increment counter
                count += 1
                
                # Update timer display
                if count % 100 == 0:
                    prev_val = count
                
                # Display counter
                cv2.putText(img, str(prev_val // 100), (300, 150),
                           cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 2)
                
                # Preprocess frame
                processed, reshaped = self.preprocess_frame(crop_img)
                
                # Predict
                label = self.predict(reshaped)
                
                # Update recognized text every 300 frames
                if count == 300:
                    count = 99
                    prev_letter = self.labels_dict[label]
                    
                    if label == 0:  # Space character
                        recognized_string += " "
                    else:
                        recognized_string += prev_letter
                
                # Display current letter and recognized text
                cv2.putText(img, prev_letter, (24, 14),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                cv2.putText(img, recognized_string, (275, 50),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 2)
                
                # Display frames
                cv2.imshow("Processed", processed)
                cv2.imshow('Real-Time ASL Recognition', img)
                
                # Check for ESC key
                key = cv2.waitKey(1)
                if key == 27:  # ESC
                    break
            
            print(f"\nRecognized Text: {recognized_string}")
            
            # Convert to speech if enabled
            if use_tts and recognized_string.strip():
                self._text_to_speech(recognized_string)
        
        finally:
            cv2.destroyAllWindows()
            source.release()
            print("Real-time recognition ended.")
    
    def _text_to_speech(self, text, output_file="output.mp3"):
        """
        Convert recognized text to speech.
        
        Args:
            text (str): Text to convert to speech.
            output_file (str): Output file name for MP3.
        """
        try:
            print(f"\nConverting text to speech: '{text}'")
            
            # Create gTTS object
            tts = gTTS(text=text, lang='en', slow=False)
            
            # Save to file
            tts.save(output_file)
            print(f"Saved audio to: {output_file}")
            
            # Try to play the audio if playsound is available
            if PLAYSOUND_AVAILABLE and play_audio:
                try:
                    play_audio(output_file)
                    print("Playing audio...")
                except Exception as e:
                    print(f"Could not play audio with playsound: {e}")
                    # Fall back to system command
                    self._play_audio_fallback(output_file)
            else:
                # Use system command to play audio
                self._play_audio_fallback(output_file)
            
        except Exception as e:
            print(f"Error in text-to-speech: {e}")
    
    def _play_audio_fallback(self, file_path):
        """
        Fallback method to play audio using system command.
        
        Args:
            file_path (str): Path to audio file.
        """
        try:
            if sys.platform == 'win32':
                os.system(f'start {file_path}')
            elif sys.platform == 'darwin':  # macOS
                os.system(f'open {file_path}')
            else:  # Linux
                os.system(f'xdg-open {file_path}')
            print("Playing audio...")
        except Exception as e:
            print(f"Could not play audio: {e}")
            print(f"Audio saved to: {file_path} - You can play it manually.")


def main():
    """Main entry point."""
    # Verify model file exists
    if not os.path.exists('asl_classifier.h5'):
        print("Error: 'asl_classifier.h5' not found in current directory!")
        print("Please ensure the model file is in the same directory as this script.")
        sys.exit(1)
    
    # Initialize classifier
    classifier = ASLClassifier(model_path='asl_classifier.h5')
    
    # Run real-time recognition
    # Set use_tts=True to enable text-to-speech
    classifier.run_realtime(use_tts=False)


if __name__ == '__main__':
    main()
