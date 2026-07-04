
import whisper
import threading
import time
import customtkinter as ctk
from tkinter import filedialog, messagebox
from deep_translator import GoogleTranslator

# Глобальные настройки интерфейса
ctk.set_appearance_mode("dark")  

# Цветовая палитра (Deep Dark & Neon)
BG_COLOR = "#13141c"
CARD_COLOR = "#1f2233"
TEXT_COLOR = "#c8d3f5"
ACCENT_BLUE = "#82aaff"
ACCENT_GREEN = "#c3e88d"
ACCENT_PURPLE = "#c099ff" # Новый цвет для переводчика
ACCENT_HOVER = "#6584c5"

class UltimateWhisperApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("⚡ AI Audio Transcriber & Translator")
        self.geometry("900x700")
        self.minsize(700, 550)
        self.configure(fg_color=BG_COLOR)
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.lang_var = ctk.StringVar(value="ru")
        self.target_lang_var = ctk.StringVar(value="en") # Язык для перевода
        self.is_processing = False
        self.start_time = 0

        # --- 1. ВЕРХНЯЯ КАРТОЧКА (Импорт и настройки) ---
        self.control_card = ctk.CTkFrame(self, corner_radius=15, fg_color=CARD_COLOR, border_width=1, border_color="#2f334d")
        self.control_card.grid(row=0, column=0, padx=30, pady=(30, 10), sticky="ew")
        self.control_card.grid_columnconfigure(1, weight=1)

        self.lang_frame = ctk.CTkFrame(self.control_card, fg_color="transparent")
        self.lang_frame.grid(row=0, column=0, padx=25, pady=25, sticky="w")
        
        self.lang_label = ctk.CTkLabel(self.lang_frame, text="Язык аудио:", font=("Segoe UI", 14, "bold"), text_color=TEXT_COLOR)
        self.lang_label.pack(side="left", padx=(0, 15))
        
        self.lang_menu = ctk.CTkComboBox(self.lang_frame, variable=self.lang_var, 
                                         values=["ru", "en", "uk", "de", "fr", "es", "it"], 
                                         width=90, corner_radius=8, fg_color="#1b1d2b", border_color="#3b4261")
        self.lang_menu.pack(side="left")

        self.choose_btn = ctk.CTkButton(self.control_card, text="🎵 Выбрать аудио", 
                                        command=self.start_transcription_thread, 
                                        font=("Segoe UI", 14, "bold"), height=45, corner_radius=10,
                                        fg_color=ACCENT_BLUE, hover_color=ACCENT_HOVER, text_color="#13141c")
        self.choose_btn.grid(row=0, column=2, padx=25, pady=25, sticky="e")

        # --- 2. БЛОК ПРОГРЕССА (Проценты и Таймер) ---
        self.progress_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.progress_frame.grid(row=1, column=0, padx=30, pady=(0, 5), sticky="ew")
        self.progress_frame.grid_columnconfigure(1, weight=1)

        self.percent_label = ctk.CTkLabel(self.progress_frame, text="0%", font=("Segoe UI", 12, "bold"), text_color=ACCENT_BLUE)
        self.percent_label.grid(row=0, column=0, sticky="w")

        self.progress_bar = ctk.CTkProgressBar(self.progress_frame, mode="determinate", height=6, corner_radius=3,
                                               fg_color=CARD_COLOR, progress_color=ACCENT_BLUE)
        self.progress_bar.grid(row=0, column=1, padx=15, sticky="ew")
        self.progress_bar.set(0)

        self.timer_label = ctk.CTkLabel(self.progress_frame, text="00:00", font=("Consolas", 12), text_color="#737aa2")
        self.timer_label.grid(row=0, column=2, sticky="e")

        # --- 3. ЦЕНТРАЛЬНАЯ КАРТОЧКА (Текст) ---
        self.text_card = ctk.CTkFrame(self, corner_radius=15, fg_color=CARD_COLOR, border_width=1, border_color="#2f334d")
        self.text_card.grid(row=2, column=0, padx=30, pady=5, sticky="nsew")
        self.text_card.grid_columnconfigure(0, weight=1)
        self.text_card.grid_rowconfigure(0, weight=1)

        self.output_text = ctk.CTkTextbox(self.text_card, wrap="word", font=("Consolas", 14), 
                                         fg_color="#161824", text_color=TEXT_COLOR, border_width=0, corner_radius=10)
        self.output_text.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.output_text.bind("<KeyRelease>", self.update_counters)

        # --- 4. ПАНЕЛЬ ПЕРЕВОДА (Новая фича) ---
        self.translate_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="#1b1d2b")
        self.translate_frame.grid(row=3, column=0, padx=30, pady=(10, 5), sticky="ew")
        self.translate_frame.grid_columnconfigure(0, weight=1)

        self.tr_inner_frame = ctk.CTkFrame(self.translate_frame, fg_color="transparent")
        self.tr_inner_frame.pack(pady=10, padx=20, fill="x")

        self.tr_label = ctk.CTkLabel(self.tr_inner_frame, text="🌍 Перевести текст на:", font=("Segoe UI", 13, "bold"), text_color=TEXT_COLOR)
        self.tr_label.pack(side="left", padx=(0, 15))

        self.target_lang_menu = ctk.CTkComboBox(self.tr_inner_frame, variable=self.target_lang_var, 
                                         values=["en", "ru", "uk", "de", "fr", "es", "zh-CN"], 
                                         width=80, corner_radius=6, height=30)
        self.target_lang_menu.pack(side="left")

        self.translate_btn = ctk.CTkButton(self.tr_inner_frame, text="✨ Перевести", 
                                        command=self.start_translation, 
                                        font=("Segoe UI", 12, "bold"), height=30, corner_radius=6,
                                        fg_color=ACCENT_PURPLE, hover_color="#9e75e3", text_color="#13141c")
        self.translate_btn.pack(side="left", padx=15)

        # --- 5. НИЖНЯЯ ПАНЕЛЬ (HUD и Экспорт) ---
        self.bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.bottom_frame.grid(row=4, column=0, padx=30, pady=(10, 25), sticky="ew")
        
        self.info_label = ctk.CTkLabel(self.bottom_frame, text="Символов: 0  |  Слов: 0", font=("Segoe UI", 13, "normal"), text_color="#737aa2")
        self.info_label.pack(side="left", padx=5)

        self.save_btn = ctk.CTkButton(self.bottom_frame, text="💾 Сохранить", command=self.save_text, 
                                      font=("Segoe UI", 13, "bold"), height=38, corner_radius=8,
                                      fg_color="transparent", border_width=2, border_color=ACCENT_GREEN, text_color=ACCENT_GREEN)
        self.save_btn.pack(side="right", padx=(15, 0))

        self.copy_btn = ctk.CTkButton(self.bottom_frame, text="📋 Копировать", command=self.copy_to_clipboard, 
                                      font=("Segoe UI", 13, "bold"), height=38, corner_radius=8,
                                      fg_color="#222436", hover_color="#2f334d", text_color=TEXT_COLOR)
        self.copy_btn.pack(side="right", padx=0)

    # --- ЛОГИКА ПРОГРЕССА И ТАЙМЕРА ---
    
    def update_progress_ui(self, current_val):
        if not self.is_processing:
            return
            
        # Умная симуляция: замедляем рост прогресса по мере приближения к 95%
        if current_val < 95:
            # Чем ближе к 95, тем меньше шаг добавления (асимптотическое приближение)
            step = (96 - current_val) * 0.02
            current_val += step
            self.progress_bar.set(current_val / 100)
            self.percent_label.configure(text=f"{int(current_val)}%")
        
        # Обновление таймера
        elapsed = int(time.time() - self.start_time)
        mins, secs = divmod(elapsed, 60)
        self.timer_label.configure(text=f"{mins:02d}:{secs:02d}")

        # Планируем следующий тик через 500мс
        self.after(500, self.update_progress_ui, current_val)

    # --- ЛОГИКА ТРАНСКРИБАЦИИ ---

    def start_transcription_thread(self):
        file_path = filedialog.askopenfilename(filetypes=[("Audio files", "*.mp3 *.wav *.m4a *.wma")])
        if not file_path: return

        self.output_text.delete("1.0", "end")
        self.output_text.insert("end", "> Нейросеть Whisper активирована...\n> Идет анализ аудиопотока...\n> Пожалуйста, ожидайте...")
        self.update_counters()
        
        self.choose_btn.configure(state="disabled", text="⚡ Анализ...", fg_color="#444a73")
        self.translate_btn.configure(state="disabled")
        
        # Запуск прогресса
        self.is_processing = True
        self.start_time = time.time()
        self.progress_bar.set(0)
        self.percent_label.configure(text="0%")
        self.update_progress_ui(0)

        thread = threading.Thread(target=self.process_audio, args=(file_path, self.lang_var.get()))
        thread.start()

    def process_audio(self, file_path, language):
        try:
            model = whisper.load_model("small")
            result = model.transcribe(file_path, language=language, fp16=False)
            self.after(0, self.update_ui_success, result["text"])
        except Exception as e:
            self.after(0, self.update_ui_error, str(e))

    def update_ui_success(self, text):
        self.is_processing = False
        self.progress_bar.set(1.0) # Жестко ставим 100% при успехе
        self.percent_label.configure(text="100%")
        self.choose_btn.configure(state="normal", text="🎵 Выбрать аудио", fg_color=ACCENT_BLUE)
        self.translate_btn.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("end", text.strip())
        self.update_counters()

    def update_ui_error(self, error_msg):
        self.is_processing = False
        self.progress_bar.set(0)
        self.percent_label.configure(text="Ошибка")
        self.choose_btn.configure(state="normal", text="🎵 Выбрать аудио", fg_color=ACCENT_BLUE)
        self.translate_btn.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("end", f"[КРИТИЧЕСКАЯ ОШИБКА]:\n{error_msg}")
        messagebox.showerror("Ошибка", error_msg)

    # --- ЛОГИКА ПЕРЕВОДА ---

    def start_translation(self):
        text = self.output_text.get("1.0", "end-1c").strip()
        if not text or "> Нейросеть" in text:
            messagebox.showwarning("Пусто", "Сначала загрузите аудио для получения текста.")
            return

        target_lang = self.target_lang_var.get()
        self.translate_btn.configure(state="disabled", text="⏳ Перевод...")
        
        # Запускаем в отдельном потоке, чтобы интерфейс не завис (интернет-запрос может быть долгим)
        threading.Thread(target=self.translate_task, args=(text, target_lang)).start()

    def translate_task(self, text, target_lang):
        try:
            # Перевод может занять пару секунд
            translated = GoogleTranslator(source='auto', target=target_lang).translate(text)
            self.after(0, self.apply_translation, translated)
        except Exception as e:
            self.after(0, self.translation_error, str(e))

    def apply_translation(self, translated_text):
        self.translate_btn.configure(state="normal", text="✨ Перевести")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("end", translated_text)
        self.update_counters()

    def translation_error(self, error_msg):
        self.translate_btn.configure(state="normal", text="✨ Перевести")
        messagebox.showerror("Ошибка перевода", f"Проверьте интернет-соединение.\nПодробности: {error_msg}")

    # --- УТИЛИТЫ ---

    def copy_to_clipboard(self):
        text = self.output_text.get("1.0", "end-1c").strip()
        if not text or "> Нейросеть" in text: return
        self.clipboard_clear()
        self.clipboard_append(text)
        self.copy_btn.configure(text="✓ Скопировано", fg_color="#2c4d32", text_color=ACCENT_GREEN)
        self.after(1500, lambda: self.copy_btn.configure(text="📋 Копировать", fg_color="#222436", text_color=TEXT_COLOR))

    def update_counters(self, event=None):
        text = self.output_text.get("1.0", "end-1c").strip()
        if not text or "> Нейросеть" in text:
            self.info_label.configure(text="Символов: 0  |  Слов: 0")
            return
        self.info_label.configure(text=f"Символов: {len(text)}  |  Слов: {len(text.split())}")

    def save_text(self):
        text = self.output_text.get("1.0", "end-1c").strip()
        if not text or "> Нейросеть" in text: return
        save_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if save_path:
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(text)
            self.save_btn.configure(text="✓ Успешно")
            self.after(2000, lambda: self.save_btn.configure(text="💾 Сохранить"))

if __name__ == "__main__":
    app = UltimateWhisperApp()
    app.mainloop()