# Primus

A voice assistant for Windows. The AI models run on your own PC through Ollama.
Say "hey primus", then your command.

## What it does
- Opens apps, Steam and Epic games, and saved websites
- Reads news and does short web research with sources
- Reads Gmail and saves reply drafts
- Types WhatsApp messages (you press send)
- Writes code
- Makes PDF, PowerPoint and Excel files
- Remembers past chats

## Setup
1. Install Python (tick "Add python.exe to PATH") and Ollama (ollama.com).
2. Put your wake word model in this folder, named `hey_primus.onnx`.
   It is not included. Without it Primus will not start.
3. Double-click `setup_everything.bat`.
4. Double-click `voice_loop.pyw` to start.

First start needs internet to download the speech models.
Opening apps and chatting work offline afterwards. News, research,
email and WhatsApp need internet.

## Privacy
`config.json` holds your Gmail app password and contacts in plain text.
It is listed in `.gitignore`. Never upload it.

## Status
Early version. Research, PDF, PowerPoint and Excel are not tested end to end.

## Credits and licences
- Voice built on the LibriTTS-R dataset via Piper (rhasspy/piper-voices), licensed CC BY 4.0.
- Piper is GPL-3.0. Primus runs it as a separate program.
- openWakeWord code and feature models: Apache 2.0.
- Each Ollama model has its own licence.
