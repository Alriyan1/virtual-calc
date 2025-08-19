# Virtual Calculator

A hand gesture-controlled virtual calculator that allows you to perform mathematical calculations using hand movements captured through your webcam.

## 🚀 Features

- **Hand Gesture Control**: Use your index finger to interact with virtual calculator buttons
- **Real-time Hand Tracking**: Powered by MediaPipe for accurate hand landmark detection
- **Virtual Calculator Interface**: Complete calculator with numbers 0-9, operators (+, -, *, /), decimal point, and equals
- **Visual Feedback**: Real-time display of calculations and button interactions
- **Camera Integration**: Uses your webcam for hand tracking

## 🛠️ Requirements

- Python 3.7+
- Webcam
- Good lighting conditions for hand detection

## 📦 Dependencies

Install the required packages using pip:

```bash
pip install opencv-python
pip install mediapipe
```

## 🚀 Installation

1. Clone or download this project
2. Navigate to the `virtualCalc` directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python main.py
   ```

## 🎮 How to Use

1. **Start the Application**: Run `main.py` to launch the virtual calculator
2. **Position Your Hand**: Hold your hand in front of the webcam with your palm facing the camera
3. **Navigate**: Move your index finger to hover over calculator buttons
4. **Click**: Bring your index finger close to your thumb (distance < 50 pixels) to "click" a button
5. **View Results**: Your equation and results are displayed in real-time above the calculator

### Controls

- **Mouse Movement**: Move your index finger to navigate
- **Click**: Bring index finger close to thumb to select buttons
- **Clear**: Press 'c' key to clear the current equation
- **Quit**: Press 'q' key to exit the application

## 🔧 Technical Details

### Architecture

- **`main.py`**: Main application file containing the calculator logic and UI
- **`handtrackmodule.py`**: Hand tracking module using MediaPipe for hand detection and landmark identification

### Key Components

- **Button Class**: Handles virtual button creation, drawing, and click detection
- **Hand Detector**: Processes webcam feed to detect hand landmarks
- **Distance Calculation**: Measures distance between index finger and thumb for click detection
- **Calculator Logic**: Processes mathematical operations and displays results

### Hand Landmarks Used

- **Landmark 8**: Index finger tip (used for navigation and clicking)
- **Landmark 12**: Middle finger tip (used for distance calculation with index finger)

## 🎯 How It Works

1. **Hand Detection**: MediaPipe detects hand landmarks in real-time
2. **Position Tracking**: Tracks the position of your index finger
3. **Button Interaction**: When your index finger is close to your thumb, it registers as a click
4. **Calculator Operations**: Processes mathematical operations and displays results
5. **Visual Feedback**: Shows the current equation and provides visual confirmation of button presses

## 🐛 Troubleshooting

### Common Issues

- **Hand Not Detected**: Ensure good lighting and your hand is clearly visible
- **Poor Tracking**: Keep your hand steady and avoid rapid movements
- **Button Not Responding**: Make sure your index finger and thumb are close enough (< 50 pixels)

### Performance Tips

- Use a well-lit environment
- Keep your hand steady and visible to the camera
- Avoid background clutter that might interfere with hand detection

## 🔮 Future Enhancements

- Support for more mathematical operations
- Customizable calculator layouts
- Multiple hand support
- Gesture-based shortcuts
- Mobile device compatibility

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues or have questions, please open an issue in the project repository.

---

**Note**: This application requires a webcam and works best with good lighting conditions. Make sure your hand is clearly visible to the camera for optimal performance.
