# ASL Classifier - Setup Complete ✓

The environment is now fully configured and the model loads successfully!

## What was fixed:
1. **Incompatible Keras version**: Downgraded from Keras 3.13.2 → 2.15.0
2. **TensorFlow version**: Installed TensorFlow 2.13.0 for legacy h5 model compatibility  
3. **Model architecture mismatch**: Rebuilt the model with the correct layer dimensions:
   - Conv2D(32) → MaxPool → Conv2D(32) → MaxPool
   - Flatten → Dense(128) → Dropout(0.5)
   - Dense(96) → Dense(64) → Dropout(0.5) → Dense(27)

## To run the real-time classifier:

```python
# In the Jupyter notebook, cell 4 starts the webcam demo:
# - Hold an ASL letter gesture in front of the camera (within the green box)
# - Wait ~3 seconds for prediction
# - The predicted letter appears on screen
# - Press Esc to exit
```

**Note**: Cell 4 requires an active **webcam** and a display. It captures live video and predicts ASL gestures in real-time.

All required packages are installed:
- tensorflow 2.13.0 ✓
- keras 2.15.0 ✓
- opencv-python ✓  
- numpy, scipy, scikit-learn ✓
- gTTS (text-to-speech) ✓
- playsound (audio playback) ✓
