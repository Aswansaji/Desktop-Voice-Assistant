"""
AI Brain Module
--------------
This module serves as the intelligent decision-making center of the assistant.
It determines whether user input is a command or a conversational query,
and generates appropriate responses.
"""

import logging
import random
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AIBrain:
    """
    The AI Brain that processes user input and generates intelligent responses.
    It can handle greetings, questions, and general conversation.
    """
    
    def __init__(self):
        """Initialize the AI Brain with response templates."""
        
        # Greeting responses
        self.greetings = {
            'hello': [
                "Hello! How can I help you today?",
                "Hi there! What can I do for you?",
                "Hello! I'm here to assist you.",
            ],
            'hi': [
                "Hi! How can I assist you?",
                "Hey! What would you like to do?",
                "Hi there! Ready to help!",
            ],
            'hey': [
                "Hey! What's up?",
                "Hey there! How can I help?",
                "Hello! What can I do for you?",
            ],
            'good morning': [
                "Good morning! Hope you're having a great day!",
                "Good morning! How can I assist you today?",
            ],
            'good afternoon': [
                "Good afternoon! What can I do for you?",
                "Good afternoon! How can I help?",
            ],
            'good evening': [
                "Good evening! How can I assist you?",
                "Good evening! What would you like to do?",
            ],
        }
        
        # Identity responses
        self.identity_responses = {
            'who are you': "I am your voice assistant, designed to help you with various tasks and answer your questions.",
            'what is your name': "I am your AI voice assistant. You can call me Assistant.",
            'what can you do': "I can open applications, browse websites, answer questions, and have conversations with you. Try saying 'open chrome', 'open youtube', or ask me anything!",
        }
        
        # Time-related responses
        self.time_keywords = ['time', 'what time', 'current time']
        self.date_keywords = ['date', 'what date', 'today', 'what day']
        
        # Farewell responses
        self.farewells = {
            'bye': "Goodbye! Have a great day!",
            'goodbye': "Goodbye! Take care!",
            'see you': "See you later! Have a nice day!",
            'exit': "Exiting. Goodbye!",
            'quit': "Goodbye! Come back soon!",
        }
    
    def process_input(self, text):
        """
        Process user input and generate an appropriate response.
        
        Args:
            text (str): The user's input text
        
        Returns:
            str: The AI's response
        """
        if not text:
            return "I didn't catch that. Could you please repeat?"
        
        text = text.lower().strip()
        logger.info(f"AI Brain processing: {text}")
        
        # Check for greetings
        for greeting, responses in self.greetings.items():
            if greeting in text:
                return random.choice(responses)
        
        # Check for identity questions
        for question, response in self.identity_responses.items():
            if question in text:
                return response
        
        # Check for time queries
        if any(keyword in text for keyword in self.time_keywords):
            return self.get_current_time()
        
        # Check for date queries
        if any(keyword in text for keyword in self.date_keywords):
            return self.get_current_date()
        
        # Check for farewells
        for farewell, response in self.farewells.items():
            if farewell in text:
                return response
        
        # Check for how are you
        if 'how are you' in text or 'how r you' in text:
            return "I'm doing great! Thank you for asking. How can I help you today?"
        
        # Check for thank you
        if 'thank you' in text or 'thanks' in text:
            return "You're welcome! Happy to help!"
        
        # General conversational response for unrecognized input
        return self.generate_general_response(text)
    
    def get_current_time(self):
        """
        Get the current time.
        
        Returns:
            str: Current time as a string
        """
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"
    
    def get_current_date(self):
        """
        Get the current date.
        
        Returns:
            str: Current date as a string
        """
        current_date = datetime.now().strftime("%B %d, %Y")
        day_name = datetime.now().strftime("%A")
        return f"Today is {day_name}, {current_date}"
    
    def generate_general_response(self, text):
        """
        Generate a general response for unrecognized input.
        
        Args:
            text (str): The user's input text
        
        Returns:
            str: A general response
        """
        responses = [
            "I'm not sure how to respond to that. Could you try asking something else?",
            "That's interesting! Is there something specific I can help you with?",
            "I understand. How can I assist you further?",
            "I'm still learning! Could you rephrase that or try a different question?",
            "Hmm, I'm not sure about that. You can ask me to open applications, tell you the time, or answer simple questions.",
        ]
        return random.choice(responses)
    
    def is_exit_command(self, text):
        """
        Check if the input is an exit command.
        
        Args:
            text (str): The user's input text
        
        Returns:
            bool: True if it's an exit command, False otherwise
        """
        if not text:
            return False
        
        text = text.lower().strip()
        exit_keywords = ['exit', 'quit', 'stop', 'bye', 'goodbye']
        
        return any(keyword in text for keyword in exit_keywords)


if __name__ == "__main__":
    # Test the module
    print("AI Brain Module - Test Mode")
    
    brain = AIBrain()
    
    # Test various inputs
    test_inputs = [
        "hello",
        "what time is it",
        "what is the date today",
        "who are you",
        "how are you",
        "open chrome",  # This should be handled as general response
        "thank you",
        "something random",
    ]
    
    for test_input in test_inputs:
        response = brain.process_input(test_input)
        print(f"\nInput: {test_input}")
        print(f"Response: {response}")
    
    print("\nTest completed!")
