"""Tools for the coding agent to interact with the filesystem and execute commands."""

import os
import subprocess
from pathlib import Path
from typing import Optional


def read_file(file_path: str) -> str:
    """Read the contents of a file.

    Args:
        file_path: Path to the file to read

    Returns:
        The contents of the file as a string
    """
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return f"Successfully read file {file_path}:\n{content}"
    except FileNotFoundError:
        return f"Error: File {file_path} not found"
    except Exception as e:
        return f"Error reading file {file_path}: {str(e)}"


def write_file(file_path: str, content: str) -> str:
    """Write content to a file.

    Args:
        file_path: Path to the file to write
        content: Content to write to the file

    Returns:
        Success or error message
    """
    try:
        # Create parent directories if they don't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, 'w') as f:
            f.write(content)
        return f"Successfully wrote to file {file_path}"
    except Exception as e:
        return f"Error writing to file {file_path}: {str(e)}"


def run_command(command: str, working_dir: Optional[str] = None) -> str:
    """Execute a shell command.

    Args:
        command: The command to execute
        working_dir: Optional working directory for the command

    Returns:
        The output of the command or error message
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=working_dir
        )

        output = []
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        output.append(f"Return code: {result.returncode}")

        return "\n".join(output)
    except subprocess.TimeoutExpired:
        return "Error: Command timed out after 30 seconds"
    except Exception as e:
        return f"Error executing command: {str(e)}"


def list_directory(directory: str = ".") -> str:
    """List contents of a directory.

    Args:
        directory: Path to the directory to list

    Returns:
        List of files and directories
    """
    try:
        items = os.listdir(directory)
        if not items:
            return f"Directory {directory} is empty"

        result = [f"Contents of {directory}:"]
        for item in sorted(items):
            item_path = os.path.join(directory, item)
            item_type = "dir" if os.path.isdir(item_path) else "file"
            result.append(f"  [{item_type}] {item}")

        return "\n".join(result)
    except FileNotFoundError:
        return f"Error: Directory {directory} not found"
    except Exception as e:
        return f"Error listing directory: {str(e)}"


# Registry of available tools
TOOLS = {
    "read_file": read_file,
    "write_file": write_file,
    "run_command": run_command,
    "list_directory": list_directory,
}

TOOL_DESCRIPTIONS = {
    "read_file": "Read the contents of a file. Args: file_path (str)",
    "write_file": "Write content to a file. Args: file_path (str), content (str)",
    "run_command": "Execute a shell command. Args: command (str), working_dir (optional str)",
    "list_directory": "List contents of a directory. Args: directory (str, default='.')",
}
