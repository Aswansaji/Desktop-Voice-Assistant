import pyttsx3
import logging
import threading
import time

logger = logging.getLogger(__name__)


class TextToSpeech:
    """
    Thread-safe, blocking TTS for Windows desktop AI.
    Recreates engine for each call to avoid state issues.
    """

    def __init__(self):
        self._lock = threading.Lock()
        self.rate = 165
        self.volume = 1.0
        self.voice_index = 1  # 0=male, 1=female on Windows
        logger.info("TTS engine ready")

    def speak(self, text):
        if not text:
            return

        logger.info(f"[TTS] Starting speech: '{text[:50]}...'")
        
        with self._lock:
            try:
                # Create fresh engine for each speech to avoid stuck state
                logger.debug(f"[TTS] Creating fresh SAPI5 engine")
                engine = pyttsx3.init("sapi5")
                
                # Configure engine
                voices = engine.getProperty("voices")
                if voices and len(voices) > self.voice_index:
                    engine.setProperty("voice", voices[self.voice_index].id)
                elif voices:
                    engine.setProperty("voice", voices[0].id)
                
                engine.setProperty("rate", self.rate)
                engine.setProperty("volume", self.volume)
                
                logger.debug(f"[TTS] Engine configured, calling say() and runAndWait()")
                
                # Speak
                engine.say(text)
                engine.runAndWait()
                
                # Cleanup
                try:
                    engine.stop()
                    del engine
                except:
                    pass
                
                logger.info(f"[TTS] ✓ Speech completed: '{text[:50]}...'")
                
                time.sleep(0.1)  # Small buffer
                
            except Exception as e:
                logger.error(f"[TTS] ERROR during speech: {e}")
                raise
