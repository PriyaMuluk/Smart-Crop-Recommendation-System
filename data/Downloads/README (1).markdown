# Face Recognition Attendance System

## Overview
The Face Recognition Attendance System is a Python-based application that automates attendance tracking using face recognition technology. It captures faces via a webcam, recognizes registered students using the LBPH Face Recognizer, and logs attendance in CSV files. The system includes modules for student registration, model training, face detection, and attendance management, with a user-friendly GUI for interaction.

## Features
- **Face Detection**: Uses OpenCV’s Haar Cascade (`haarcascade_frontalface_default.xml`) for accurate face detection.
- **Face Recognition**: Employs the LBPH Face Recognizer for identifying registered students.
- **Student Registration**: Captures student face images and stores them for training.
- **Attendance Logging**: Automatically logs attendance with timestamps in `attendance.csv` or `new attendance.csv`.
- **Login System**: Provides basic authentication for secure access (via `login.py`).
- **GUI Support**: Includes a graphical interface (likely Tkinter) for user interaction.
- **Modular Design**: Organized scripts (`register.py`, `train.py`, `attendance.py`) for easy extension.

## Tech Stack
- **Python**: 3.12
- **OpenCV**: For face detection and recognition (`opencv-python`)
- **NumPy**: For numerical operations
- **Pandas**: For handling attendance data in CSV files
- **Tkinter**: For GUI (assumed based on project context; update if different)
- **Haarcascade & LBPH**: For face detection and recognition

## Prerequisites
To run this project, you need:
- Python 3.12 or higher
- A webcam for capturing face images
- Dependencies listed in `requirements.txt` (install them using pip)

## Installation
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/PriyaMuluk/face_recognition_system.git
   cd face_recognition_system
   ```

2. **Set Up a Virtual Environment** (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate     # On Windows
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   The `requirements.txt` includes:
   - `opencv-python`
   - `numpy`
   - `pandas`
   - `Pillow` (for image handling in Tkinter, if used)

4. **Prepare the Data Directory**:
   - Create a `data/` directory in the project root to store face images for training (e.g., `data/student_name/image.jpg`).
   - Note: The `data/` directory is excluded from Git due to potential size and sensitivity. You must provide your own face images for training.

5. **Ensure Haar Cascade File**:
   - The `haarcascade_frontalface_default.xml` is included for face detection. If missing, download it from the [OpenCV GitHub repository](https://github.com/opencv/opencv/tree/master/data/haarcascades).

## Usage
1. **Register a Student**:
   - Run `register.py` to capture student face images and store details:
     ```bash
     python register.py
     ```
   - Follow prompts to enter student details (e.g., name, roll number) and capture face images via webcam. Images are saved in the `data/` directory.

2. **Train the Model**:
   - Run `train.py` to train the LBPH Face Recognizer using images in `data/`:
     ```bash
     python train.py
     ```
   - This generates `classifier.xml` (excluded from Git). Ensure sufficient images in `data/` for accurate training.

3. **Take Attendance**:
   - Run `attendance.py` to detect and recognize faces, logging attendance in `attendance.csv`:
     ```bash
     python attendance.py
     ```
   - Alternatively, run `main.py` to start the full application with GUI:
     ```bash
     python main.py
     ```

4. **View Attendance**:
   - Check `attendance.csv` or `new attendance.csv` for attendance records in the format:
     ```
     Name,RollNo,Date,Time
     Priya,101,2025-09-12,10:15:23
     John,102,2025-09-12,10:16:45
     ```
   - Note: These files are excluded from Git and generated during runtime.

5. **Demo Mode** (Optional):
   - Run `demo.py` for testing or demonstration purposes:
     ```bash
     python demo.py
     ```

## Project Structure
```
face_recognition_system/
├── attendance.py                  # Handles attendance logging
├── face_recognition.py            # Core face recognition logic
├── login.py                       # User authentication
├── main.py                        # Main application entry point
├── register.py                    # Student registration with face capture
├── student.py                     # Student information management
├── train.py                       # Model training script
├── demo.py                        # Demo or testing script
├── haarcascade_frontalface_default.xml  # Face detection cascade
├── classifier.xml                 # Trained LBPH model (excluded in .gitignore)
├── attendance.csv                 # Attendance log (excluded in .gitignore)
├── new attendance.csv             # Additional attendance log (excluded in .gitignore)
├── data/                          # Training face images (excluded in .gitignore)
├── images/                        # UI assets and sample images (some excluded in .gitignore)
│   ├── Dp.jpg
│   ├── class.jpg
│   ├── face1.jpg
│   ├── register.jpg
│   ├── studentinfo.jpg
│   ├── kavitaadhar.pdf            # Excluded in .gitignore
│   ├── kavitasign1.jpg            # Excluded in .gitignore
│   └── ... (other files)
└── requirements.txt               # Python dependencies
```

## Notes
- **Excluded Files**:
  - The `data/` directory, `attendance.csv`, `new attendance.csv`, and `classifier.xml` are excluded in `.gitignore` due to their size, sensitivity, or runtime generation.
  - Sensitive files in `images/` (e.g., `kavitaadhar.pdf`, `kavitasign1.jpg`) are excluded to avoid uploading personal data. Only essential UI images (e.g., `register.jpg`, `studentinfo.jpg`) are included.
  - Provide your own face images in `data/` and let `classifier.xml` and CSV files generate during use.
- **Model Training**: Ensure sufficient face images (e.g., 10-20 per student) in `data/` for accurate recognition. Follow the format expected by `train.py`.
- **Dependencies**: Update `requirements.txt` if you add new libraries:
  ```bash
  pip freeze > requirements.txt
  ```
- **GUI**: The project assumes Tkinter for GUI based on image files like `register.jpg`. Update this section if a different framework (e.g., PyQt) is used.

## Future Enhancements
- Integrate a database (e.g., SQLite, MySQL) for storing attendance records.
- Develop a web dashboard using Flask or Django for remote access.
- Implement notifications (e.g., SMS, email) for attendance updates.
- Replace Haar Cascade with deep learning-based detectors (e.g., DNN, MTCNN).
- Enhance the GUI with modern frameworks like PyQt or Kivy.

## Contributing
Contributions are welcome! Please:
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature-name`).
3. Commit your changes (`git commit -m 'Add feature'`).
4. Push to the branch (`git push origin feature-name`).
5. Open a pull request.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author
**Priya Dhanaji Muluk**  
M.Sc. Computer Science  
GitHub: [PriyaMuluk](https://github.com/PriyaMuluk)

## Contact
For questions or support, contact [Priya Muluk](https://github.com/PriyaMuluk) or open an issue on GitHub.