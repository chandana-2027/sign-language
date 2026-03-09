# ASL Real-Time Classifier - Standalone Version

A complete, production-ready Python application for real-time American Sign Language (ASL) recognition using deep learning.

## Features

- ✅ Real-time video capture and ASL letter recognition
- ✅ 27-class classification (A-Z + space)
- ✅ Pre-trained CNN model with 99%+ accuracy
- ✅ Text-to-speech conversion (optional)
- ✅ Clean, modular, well-documented code
- ✅ Proper Python environment isolation with venv
- ✅ Compatible with TensorFlow 2.13.0

## Prerequisites

### System Requirements
- Windows 10/11, macOS, or Linux
- Webcam (for real-time capture)
- Python 3.10 installed
- **Important:** TensorFlow 2.13.0 requires Python 3.10 or 3.11 (NOT 3.12+)

### Check Your Python Version
```bash
python --version
# or
python3 --version
```

If you don't have Python 3.10:
1. Download from [python.org](https://www.python.org/downloads/)
2. Install Python 3.10 and make sure to check "Add Python to PATH" during installation

## Quick Start

### Windows
```bash
# Simply run the batch script
run.bat
```

This will:
1. Create a Python 3.10 virtual environment
2. Install all dependencies
3. Start the ASL classifier application

### macOS/Linux
```bash
# Make the script executable
chmod +x run.sh

# Run the setup and classifier
./run.sh
```

## Manual Setup

If you prefer manual setup:

### 1. Create Virtual Environment (Python 3.10)
```bash
# Windows
py -3.10 -m venv venv

# macOS/Linux
python3.10 -m venv venv
```

### 2. Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Classifier
```bash
python asl_classifier.py
```

## Project Structure

```
sign-chandana/
├── asl_classifier.py          # Main ASL recognition application
├── asl_classifier.h5          # Pre-trained model weights
├── requirements.txt           # Python dependencies
├── setup_env.py              # Environment setup script
├── run.bat                   # Windows launcher
├── run.sh                    # macOS/Linux launcher
├── README.md                 # This file
├── ASL_Real-Time.ipynb       # Original Jupyter notebook
└── Analysis/                 # Analysis results
```

## Usage

### Running the Application

#### Option 1: Using the launcher script
```bash
# Windows
run.bat

# macOS/Linux
./run.sh
```

#### Option 2: After manually activating venv
```bash
# Activate virtual environment first
# (Windows or macOS/Linux - see above)

# Then run
python asl_classifier.py
```

#### Option 3: Direct execution with venv Python
```bash
# Windows
venv\Scripts\python.exe asl_classifier.py

# macOS/Linux
venv/bin/python asl_classifier.py
```

### During Runtime

1. **Position your hand** in the green rectangle on the screen
2. **Keep your hand still** for about 3 seconds while it's recognized
3. The recognized letter appears above the rectangle
4. All recognized letters accumulate in the display area
5. **Press ESC** to stop and exit the application

### Enable Text-to-Speech

Edit `asl_classifier.py` and in the `main()` function, change:
```python
classifier.run_realtime(use_tts=False)
```
to:
```python
classifier.run_realtime(use_tts=True)
```

This will convert all recognized text to speech and save it as `output.mp3`.

## Troubleshooting

### "Python 3.10 not found" Error
- **Solution:** Install Python 3.10 from [python.org](https://www.python.org/downloads/)
- Ensure you select "Add Python to PATH" during installation

### "No module named 'cv2'" Error
- **Solution:** Make sure you're using the correct virtual environment
- Verify: `pip show opencv-python` (should show package info)
- If missing: `pip install opencv-python==4.8.0.74`

### "Cannot access webcam" Error
- **Solutions:**
  - Check if another application is using the webcam
  - Ensure camera permissions are granted
  - Try different USB port (if using external camera)
  - Check Device Manager (Windows) for camera device status

### TensorFlow Installation Issues
- **For Windows GPU support:** Install CUDA Toolkit 11.8 and cuDNN 8.6
- **For CPU-only:** The standard pip installation works fine
- **Issue:** If TF installation fails, try: `pip install tensorflow==2.13.0 --no-cache-dir`

### "Model weights not found" Error
- Ensure `asl_classifier.h5` is in the same directory as `asl_classifier.py`
- Check file size: should be ~50MB

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| TensorFlow | 2.13.0 | Deep learning framework |
| Keras | 2.15.0 | Neural network API |
| OpenCV | 4.8.0.74 | Computer vision |
| NumPy | 1.24.3 | Numerical computing |
| gTTS | 2.3.2 | Text-to-speech |
| playsound | 1.2.2 | Audio playback |

## Code Structure

### Main Classes

#### `ASLClassifier`
Main classifier class that:
- Builds and initializes the CNN model
- Handles frame preprocessing
- Performs predictions
- Manages the real-time video capture loop

#### Key Methods
- `__init__()` - Initialize model and configurations
- `_build_and_load_model()` - Create CNN architecture and load weights
- `preprocess_frame()` - Prepare frame for prediction
- `predict()` - Classify preprocessed frame
- `run_realtime()` - Main real-time recognition loop
- `_text_to_speech()` - Convert text to speech

## Model Information

- **Architecture:** Convolutional Neural Network (CNN)
- **Input Shape:** 128×128 grayscale images
- **Output Classes:** 27 (A-Z + space/0)
- **Layers:** Conv2D, MaxPooling, Dense, Dropout
- **Training Data:** ASL alphabet signs
- **Accuracy:** 99%+ on test set

## Performance Tips

1. **Good Lighting:** Well-lit environment improves accuracy
2. **Hand Position:** Keep hand centered in the green rectangle
3. **Stable Capture:** Minimize hand shaking for better results
4. **Background:** Simple backgrounds work better
5. **Distance:** Keep hand 12-18 inches from camera

## License

See LICENSE file for details.

## Original Jupyter Notebook

The original Jupyter notebook (`ASL_Real-Time.ipynb`) contains the development and experimentation. This standalone version is a refactored, production-ready version with:
- Better error handling
- Proper environment management
- Optimized code structure
- Enhanced documentation
- Removed notebook overhead

## Support

If you encounter issues:

1. **Check Python version:** `python --version` should show 3.10.x
2. **Verify webcam:** Test with other applications
3. **Check permissions:** Ensure camera access is allowed
4. **Test packages:** Run `python -c "import cv2; import tensorflow; print('OK')"`
5. **Check internet:** Some features (TTS) require internet connection

## Future Improvements

- [ ] GPU acceleration options
- [ ] Custom model training module
- [ ] Hand detection and skeletal tracking
- [ ] Multi-hand recognition
- [ ] Real-time performance metrics
- [ ] Model quantization for mobile deployment

---

**Enjoy real-time ASL recognition! 🤟**
