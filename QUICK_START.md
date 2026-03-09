# ASL Real-Time Classifier - Quick Start Guide

## ✅ Environment Setup Complete!

Your Python 3.10 virtual environment has been successfully created with all required dependencies installed.

### Installed Versions
- **TensorFlow:** 2.13.0
- **Keras:** 2.13.1
- **OpenCV:** 4.8.0.74
- **Python:** 3.10

## 🚀 Quick Start (Choose One)

### Option 1: Using the Batch Script (Easiest for Windows)
```batch
run.bat
```
This will automatically activate the environment and run the classifier.

### Option 2: Direct Command
```bash
venv\Scripts\python.exe asl_classifier.py
```

### Option 3: Manual Activation
```bash
# Activate virtual environment
venv\Scripts\activate

# Run the classifier
python asl_classifier.py

# Deactivate when done
deactivate
```

## 📺 How to Use

1. **Start the Application**
   - Run using one of the methods above
   - Grant camera permissions if prompted

2. **Position Your Hand**
   - Place your hand in the green rectangle
   - Make sure there's good lighting
   - Keep distance 12-18 inches from camera

3. **Recognition**
   - Hold sign for ~3 seconds
   - Current letter appears above the rectangle
   - Recognized text accumulates on the right side

4. **Exit**
   - Press **ESC** key to stop and close the application

## 🔧 File Structure

```
sign-chandana/
├── asl_classifier.py      ← Main application (RUN THIS)
├── asl_classifier.h5      ← Pre-trained model (required)
├── requirements.txt       ← Python dependencies
├── setup_env.py          ← Environment setup script
├── venv/                 ← Virtual environment (created)
├── run.bat              ← Windows batch launcher
├── run.sh               ← macOS/Linux launcher
├── SETUP_GUIDE.md       ← Detailed setup documentation
└── QUICK_START.md       ← This file
```

## ⚙️ Configuration

### Enable Text-to-Speech
Edit `asl_classifier.py` and change line in `main()`:
```python
# Change this:
classifier.run_realtime(use_tts=False)

# To this:
classifier.run_realtime(use_tts=True)
```

## 🐛 Troubleshooting

### "Cannot import module" Error
```bash
# Reinstall dependencies
venv\Scripts\pip.exe install -r requirements.txt
```

### Webcam Not Working
- Check if another app is using the camera
- Try restarting the application
- Check Device Manager for camera status

### Slow Performance
- Reduce light sources
- Move closer to camera
- Close background applications

## 📊 Model Information

- **Classes:** 27 (A-Z + space)
- **Input:** 128×128 grayscale images
- **Architecture:** Convolutional Neural Network
- **Accuracy:** 99%+ on validation set

## 📚 Learn More

See `SETUP_GUIDE.md` for:
- Detailed installation instructions
- Advanced configuration options
- Performance optimization tips
- GPU acceleration setup
- Troubleshooting guide

## ✨ Features

✅ Real-time video capture and processing
✅ 99%+ accurate ASL recognition  
✅ Text accumulation
✅ Optional text-to-speech conversion
✅ Clean, modern UI with OpenCV
✅ Proper error handling
✅ Production-ready code

## 🎯 Next Steps

1. **Test Basic Recognition**
   - Run the app with default settings
   - Test with different hand poses
   - Verify webcam quality

2. **Enable Text-to-Speech** (Optional)
   - Edit `asl_classifier.py`
   - Set `use_tts=True`
   - Requires internet connection for audio synthesis

3. **Performance Optimization** (Advanced)
   - See SETUP_GUIDE.md for GPU configuration
   - Fine-tune recognition thresholds in code
   - Experiment with lighting conditions

## 📞 Support

If issues persist:
1. Check Python version: `python --version` (should be 3.10.x)
2. Verify packages: `pip list | findstr tensorflow`
3. Test imports: `venv\Scripts\python.exe -c "import tensorflow; print(tensorflow.__version__)"`
4. Check for error logs in console output

---

**Ready to recognize ASL in real-time! 🤟**

Happy signing! 👋
