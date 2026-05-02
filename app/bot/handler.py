from app.services.commands import COMMANDS
from app.services.ssh import run_command
from app.bot.sender import send_message
from app.config import CHAT_ID

def handle_message(data: dict):
    message = data.get("message", {}).get("text", "")
    chat_id = data.get("message", {}).get("chat", {}).get("id")

    # 🔐 Allow only your chat
    if str(chat_id) != CHAT_ID:
        return

    if message in COMMANDS:
        result = run_command(COMMANDS[message])

        if not result:
            result = "No output"

        send_message(chat_id, result)
    else:
        send_message(chat_id, "Unknown command\nUse /status or /logs")