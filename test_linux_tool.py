from tools.linux_tool import run_linux_command

output = run_linux_command("df -h")

print(output)