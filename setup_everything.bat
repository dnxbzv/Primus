@echo off
title PRIMUS Setup
cd /d "%~dp0"
echo ================================
echo   PRIMUS SETUP
echo ================================
echo.

where py >nul 2>nul
if errorlevel 1 (
    echo Python was not found on this PC.
    echo Install it from python.org first - on the very first
    echo installer screen, check "Add python.exe to PATH."
    echo Then run this file again.
    pause
    exit /b
)

echo Python found. Installing required packages - this takes a few minutes...
py -m pip install --upgrade pip
py -m pip install openwakeword faster-whisper sounddevice soundfile piper-tts psutil reportlab python-pptx openpyxl

where ollama >nul 2>nul
if errorlevel 1 (
    echo.
    echo Ollama was not found on this PC.
    echo Install it from ollama.com, then run this file again.
    pause
    exit /b
)

echo.
echo Checking for a graphics card Ollama can use...
where nvidia-smi >nul 2>nul
if errorlevel 1 (
    echo No compatible GPU found - using smaller, faster models for CPU.
    set PRIMUS_TIER=cpu
    ollama pull qwen2.5:1.5b
    ollama pull qwen2.5-coder:1.5b
    ollama pull hf.co/DavidAU/Qwen3-Zero-Coder-Reasoning-0.8B-NEO-EX-GGUF:Q8_0
) else (
    echo GPU found - using the full-size models.
    set PRIMUS_TIER=gpu
    ollama pull phi4-mini
    ollama pull qwen2.5-coder:3b
    ollama pull hf.co/DavidAU/Qwen3-Zero-Coder-Reasoning-0.8B-NEO-EX-GGUF:Q8_0
)

echo.
echo ================================
echo   SETUP COMPLETE
echo ================================
echo Downloading the voice...
py get_voice.py

echo Opening PRIMUS setup screen...
py first_run_setup.py %PRIMUS_TIER%

pause
