from tools.linux_tool import run_linux_command
from tools.git_tool import run_git_command


def route_tool(user_message: str):
    message = user_message.lower().strip()

    # ==========================
    # Linux Tool
    # ==========================

    if (
        "disk" in message
        or "storage" in message
        or message == "df -h"
    ):
        return run_linux_command("df -h")

    if (
        "current directory" in message
        or message == "pwd"
    ):
        return run_linux_command("pwd")

    if (
        "list files" in message
        or "show files" in message
        or message == "ls"
    ):
        return run_linux_command("ls")

    if (
        "memory" in message
        or message == "free -h"
    ):
        return run_linux_command("free -h")

    if (
        "cpu" in message
        or message == "lscpu"
    ):
        return run_linux_command("lscpu")

    if (
        "hostname" in message
    ):
        return run_linux_command("hostname")

    if (
        "uptime" in message
    ):
        return run_linux_command("uptime")

    # ==========================
    # Git Tool
    # ==========================

    if (
        "git status" in message
        or "repository status" in message
        or "repo status" in message
    ):
        return run_git_command("git status")

    if (
        "git branch" in message
        or "branch" in message
    ):
        return run_git_command("git branch")

    if (
        "git log" in message
        or "recent commit" in message
        or "recent commits" in message
        or "show recent commits" in message
        or "commit history" in message
    ):
        return run_git_command("git log --oneline -5")

    # ==========================
    # Docker Tool (Future)
    # ==========================

    # if "docker ps" in message:
    #     return run_docker_command("docker ps")

    # if "docker images" in message:
    #     return run_docker_command("docker images")

    # if "docker version" in message:
    #     return run_docker_command("docker --version")

    # ==========================
    # No Matching Tool
    # ==========================

    return None