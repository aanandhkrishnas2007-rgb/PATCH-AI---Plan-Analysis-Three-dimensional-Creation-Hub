# PATCH AI
### Plan Analysis & Three-Dimensional Creation Hub

TO EXPERIENCE THE PATCH AI USE THIS LINK : https://patch-ai-plan-analysis-three-dimens.vercel.app

PATCH AI is an AI-powered web application that converts 2D architectural floor plans into interactive 3D house models. It uses Computer Vision and image processing techniques to identify walls, rooms, doors, windows, and dimensions from uploaded blueprints.

The project is developed as a final-year college project for architectural visualization and 3D model generation.

## Features

- **Blueprint Upload:** Upload floor plans in PNG, JPG, JPEG, and PDF formats.
- **Image Processing:** Analyze blueprints using OpenCV and NumPy.
- **Wall Detection:** Identify interior and exterior walls.
- **Room Detection:** Extract room boundaries and calculate approximate areas.
- **OCR Recognition:** Detect room names and dimension labels from blueprints.
- **Scale Calibration:** Automatically estimate or manually set blueprint scale.
- **2D Floor Plan Editor:** View and edit detected structural elements.
- **3D Model Generation:** Convert 2D floor plans into interactive 3D house models.
- **3D Furniture:** Add furniture such as beds, sofas, tables, and chairs.
- **3D Measurements:** Measure distances between points in the 3D model.
- **Camera Controls:** Orbit, top, front, side, and first-person views.
- **Export Options:** Export models in GLTF, GLB, OBJ, STL, and JSON formats.
- **Demo Mode:** Explore the application using sample floor plans.
- **User Accounts:** Register, log in, and manage saved projects.
- **Undo and Redo:** Reverse or restore editing actions.

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, Flask |
| Computer Vision | OpenCV, NumPy |
| OCR | PyTesseract |
| Image Processing | Pillow |
| Frontend | HTML, CSS, JavaScript |
| 3D Visualization | Three.js, WebGL |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |

## Project Structure

```text
PATCH-AI/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── models.py
│   ├── routes/
│   ├── ai/
│   │   ├── preprocessor.py
│   │   ├── wall_detector.py
│   │   ├── room_detector.py
│   │   ├── feature_detector.py
│   │   ├── ocr_engine.py
│   │   └── pipeline.py
│   └── samples/
│
├── frontend/
│   └── templates/
│       └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│
├── uploads/
├── database/
├── venv/
├── requirements.txt
├── app.py
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Visual Studio Code
- PowerShell or CMD

### 1. Open the Project

Open the
