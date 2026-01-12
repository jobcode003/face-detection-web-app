## Face Detection Web Application

**Overview**
This project is a web-based application that detects human faces in images or live camera input using computer vision techniques. The application demonstrates an end-to-end pipeline that combines computer vision, machine learning models, and web deployment.
The primary goal is to showcase practical face detection rather than face recognition or identity classification.

## Problem Statement

Detecting human faces accurately is a foundational task in computer vision with applications in security, surveillance, human–computer interaction, and image preprocessing pipelines.
This project focuses on:
- Locating faces in images or video streams
- Drawing bounding boxes around detected faces
- Providing real-time or near–real-time feedback through a web interface

## Features
- Face detection from uploaded images
- Real-time face detection via webcam
- Bounding boxes drawn around detected faces
- Simple web interface for user interaction

**Technology Stack**
1. Programming Language: Python
2. Computer Vision: OpenCV
3. Model: YOLO(v8)
4. Web Framework: Django
5. Frontend: HTML, CSS,JS

## Approach
- Accept image input from the user via a web form or camera
- Apply the face detection model to locate faces
- Draw bounding boxes around detected faces
- Display the processed image back to the user

## Results
- Faces are successfully detected under good lighting conditions
- Performance is fast enough for basic real-time usage
- Detection accuracy decreases with:
    1. Poor lighting
    2. Extreme face angles
    3. Occlusions (masks, hands, sunglasses)

# Limitations
- Does not identify or recognize individuals
- Sensitive to lighting and camera quality
- Pretrained models may fail on non-frontal faces
- No deep learning–based detector (e.g., MTCNN, RetinaFace)

# How to run the system
- `git clone https://github.com/jobcode003/face-detection-web-app.git`
- `cd face-detection-web-app`
# instal the dependencies
 `pip install -r requirements.txt`
# run the webserver
 `python manage.py runserver`

