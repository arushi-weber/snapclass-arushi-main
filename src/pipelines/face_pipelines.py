# used for computer vision
import dlib
import numpy as np
from src.database.db import get_all_students

# convert into embedding layers -> Face FingerPrint
import face_recognition_models

#SVM -> used as a classifier
from sklearn.svm import SVC
import streamlit as st

@st.cache_resource
def load_dlib_models():
    """
    Load Dlib models once and cache them.
    Streamlit will reuse these models on reruns,
    improving performance.
    """

    # Face detector using HOG + Linear SVM
    detector = dlib.get_frontal_face_detector()

    # Facial landmark predictor
    # Detects key points such as eyes, nose, mouth, and jawline
    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    # Face recognition model
    # Generates a 128-dimensional face embedding
    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    # Return all loaded models
    return detector, sp, facerec

def get_face_embeddings(image_np):
    """
    Detect faces in an image and generate
    128-dimensional face embeddings for each face.

    Parameters:
        image_np (numpy.ndarray): Input image as a NumPy array.

    Returns:
        list: A list of face embeddings (128-D vectors).
    """

    # Load Dlib models:
    # detector -> face detector (HOG + SVM)
    # sp       -> facial landmark predictor
    # facerec  -> face recognition model
    detector, sp, facerec = load_dlib_models()

    # Detect faces in the image
    # Second argument (1) upsamples the image once
    # to help detect smaller faces
    faces = detector(image_np, 1)

    # Store embeddings for all detected faces
    encodings = []

    # Process each detected face
    for face in faces:

        # Detect facial landmarks
        # (eyes, nose, mouth, jawline, etc.)
        shape = sp(image_np, face)

        # Generate a 128-dimensional face embedding
        face_descriptor = facerec.compute_face_descriptor(
            image_np,
            shape,
            1
        )

        # Convert Dlib vector to NumPy array
        encodings.append(np.array(face_descriptor))

    # Return all face embeddings
    return encodings

@st.cache_resource
def get_trained_model():
    
    X = []
    y = []

    # Fetch all students from the database
    student_db = get_all_students()

    # If no students are found, return None
    if not student_db:
        return None

    # Extract face embeddings and student IDs
    for student in student_db:
        embedding = student.get('face_embedding')

        if embedding:
            # Add embedding to feature matrix
            X.append(np.array(embedding))

            # Add corresponding student ID as label
            y.append(student.get('student_id'))

    # If no embeddings are available, return None
    if len(y) == 0:
        return None

    # Create SVM classifier
    # kernel='linear'      -> Linear decision boundary
    # probability=True    -> Enable probability scores
    # class_weight='balanced' -> Handle class imbalance
    clf = SVC(
        kernel='linear',
        probability=True,
        class_weight='balanced'
    )

    try:
        # Train the SVM model
        clf.fit(X, y)

    except ValueError:
        pass

    return {"clf":clf,"X":X,"y":y}

def train_classifier():
    # Clear the cached resources so the model is retrained
    # using the latest student data from the database
    st.cache_resource.clear()

    # Train and get the SVM classifier
    model_data = get_trained_model()

    # Return True if the model was successfully created,
    # otherwise return False
    return bool(model_data)

def predict_attendance(class_image_np):

    # Generate face embeddings for all faces detected
    # in the classroom image
    encodings = get_face_embeddings(class_image_np)

    # Dictionary to store detected students
    detected_student = {}

    # Load the trained SVM model and training data
    model_data = get_trained_model()

    # If no trained model exists,
    # return empty results
    if not model_data:
        return detected_student, [], len(encodings)

    # Extract classifier and training data
    clf = model_data['clf']
    X_train = model_data['X']
    y_train = model_data['y']

    # Get unique student IDs
    all_students = sorted(list(set(y_train)))

    # Process each detected face embedding
    for encoding in encodings:

        # If there are multiple students in the model,
        # use SVM to predict the student ID
        if len(all_students) >= 2:
            predicted_id = int(clf.predict([encoding])[0])

        # If only one student exists,
        # directly assign that student's ID
        else:
            predicted_id = int(all_students[0])

        # Get the stored embedding of the predicted student
        student_embedding = X_train[y_train.index(predicted_id)]

        # Calculate Euclidean distance between
        # detected face embedding and stored embedding
        best_match_score = np.linalg.norm(
            student_embedding - encoding
        )

        print("Predicted Student ID:", predicted_id)
        print("Face Distance:", best_match_score)

        # Maximum allowed distance
        # Lower distance = more similar faces
        resemblance_threshold = 0.45

        # If distance is within threshold,
        # mark student as detected
        if best_match_score <= resemblance_threshold:
            detected_student[predicted_id] = True

    # Return:
    # 1. Detected students
    # 2. All registered students
    # 3. Number of faces detected
    return detected_student, all_students, len(encodings)