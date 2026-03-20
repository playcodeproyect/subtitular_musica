import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, LabelFrame, Entry, StringVar, Frame, OptionMenu, ttk
import subprocess
import os
import whisper
import threading
import random
import json
import ctypes

# --- PROTOCOLO DE RUTA DINÁMICA BLACKWELL ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_AUDIO = os.path.join(BASE_DIR, "temp_audio_sub.wav")

# Sigilo Industrial (Ocultar consola en Windows)
kernel32 = ctypes.WinDLL('kernel32')
user32 = ctypes.WinDLL('user32')
hWnd = kernel32.GetConsoleWindow()
if hWnd: user32.ShowWindow(hWnd, 0)

def format_time(seconds):
    hours = int(seconds // 3600); minutes = int((seconds % 3600) // 60); secs = int(seconds % 60)
    hundreths = int((seconds - int(seconds)) * 100)
    return f"{hours:01d}:{minutes:02d}:{secs:02d}.{hundreths:02d}"

# --- MOTOR DE REGLAS CON SOPORTE PARA EDICIÓN ---
def generate_rule_based_composition_file(transcription, output_ass_path, max_font_size, edited_text=None):
    """Motor Blackwell v1.4: Chaos Engine con Detección de Silencios"""
    FONTS = ["Impact", "Arial Black"] 
    HIGHLIGHT_COLORS = ["&H00FFFF&", "&H00FF00&", "&HFF00FF&", "&H0000FF&", "&H0080FF&"]
    SAFE_MARGIN = 120  
    MAX_W = 1080 - (SAFE_MARGIN * 2)
    MAX_SILENCE_GAP = 0.5  # <--- SEGUNDOS MÁXIMOS DE SILENCIO ANTES DE CORTAR
    
    all_words = [word for segment in transcription['segments'] for word in segment.get('words', [])]
    if edited_text:
        new_words = edited_text.split()
        for i in range(min(len(all_words), len(new_words))): 
            all_words[i]['word'] = new_words[i]

    with open(output_ass_path, 'w', encoding='utf-8') as f:
        f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nScaledBorderAndShadow: yes\n\n")
        f.write("[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n")
        f.write("Style: Default,Impact,100,&HFFFFFF,&HFFFFFF,&H000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,5,10,10,10,1\n\n")
        f.write("[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")

        if not all_words: return
        word_idx = 0; color_idx = 0; last_y_pos = 960

        while word_idx < len(all_words):
            word_data = all_words[word_idx]
            text = word_data['word'].strip().upper()
            
            # Cálculo de Escala y Posición Chaos
            current_fs = max_font_size
            est_w = len(text) * (current_fs * 0.7)
            if est_w > MAX_W: current_fs = int(MAX_W / (len(text) * 0.7))
            
            half_w = (len(text) * (current_fs * 0.7)) / 2
            pos_x = random.randint(int(SAFE_MARGIN + half_w), int(1080 - SAFE_MARGIN - half_w))
            pos_y = random.randint(600, 1300)
            while abs(pos_y - last_y_pos) < 180: pos_y = random.randint(600, 1300)
            last_y_pos = pos_y

            # --- LÓGICA DE TIEMPO INTELIGENTE (FIX SILENCIO) ---
            time_start = format_time(word_data['start'])
            next_w_idx = word_idx + 1
            
            if next_w_idx < len(all_words):
                next_start = all_words[next_w_idx]['start']
                # Si el hueco hasta la siguiente palabra es muy grande, cortamos antes
                if (next_start - word_data['end']) > MAX_SILENCE_GAP:
                    time_end = format_time(word_data['end'] + 0.3) # Le damos 300ms de gracia
                else:
                    time_end = format_time(next_start - 0.01) # Estilo ametralladora normal
            else:
                time_end = format_time(word_data['end'] + 0.5)

            rot_angle = random.randint(-6, 6)
            word_color = HIGHLIGHT_COLORS[color_idx % len(HIGHLIGHT_COLORS)]
            tags = fr"{{\an5\pos({pos_x},{pos_y})\fs{current_fs}\c{word_color}\frz{rot_angle}\t(0,80,\fscx125\fscy125)\t(80,160,\fscx100\fscy100)}}"
            f.write(f"Dialogue: 0,{time_start},{time_end},Default,,0,0,0,,{tags}{text}\n")
            
            word_idx += 1; color_idx += 1
class App:
    def __init__(self, root):
        self.root = root; self.root.title("Auto Subtitulador Blackwell v1.1"); self.root.geometry("800x700")
        self.root.configure(bg="#1e1e1e")
        self.video_path = None; self.transcription = None
        self.setup_ui()

    def setup_ui(self):
        style = ttk.Style(); style.theme_use('clam')
        
        config_frame = LabelFrame(self.root, text=" TELEMETRÍA DE IA ", bg="#1e1e1e", fg="#00e5ff")
        config_frame.pack(pady=10, padx=10, fill="x")
        
        f1 = Frame(config_frame, bg="#1e1e1e")
        f1.pack(fill="x", padx=5, pady=5)
        tk.Label(f1, text="PRECISIÓN:", bg="#1e1e1e", fg="white").pack(side="left")
        self.model_var = StringVar(value="medium")
        OptionMenu(f1, self.model_var, "base", "small", "medium", "large").pack(side="left", padx=10)
        
        tk.Label(f1, text="FUENTE MÁX:", bg="#1e1e1e", fg="white").pack(side="left")
        self.max_size_var = StringVar(value="160")
        Entry(f1, textvariable=self.max_size_var, width=5).pack(side="left", padx=10)

        self.btn_load = tk.Button(self.root, text="CARGAR ORIGEN", bg="#00e5ff", command=self.load_video)
        self.btn_load.pack(pady=10)
        
        self.lbl_status = tk.Label(self.root, text="SISTEMA LISTO", bg="#1e1e1e", fg="#00ff00")
        self.lbl_status.pack()

        self.text_editor = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, height=12, bg="#2d2d2d", fg="#ffffff")
        self.text_editor.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        self.btn_generate = tk.Button(self.root, text="🚀 EJECUTAR RENDER RTX 5070", bg="#1b5e20", fg="white", 
                                      command=self.run_full_process, state=tk.DISABLED, height=2, font=("Arial", 10, "bold"))
        self.btn_generate.pack(pady=10, fill="x", padx=20)

    def load_video(self):
        path = filedialog.askopenfilename(filetypes=[("Videos", "*.mp4 *.mov *.avi")])
        if path:
            self.video_path = path
            threading.Thread(target=self.transcribe_audio, daemon=True).start()

    def transcribe_audio(self):
        try:
            self.lbl_status.config(text="ESTADO: EXTRRAYENDO AUDIO...")
            # Extracción optimizada
            subprocess.run(['ffmpeg', '-i', self.video_path, '-vn', '-acodec', 'pcm_s16le', '-ar', '16000', '-ac', '1', '-y', TEMP_AUDIO], check=True, capture_output=True)
            
            self.lbl_status.config(text=f"ESTADO: IA WHISPER (CUDA) PROCESANDO...")
            # INYECCIÓN CUDA PARA RTX 5070
            model = whisper.load_model(self.model_var.get(), device="cuda")
            self.transcription = model.transcribe(TEMP_AUDIO, fp16=True, word_timestamps=True)
            
            self.text_editor.delete(1.0, tk.END)
            self.text_editor.insert(tk.END, self.transcription['text'])
            self.lbl_status.config(text="ESTADO: TRANSCRIPCIÓN TERMINADA. PUEDES EDITAR EL TEXTO.")
            self.btn_generate.config(state=tk.NORMAL)
        except Exception as e: messagebox.showerror("Error", str(e))
        finally: 
            if os.path.exists(TEMP_AUDIO): os.remove(TEMP_AUDIO)

    def run_full_process(self):
        self.btn_generate.config(state=tk.DISABLED)
        threading.Thread(target=self.render_nvenc, daemon=True).start()

    def render_nvenc(self):
        try:
            self.lbl_status.config(text="ESTADO: RENDERIZANDO CON RTX 5070 (NVENC)...")
            ass_path = os.path.join(BASE_DIR, "temp_sub.ass")
            
            # Capturamos el texto editado del widget
            edited_text = self.text_editor.get(1.0, tk.END).strip()
            generate_rule_based_composition_file(self.transcription, ass_path, int(self.max_size_var.get()), edited_text)
            
            out_p = os.path.join(os.path.dirname(self.video_path), "Subtitulado_Blackwell.mp4")
            clean_ass = ass_path.replace('\\', '/').replace(':', '\\:')
            
            # INYECCIÓN NVENC p6 PARA MÁXIMA VELOCIDAD
            cmd = ['ffmpeg', '-y', '-i', self.video_path, '-vf', f"ass='{clean_ass}'", 
                   '-c:v', 'h264_nvenc', '-preset', 'p6', '-tune', 'hq', '-b:v', '8M', '-c:a', 'copy', out_p]
            
            subprocess.run(cmd, check=True, capture_output=True)
            messagebox.showinfo("ÉXITO", f"Video generado en:\n{out_p}")
        except Exception as e: messagebox.showerror("Error Render", str(e))
        finally:
            self.lbl_status.config(text="SISTEMA LISTO"); self.btn_generate.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk(); app = App(root); root.mainloop()