# 🚀 Blackwell Auto-Subtitler v1.4
### Native sm_120 Optimization for NVIDIA RTX 5070

---

## 🇺🇸 English Version

### Overview
High-performance AI auto-subtitler engineered for the **Blackwell Architecture (sm_120)**. This tool leverages OpenAI's Whisper and FFmpeg's NVENC to produce high-impact, dynamic subtitles for short-form content (TikTok/Reels/Shorts) with zero manual alignment.

### Core Technologies
* **Architecture:** Specifically tuned for **sm_120** (NVIDIA 50-Series).
* **Silent Shield (v1.4):** Intelligent gap detection. Automatically hides subtitles during audio silence to prevent "sticky" text.
* **Chaos Engine (v1.3):** Random rotation (`\frz`), dynamic scaling, and safe-zone positioning to ensure maximum audience retention without UI clipping.
* **Auto-Repair System:** One-click environment setup.

### Quick Start
1.  **Clone** this repository to your local drive.
2.  **Run** `Lanzador_Blackwell.bat`.
3.  **Wait:** The system will automatically create the `venv` and inject the required **PyTorch Nightly** dependencies for your GPU.
4.  **Process:** Load your video and hit "Render RTX 5070".

---

## 💻 Hardware Compatibility / Compatibilidad de Hardware

| Architecture | GPU Series | Status | Optimization |
| :--- | :--- | :--- | :--- |
| **Blackwell (sm_120)** | **RTX 50xx** | **Native** | **Maximum (sm_120 kernels)** |
| Ada Lovelace (sm_89) | RTX 40xx | Full Support | High (sm_89) |
| Ampere (sm_86) | RTX 30xx | Full Support | High (sm_86) |
| Turing (sm_75) | RTX 20xx | Supported | Standard |
| CPU (x86_64) | Intel/AMD | Legacy | Slow (No CUDA) |

---

### 🛰️ Operational Status
* **Current Version:** v1.4 "Silent Shield"
* **Platform:** Windows 11 (Optimized for unit E: paths)
* **Status:** Operational / Stable

## 🇲🇽 Versión en Español

### Descripción General
Auto-subtitulador por IA de alto rendimiento diseñado para la **Arquitectura Blackwell (sm_120)**. Utiliza Whisper y NVENC para generar subtítulos dinámicos de alto impacto para TikTok, Reels y Shorts, eliminando la necesidad de edición manual.

### Características Principales
* **Optimización Blackwell:** Rendimiento nativo para la **RTX 5070** usando núcleos CUDA de última generación.
* **Silent Shield (v1.4):** Detección inteligente de huecos de audio. Los subtítulos desaparecen automáticamente en los silencios para evitar que el texto se quede "pegado".
* **Motor de Caos (v1.3):** Rotación aleatoria, escala dinámica y posicionamiento en "Zonas Seguras" para evitar que la interfaz de las redes sociales tape el contenido.
* **Sistema de Auto-Curación:** Configuración del entorno en un solo clic.

### Inicio Rápido
1.  **Clona** el repositorio en tu unidad local.
2.  **Ejecuta** `Lanzador_Blackwell.bat`.
3.  **Espera:** El sistema detectará la falta del entorno virtual y configurará automáticamente las dependencias **sm_120**.
4.  **Produce:** Carga tu video y ejecuta el renderizado acelerado por hardware.

---
Developed by **playcodeproyect** 🛰️