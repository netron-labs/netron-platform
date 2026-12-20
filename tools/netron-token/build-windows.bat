@echo off
cd /d "%~dp0"
py -m pip install pyinstaller || exit /b 1
py -m PyInstaller --noconfirm --onefile --windowed --name NetronToken desktop.py || exit /b 1
echo Built dist\NetronToken.exe
