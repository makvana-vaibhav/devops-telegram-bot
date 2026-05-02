COMMANDS = {
    "/status": "top -bn1 | head -5 && free -h && df -h",
    "/logs": "tail -n 50 /var/log/syslog"
}