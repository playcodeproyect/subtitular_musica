@echo off
title BLACKWELL SUBTITLER v2.0 - RTX 5070
color 0B

:: Asegurar que el búnker trabaje en su ruta correcta
cd /d "%~dp0"

echo ======================================================
echo          SISTEMA DE SUBTITULADO IA - BLACKWELL
echo ======================================================

:check_venv
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Entorno virtual no detectado. Reconstruyendo nucleos...
    python -m venv venv
    echo [!] Entorno creado. Activando inyeccion de librerias...
    call venv\Scripts\activate
    pip install -r requirements.txt
    cls
    color 0B
    echo ======================================================
    echo          SISTEMA DE SUBTITULADO IA - BLACKWELL
    echo ======================================================
)

echo [1/2] Activando Entorno Virtual...
call venv\Scripts\activate

echo [2/2] Iniciando Interfaz sm_120 (RTX 5070)...
python auto_subtitulador.py

if %ERRORLEVEL% NEQ 0 (
    color 0C
    echo.
    echo [ALERTA] Fallo detectado en la ejecucion del motor IA.
    pause
)