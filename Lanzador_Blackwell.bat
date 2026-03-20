@echo off
title BLACKWELL SUBTITLER v1.5 - AUTO-REPAIR RTX 5070
color 0B

echo ======================================================
echo          SISTEMA DE SUBTITULADO IA - BLACKWELL
echo ======================================================

:check_venv
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Entorno virtual no detectado en el búnker.
    echo [!] Iniciando reconstrucción de núcleos...
    python -m venv venv
    echo [!] Entorno creado. Activando...
    call venv\Scripts\activate
    echo [!] Instalando dependencias desde el Manifiesto Blackwell...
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
    echo [ALERTA] Fallo detectado en la ejecución.
    pause
)