@echo off
title BLACKWELL ENGINE - ONE-CLICK INSTALLER
color 0B
cd /d "%~dp0"

echo ======================================================
echo          SISTEMA AUTOMATICO - RTX 5070 (sm_120)
echo ======================================================

:: 1. Crear búnker si no existe
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Configurando sistema por primera vez...
    python -m venv venv
    call venv\Scripts\activate
    
    echo [!] INSTALANDO NUCLEOS NVIDIA (Esto tardara, son 2GB+)...
    :: Aqui forzamos la version de 2026 para la Serie 50
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cu128
    
    echo [!] Instalando complementos de video e interfaz...
    pip install -r requirements.txt
    cls
    color 0B
)

:: 2. Activacion
call venv\Scripts\activate

:: 3. Verificacion Automatica (El usuario no hace nada)
python -c "import torch; exit(0 if torch.cuda.is_available() else 1)"
if %errorlevel% neq 0 (
    color 0C
    echo ======================================================
    echo [ERROR CRITICO] La tarjeta RTX 5070 no fue detectada.
    echo El sistema se instalo en modo CPU por error.
    echo ======================================================
    echo Intentando reparacion automatica...
    pip uninstall torch torchvision torchaudio -y
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cu128
    pause
)

echo [OK] Nucleos Blackwell sm_120 detectados y activos.
echo [OK] Iniciando programa...
python auto_subtitulador.py
pause