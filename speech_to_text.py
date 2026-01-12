"""
Speech to Text Module
--------------------
This module handles speech recognition using the microphone.
It converts spoken words into text using Google's Speech Recognition API.
"""

import speech_recognition as sr
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SpeechToText:
    """
    A class to handle speech-to-text conversion using microphone input.
    """
    
    def __init__(self):
        """Initialize the speech recognizer and microphone."""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise on initialization
        logger.info("Initializing microphone...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        logger.info("Microphone ready!")
    
    def listen(self, timeout=5, phrase_time_limit=10):
        """
        Listen to microphone input and convert speech to text.
        
        Args:
            timeout (int): Maximum time to wait for speech to start (seconds)
            phrase_time_limit (int): Maximum time for a phrase (seconds)
        
        Returns:
            str: Recognized text or None if recognition failed
        """
        try:
            logger.info("Listening...")
            
            with self.microphone as source:
                # Listen for audio input
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
            
            logger.info("Processing speech...")
            
            # Use Google Speech Recognition API to convert audio to text
            text = self.recognizer.recognize_google(audio)
            logger.info(f"Recognized: {text}")
            return text.lower()  # Return lowercase for easier processing
            
        except sr.WaitTimeoutError:
            logger.warning("No speech detected within timeout period")
            return None
            
        except sr.UnknownValueError:
            logger.warning("Could not understand the audio")
            return None
            
        except sr.RequestError as e:
            logger.error(f"API request error: {e}")
            return None
            
        except Exception as e:
            logger.error(f"Unexpected error in speech recognition: {e}")
            return None


def get_speech_input():
    """
    Convenience function to quickly get speech input.
    
    Returns:
        str: Recognized text or None
    """
    stt = SpeechToText()
    return stt.listen()


if __name__ == "__main__":
    # Test the module
    print("Speech to Text Module - Test Mode")
    print("Speak something...")
    
    stt = SpeechToText()
    result = stt.listen()
    
    if result:
        print(f"You said: {result}")
    else:
        print("Failed to recognize speech")
