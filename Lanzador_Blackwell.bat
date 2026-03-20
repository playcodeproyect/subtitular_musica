@echo off
title BLACKWELL SUBTITLER v1.1 - RTX 5070
color 0B

echo ======================================================
echo          SISTEMA DE SUBTITULADO IA - BLACKWELL
echo ======================================================
echo [1/3] Detectando Entorno Virtual...
if not exist "venv\Scripts\activate.bat" (
    color 0C
    echo [ERROR] No se encontro la carpeta 'venv'. 
    echo Ejecuta 'python -m venv venv' primero.
    pause
    exit
)

echo [2/3] Activando Núcleos CUDA...
call venv\Scripts\activate

echo [3/3] Iniciando Interfaz Industrial...
echo [INFO] Utilizando Arquitectura sm_120 (RTX 5070)
python auto_subtitulador.py

if %ERRORLEVEL% NEQ 0 (
    color 0C
    echo.
    echo [ALERTA] El programa se detuvo con un error.
    pause
)

echo [!] Sistema en reposo. Cerrando búnker...
timeout /t 3