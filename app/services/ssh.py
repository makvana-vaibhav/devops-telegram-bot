import paramiko
from app.config import SSH_HOST, SSH_USER, SSH_KEY

def run_command(command: str) -> str:
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        ssh.connect(
            hostname=SSH_HOST,
            username=SSH_USER,
            key_filename=SSH_KEY,
            timeout=10
        )

        stdin, stdout, stderr = ssh.exec_command(command)

        output = stdout.read().decode()
        error = stderr.read().decode()

        ssh.close()

        return output if output else error

    except Exception as e:
        return f"Error: {str(e)}"