"""
Command Processor Module
------------------------
This module handles system commands and application launching.
It can open applications, websites, and execute system commands safely.
"""

import os
import subprocess
import logging
import psutil
import winreg
from typing import Tuple

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CommandProcessor:
    """
    A class to process and execute system commands safely on Windows.
    Can open and close any application on the system.
    """
    
    def __init__(self):
        """Initialize the command processor with supported commands."""
        # Common application paths on Windows
        self.common_apps = {
            'chrome': [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            ],
            'notepad': ['notepad.exe'],
            'calculator': ['calc.exe'],
            'paint': ['mspaint.exe'],
            'word': [
                r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE",
            ],
            'excel': [
                r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\EXCEL.EXE",
            ],
            'powerpoint': [
                r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\POWERPNT.EXE",
            ],
            'edge': [
                r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            ],
            'firefox': [
                r"C:\Program Files\Mozilla Firefox\firefox.exe",
                r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe",
            ],
            'vscode': [
                r"C:\Users\{}\AppData\Local\Programs\Microsoft VS Code\Code.exe",
                r"C:\Program Files\Microsoft VS Code\Code.exe",
            ],
            'spotify': [
                r"C:\Users\{}\AppData\Roaming\Spotify\Spotify.exe",
            ],
        }
        
        # Process name mappings for closing apps
        self.process_names = {
            'chrome': 'chrome.exe',
            'browser': 'chrome.exe',
            'notepad': 'notepad.exe',
            'calculator': 'CalculatorApp.exe',
            'paint': 'mspaint.exe',
            'word': 'WINWORD.EXE',
            'excel': 'EXCEL.EXE',
            'powerpoint': 'POWERPNT.EXE',
            'edge': 'msedge.exe',
            'firefox': 'firefox.exe',
            'vscode': 'Code.exe',
            'spotify': 'Spotify.exe',
        }
    
    def process_command(self, text):
        """
        Process the input text and execute the appropriate command.
        
        Args:
            text (str): The user's command text
        
        Returns:
            tuple: (success: bool, message: str)
        """
        if not text:
            return False, "No command provided"
        
        text = text.lower().strip()
        
        # Check for search commands
        if 'search' in text:
            query = self._extract_search_query(text)
            if query:
                return self.search_in_chrome(query)
            return False, "Please specify what you want to search"
        
        # Check for close/kill commands
        if 'close' in text or 'kill' in text or 'stop' in text:
            app_name = self._extract_app_name(text)
            if app_name:
                return self.close_application(app_name)
            return False, "Please specify which application to close"
        
        # Check for open commands
        if 'open' in text or 'launch' in text or 'start' in text:
            app_name = self._extract_app_name(text)
            if app_name:
                return self.open_application(app_name)
            return False, "Please specify which application to open"
        
        # Check for website commands
        if 'youtube' in text:
            return self.open_youtube()
        if 'google' in text:
            return self.open_google()
        
        # Check for system commands
        if 'shutdown' in text:
            return self.shutdown_system()
        if 'restart' in text:
            return self.restart_system()
        if 'sleep' in text:
            return self.sleep_system()
        
        return False, "Unknown command"
    
    def _extract_app_name(self, text):
        """Extract application name from command text."""
        text = text.lower()
        
        # Remove command words
        for word in ['open', 'close', 'launch', 'start', 'kill', 'stop', 'the', 'application', 'app']:
            text = text.replace(word, '')
        
        text = text.strip()
        
        # Check if it matches any known app
        for app in self.common_apps.keys():
            if app in text:
                return app
        
        # Return the cleaned text as app name
        return text if text else None
    
    def _extract_search_query(self, text):
        """Extract search query from command text.
        
        Examples:
        - "search python tutorial" → "python tutorial"
        - "search for machine learning" → "machine learning"
        - "google machine learning" → "machine learning"
        """
        text = text.lower().strip()
        
        # Remove search keywords
        for word in ['search', 'search for', 'search in chrome', 'google', 'find', 'look for']:
            text = text.replace(word, '', 1)
        
        # Remove 'in chrome' if present
        text = text.replace('in chrome', '')
        
        text = text.strip()
        return text if text else None
    
    def search_in_chrome(self, query):
        """
        Search for a query in Chrome using Google.
        
        Args:
            query (str): Search query
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            if not query:
                return False, "No search query provided"
            
            logger.info(f"Searching for: {query}")
            
            # URL encode the query
            import urllib.parse
            encoded_query = urllib.parse.quote(query)
            
            # Create Google search URL
            search_url = f"https://www.google.com/search?q={encoded_query}"
            
            # Open in default browser
            import webbrowser
            webbrowser.open(search_url)
            
            return True, f"Searching for {query} in Chrome"
            
        except Exception as e:
            logger.error(f"Failed to search: {e}")
            return False, f"Could not search for {query}"
    
    def open_application(self, app_name):
        """
        Open any application by name.
        
        Args:
            app_name (str): Name of the application
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            app_name = app_name.lower().strip()
            logger.info(f"Attempting to open: {app_name}")
            
            # Check if it's in our common apps list
            if app_name in self.common_apps:
                paths = self.common_apps[app_name]
                username = os.getenv('USERNAME')
                
                for path in paths:
                    # Replace username placeholder if exists
                    path = path.replace('{}', username)
                    
                    if os.path.exists(path):
                        subprocess.Popen([path])
                        logger.info(f"Opened: {path}")
                        return True, f"Opening {app_name}"
            
            # Try to open as executable name
            try:
                subprocess.Popen([f"{app_name}.exe"])
                return True, f"Opening {app_name}"
            except:
                pass
            
            # Try searching in Program Files
            program_files = [
                r"C:\Program Files",
                r"C:\Program Files (x86)",
                os.path.expanduser(r"~\AppData\Local\Programs"),
            ]
            
            for base_path in program_files:
                if os.path.exists(base_path):
                    for root, dirs, files in os.walk(base_path):
                        for file in files:
                            if app_name.lower() in file.lower() and file.endswith('.exe'):
                                full_path = os.path.join(root, file)
                                subprocess.Popen([full_path])
                                logger.info(f"Found and opened: {full_path}")
                                return True, f"Opening {app_name}"
            
            # Try using start command (opens via file association)
            os.system(f'start {app_name}')
            return True, f"Attempting to open {app_name}"
            
        except Exception as e:
            logger.error(f"Failed to open {app_name}: {e}")
            return False, f"Could not open {app_name}"
    
    def close_application(self, app_name):
        """
        Close a running application by name.
        
        Args:
            app_name (str): Name of the application
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            app_name = app_name.lower().strip()
            logger.info(f"Attempting to close: {app_name}")
            
            # Get the process name
            process_name = self.process_names.get(app_name, f"{app_name}.exe")
            
            # Check if process is running
            found = False
            for proc in psutil.process_iter(['name']):
                try:
                    if proc.info['name'].lower() == process_name.lower():
                        found = True
                        proc.terminate()
                        logger.info(f"Terminated: {proc.info['name']}")
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            if found:
                return True, f"Closing {app_name}"
            
            # Try using taskkill as fallback
            result = subprocess.run(
                ['taskkill', '/F', '/IM', process_name],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                return True, f"Closed {app_name}"
            else:
                return False, f"{app_name} is not running"
            
        except Exception as e:
            logger.error(f"Failed to close {app_name}: {e}")
            return False, f"Could not close {app_name}"
        
        text = text.lower().strip()
        
        # Check for each command keyword
        for keyword, handler in self.commands.items():
            if keyword in text:
                logger.info(f"Executing command: {keyword}")
                return handler()
        
        # No matching command found
        return False, "Unknown command"
    
    def open_chrome(self):
        """
        Open Google Chrome browser.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            # Common Chrome installation paths
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
            ]
            
            for path in chrome_paths:
                if os.path.exists(path):
                    subprocess.Popen([path])
                    return True, "Opening Google Chrome"
            
            # If Chrome is not found, try opening default browser
            os.system("start chrome")
            return True, "Opening browser"
            
        except Exception as e:
            logger.error(f"Failed to open Chrome: {e}")
            return False, "Failed to open Chrome"
    
    def open_youtube(self):
        """
        Open YouTube in the default browser.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            os.system("start https://www.youtube.com")
            return True, "Opening YouTube"
        except Exception as e:
            logger.error(f"Failed to open YouTube: {e}")
            return False, "Failed to open YouTube"
    
    def open_google(self):
        """
        Open Google in the default browser.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            os.system("start https://www.google.com")
            return True, "Opening Google"
        except Exception as e:
            logger.error(f"Failed to open Google: {e}")
            return False, "Failed to open Google"
    
    def open_notepad(self):
        """
        Open Windows Notepad.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            subprocess.Popen(['notepad.exe'])
            return True, "Opening Notepad"
        except Exception as e:
            logger.error(f"Failed to open Notepad: {e}")
            return False, "Failed to open Notepad"
    
    def open_calculator(self):
        """
        Open Windows Calculator.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            subprocess.Popen(['calc.exe'])
            return True, "Opening Calculator"
        except Exception as e:
            logger.error(f"Failed to open Calculator: {e}")
            return False, "Failed to open Calculator"
    
    def shutdown_system(self):
        """
        Initiate system shutdown with a warning.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            logger.warning("System shutdown initiated")
            # Shutdown in 60 seconds with a warning message
            os.system("shutdown /s /t 60 /c \"Shutdown initiated by voice assistant. Cancel with 'shutdown /a'\"")
            return True, "System will shutdown in 60 seconds. To cancel, say 'cancel shutdown'"
        except Exception as e:
            logger.error(f"Failed to initiate shutdown: {e}")
            return False, "Failed to initiate shutdown"
    
    def restart_system(self):
        """
        Initiate system restart with a warning.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            logger.warning("System restart initiated")
            # Restart in 60 seconds with a warning message
            os.system("shutdown /r /t 60 /c \"Restart initiated by voice assistant. Cancel with 'shutdown /a'\"")
            return True, "System will restart in 60 seconds. To cancel, say 'cancel restart'"
        except Exception as e:
            logger.error(f"Failed to initiate restart: {e}")
            return False, "Failed to initiate restart"
    
    def sleep_system(self):
        """
        Put the system to sleep mode.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            logger.info("Putting system to sleep")
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            return True, "Putting system to sleep"
        except Exception as e:
            logger.error(f"Failed to put system to sleep: {e}")
            return False, "Failed to put system to sleep"
    
    def cancel_shutdown(self):
        """
        Cancel a pending shutdown or restart.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            os.system("shutdown /a")
            return True, "Shutdown cancelled"
        except Exception as e:
            logger.error(f"Failed to cancel shutdown: {e}")
            return False, "Failed to cancel shutdown"
    
    def is_command(self, text):
        """
        Check if the text contains a recognized command.
        
        Args:
            text (str): The input text to check
        
        Returns:
            bool: True if text contains a command, False otherwise
        """
        if not text:
            return False
        
        text = text.lower().strip()
        
        # Check for search commands
        search_keywords = ['search', 'google', 'find', 'look for']
        if any(keyword in text for keyword in search_keywords):
            return True
        
        # Check for open/close/launch/start commands
        command_keywords = ['open', 'close', 'launch', 'start', 'kill', 'stop']
        if any(keyword in text for keyword in command_keywords):
            return True
        
        # Check for system commands
        system_keywords = ['shutdown', 'restart', 'sleep', 'youtube']
        if any(keyword in text for keyword in system_keywords):
            return True
        
        # Check for cancel shutdown command
        if 'cancel' in text and ('shutdown' in text or 'restart' in text):
            return True
        
        return False


if __name__ == "__main__":
    # Test the module
    print("Command Processor Module - Test Mode")
    
    processor = CommandProcessor()
    
    # Test command detection
    test_commands = [
        "open chrome",
        "open youtube",
        "open calculator",
        "hello how are you",  # Not a command
    ]
    
    for cmd in test_commands:
        is_cmd = processor.is_command(cmd)
        print(f"'{cmd}' is a command: {is_cmd}")
        
        if is_cmd:
            success, message = processor.process_command(cmd)
            print(f"  Result: {message}")
    
    print("\nTest completed!")
