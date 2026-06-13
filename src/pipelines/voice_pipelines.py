  # Import VoiceEncoder for generating voice embeddings
# Import preprocess_wav for cleaning and preparing audio files
from resemblyzer import VoiceEncoder, preprocess_wav

# NumPy is used for numerical operations and array handling
import numpy as np

# Used for reading and processing audio files
import io

# Librosa is used for audio loading, resampling,
# feature extraction, and preprocessing
import librosa

# Streamlit is used for building the web interface
import streamlit as st

@st.cache_resource
def load_voice_encoder():
    """
    Load the Resemblyzer VoiceEncoder model once
    and cache it for reuse.
    """
    
    return VoiceEncoder()


def get_voice_embedding(audio_bytes):
    """
    Convert uploaded audio into a voice embedding.

    Parameters:
        audio_bytes (bytes): Audio file content.

    Returns:
        numpy.ndarray: Voice embedding vector.
        None: If an error occurs.
    """

    try:
        # Load cached voice encoder model
        encoder = load_voice_encoder()

        # Load audio from bytes
        # sr=16000 resamples audio to 16 kHz,
        # which is the expected sampling rate
        audio, sr = librosa.load(
            io.BytesIO(audio_bytes),
            sr=16000
        )

        # Preprocess audio
        # Removes silence and prepares audio
        # for voice recognition
        wav = preprocess_wav(audio)

        # Generate voice embedding
        # A numerical representation of the voice
        embedding = encoder.embed_utterance(wav)

        # Return the voice embedding
        return embedding.tolist()

    except Exception as e:

        # Display error message in Streamlit
        st.error('Voice recog error')

        return None
    
def identify_speaker(new_embedding, candidates_dict, threshold=0.65):
    """
    Identify the speaker by comparing a new voice embedding
    with stored voice embeddings.

    Parameters:
        new_embedding (list or np.ndarray):
            Voice embedding generated from the uploaded audio.

        candidates_dict (dict):
            Dictionary containing stored embeddings.
            Example:
            {
                101: [0.12, -0.45, ...],
                102: [0.23, -0.18, ...]
            }

        threshold (float):
            Minimum similarity score required to accept a match.

    Returns:
        tuple:
        (student_id, similarity_score)
    """

    # If no embedding was generated or
    # no candidate embeddings exist
    if new_embedding is None or not candidates_dict:
        return None, 0.0

    # Store the best matching student ID
    best_sid = None

    # Store the highest similarity score found
    best_score = -1.0

    # Compare the new embedding with each stored embedding
    for sid, stored_embedding in candidates_dict.items():

        # Calculate cosine similarity
        # Higher value = more similar voices
        similarity = np.dot(
            new_embedding,
            stored_embedding
        )

        # Keep track of the best match
        if similarity > best_score:
            best_score = similarity
            best_sid = sid

    # If similarity is above threshold,
    # accept the match
    if best_score >= threshold:
        return best_sid, best_score

    # Otherwise, no valid speaker found
    return None, best_score

def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):

    try:

        # Load cached Resemblyzer voice encoder model
        encoder = load_voice_encoder()

        # Load audio from bytes and resample to 16 kHz
        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)

        # Split audio into non-silent speech segments
        segments = librosa.effects.split(audio, top_db=30)

        # Store identified students and their best scores
        identified_results = {}

        # Process each speech segment separately
        for start, end in segments:

            # Skip segments shorter than 0.5 seconds
            if (end - start) < sr * 0.5:
                continue

            # Extract the current speech segment
            segment_audio = audio[start:end]

            # Preprocess audio (remove silence, normalize, etc.)
            wav = preprocess_wav(segment_audio)

            # Generate voice embedding for this segment
            embedding = encoder.embed_utterance(wav)

            # Identify the speaker
            sid, score = identify_speaker(
                embedding,
                candidates_dict,
                threshold
            )

            # If a valid speaker is detected
            if sid:

                # Store the highest similarity score
                # for each detected student
                if sid not in identified_results or score > identified_results[sid]:
                    identified_results[sid] = score

        # Return all detected students
        return identified_results

    except Exception as e:

        # Display error in Streamlit
        st.error('Bulk process error')

        return {}