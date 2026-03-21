@echo off
:: [NUEVO] Forzar que el script trabaje en su propia carpeta
cd /d "%~dp0"
title BLACKWELL SUBTITLER v2.1 - AUTO-REPAIR RTX 5070
color 0B

echo ======================================================
echo          SISTEMA DE SUBTITULADO IA - BLACKWELL
echo ======================================================

:: [NUEVO] Verificación de Python para "tontos"
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [ERROR] Python no esta instalado o no se encuentra en el PATH.
    echo Por favor, instale Python 3.10 o superior.
    pause
    exit
)

:check_venv
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Entorno virtual no detectado en el búnker.
    echo [!] Iniciando reconstrucción de núcleos...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] No se pudo crear la carpeta venv.
        pause
        exit
    )
    echo [!] Entorno creado. Activando...
    call venv\Scripts\activate
    
    echo [!] Instalando NUCLEOS NVIDIA (Torch + CUDA 12.8)...
    :: Forzamos la descarga de los 2GB de la GPU
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cu128
    
    echo [!] Instalando dependencias adicionales...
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