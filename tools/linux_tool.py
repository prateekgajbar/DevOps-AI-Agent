import subprocess
import os


def run_linux_command(command: str):

    if os.name == "nt":  # Windows

        command_map = {
            "df -h": "dir",
            "pwd": "cd",
            "ls": "dir"
        }

    else:  # Linux

        command_map = {
            "df -h": "df -h",
            "pwd": "pwd",
            "ls": "ls"
        }

    actual_command = command_map.get(command)

    if actual_command is None:
        return "Command is not allowed."

    result = subprocess.run(
        actual_command,
        shell=True,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return result.stderr

    return result.stdout