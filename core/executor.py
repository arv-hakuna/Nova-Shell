import subprocess
import platform
from typing import Tuple
from .config import Config

class CommandExecutor:
    def __init__(self):
        self.os_type = platform.system()

    def is_safe(self, command: str) -> Tuple[bool, str]:
        """
        Basic safety check to prevent destructive commands.
        """
        dangerous_keywords = ["rm -rf /", "format c:", "del /s /q C:\\", "mkfs"]
        
        for keyword in dangerous_keywords:
            if keyword in command:
                return False, f"Command contains dangerous keyword: {keyword}"

        for path in Config.RESTRICTED_PATHS:
            if path in command:
                return False, f"Command attempts to access restricted path: {path}"

        return True, "Safe"

    def execute(self, command: str) -> Tuple[int, str]:
        """
        Runs the command and returns exit code and output.
        """
        try:
            # Using shell=True to allow shell built-ins and piping
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=30
            )
            return result.returncode, result.stdout if result.stdout else result.stderr
        except subprocess.TimeoutExpired:
            return 1, "Command timed out after 30 seconds."
        except Exception as e:
            return 1, str(e)
