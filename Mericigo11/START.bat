@echo off
rem Mericigo 11 - double-click to start
cd /d "%~dp0"

set "PY="
where py >nul 2>nul && set "PY=py"
if not defined PY (
    python -c "import sys" >nul 2>nul && set "PY=python"
)
if not defined PY (
    echo.
    echo Python bulunamadi. / Python not found.
    echo python.org/downloads adresinden Python kur.
    echo.
    pause
    exit /b 1
)

rem 1) pygame zaten var mi?
%PY% -c "import pygame" >nul 2>nul && goto run

rem 2) Hazir paket olarak pygame-ce dene (derleme yok)
echo pygame yukleniyor... / Installing pygame...
%PY% -m pip install --user --only-binary :all: pygame-ce
%PY% -c "import pygame" >nul 2>nul && goto run

rem 3) Python cok yeni: Python 3.13 kur ve onu kullan
echo.
echo Python surumun cok yeni, pygame icin Python 3.13 kuruluyor...
echo Your Python is too new, installing Python 3.13 for pygame...
py install 3.13
set "PY=py -V:3.13"
%PY% -c "import sys" >nul 2>nul
if errorlevel 1 (
    echo.
    echo Python 3.13 kurulamadi. Bu pencerenin yazisini Claude'a gonder.
    echo Could not install Python 3.13. Send this window's text to Claude.
    pause
    exit /b 1
)
%PY% -m pip install --user pygame
%PY% -c "import pygame" >nul 2>nul && goto run

echo.
echo pygame yuklenemedi. Bu pencerenin yazisini Claude'a gonder.
echo pygame could not be installed. Send this window's text to Claude.
pause
exit /b 1

:run
%PY% main.py
if errorlevel 1 pause
