@echo off
cd /d "%~dp0"
py -m pip install pyinstaller || exit /b 1
py -m PyInstaller --noconfirm --onefile --windowed --name NetronContext desktop.py || exit /b 1
echo Built dist\NetronContext.exe
