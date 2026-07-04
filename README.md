

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Whisper](https://img.shields.io/badge/OpenAI-Whisper-412991.svg?style=for-the-badge&logo=openai&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-28a745.svg?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-success.svg?style=for-the-badge)

A modern desktop application for local audio-to-text transcription using the **Whisper (OpenAI)** neural network and a built-in translator. The project features a premium dark interface (Tokyo Night aesthetic) and smooth interaction animations.

> **Note:** All audio processing (Speech-to-Text) happens completely **offline** on your local machine, ensuring 100% data privacy.

---

## ✨ Key Features

* 🎙️ **High-Accuracy Transcription:** Speech recognition across multiple languages powered by the Whisper model.
* 🌍 **Built-in Translator:** Instant translation of the generated text (utilizing the Google Translate API with no limits).
* 🎨 **Premium UI/UX:** Custom dark interface, smooth micro-interactions, and real-time HUD word/character counters.
* 🧠 **Smart Progress Tracking:** Visual decryption progress and a real-time elapsed timer.
* 💾 **Quick Export:** Save results directly to a `.txt` file or copy to the clipboard with a single click.
* ⚡ **CPU Optimized:** Uses a lightweight CPU-only version of PyTorch for stable and fast performance on machines without dedicated GPUs.

---

## 📸 Screenshots

<img width="1536" height="815" alt="Снимок экрана 2026-07-04 133518" src="https://github.com/user-attachments/assets/92dba515-d138-422e-99ea-db248fb77473" />

---

## 🛠️ Tech Stack

* **Language:** Python 3.11
* **AI Core:** `openai-whisper` + `torch` (CPU-only)
* **GUI Framework:** `customtkinter`
* **Translation:** `deep-translator`
* **Build Tool:** `pyinstaller`

---

## 🚀 Installation and Setup (For Developers)

If you want to run the project from source or contribute:

### 1. System Requirements
To run Whisper locally, you must have **FFmpeg** installed on your system.
* **Windows** (via terminal): `winget install ffmpeg`
* **MacOS**: `brew install ffmpeg`

### 2. Clone & Environment Setup
It is highly recommended to use **Python 3.11** to avoid compatibility issues with C++ ML drivers.

```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/ConvertorMP3.git](https://github.com/YOUR_USERNAME/ConvertorMP3.git)
cd ConvertorMP3

# Create and activate a virtual environment
py -3.11 -m venv venv
.\venv\Scripts\activate  # For Windows
