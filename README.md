# Telegram DevOps Bot

Simple Telegram bot to check server status and logs via SSH.

## Features
- /status → CPU, RAM, Disk
- /logs → last 50 lines of logs

## Setup

```bash
git clone <repo>
cd telegram-devops-bot
pip install -r requirements.txt
cp .env.example .env