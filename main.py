"""
Voice AI Assistant - Main Controller
====================================
Windows-based, fully local desktop voice assistant.

Features:
- Speech-to-Text input
- Rule-based + conversational responses
- System command execution
- Reliable Text-to-Speech output

Author: Aswan
"""

import sys
import logging
from speech_to_text import SpeechToText
from text_to_speech import TextToSpeech
from command_processor import CommandProcessor
from ai_brain import AIBrain


# ---------------- LOGGING CONFIGURATION ---------------- #
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("VoiceAssistant")


# ---------------- MAIN VOICE ASSISTANT CLASS ---------------- #
class VoiceAssistant:
    """
    Central controller that connects STT, AI logic, commands, and TTS.
    """

    def __init__(self):
        logger.info("Initializing Voice AI Assistant...")

        try:
            self.stt = SpeechToText()
            self.tts = TextToSpeech()
            self.command_processor = CommandProcessor()
            self.ai_brain = AIBrain()

            logger.info("All modules initialized successfully")

            welcome_message = (
                "Hello Aswan! I am your JARVIS. "
                "How can I help you today?"
            )

            print("\n" + "=" * 60)
            print(welcome_message)
            print("=" * 60 + "\n")

            self.tts.speak(welcome_message)

        except Exception as e:
            logger.error(f"Initialization failed: {e}")
            print("Initialization error. Exiting.")
            sys.exit(1)

    def process_input(self, user_text):
        """
        Decide how to handle user input and generate response.
        """

        if not user_text:
            return "I did not hear anything. Please try again."

        logger.info(f"User said: {user_text}")

        # Exit commands
        if self.ai_brain.is_exit_command(user_text):
            return "__EXIT__"

        # System commands
        if self.command_processor.is_command(user_text):
            success, message = self.command_processor.process_command(user_text)
            return message if success else "I could not execute that command."

        # Conversational AI
        return self.ai_brain.process_input(user_text)

    def run(self):
        """
        Continuous listen → process → respond loop.
        """

        print("Assistant is running. Say 'exit' or 'quit' to stop.\n")

        try:
            while True:
                print("Listening...")
                user_text = self.stt.listen()

                if not user_text:
                    continue

                print(f"You: {user_text}")

                response = self.process_input(user_text)

                # Handle exit command
                if response == "__EXIT__":
                    goodbye = "Goodbye Aswan! Have a great day."
                    print(f"Assistant: {goodbye}")
                    self.tts.speak(goodbye)
                    break

                # Normal response
                print(f"Assistant: {response}\n")
                self.tts.speak(response)

        except KeyboardInterrupt:
            print("\nAssistant stopped by user.")
            self.tts.speak("Assistant stopped. Goodbye.")

        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            print("An unexpected error occurred.")
            self.tts.speak("An error occurred. Shutting down.")

        finally:
            print("\n" + "=" * 60)
            print("Voice AI Assistant terminated.")
            print("=" * 60)


# ---------------- ENTRY POINT ---------------- #
def main():
    print("\n" + "=" * 60)
    print("VOICE AI ASSISTANT")
    print("=" * 60 + "\n")

    assistant = VoiceAssistant()
    assistant.run()


if __name__ == "__main__":
    main()
