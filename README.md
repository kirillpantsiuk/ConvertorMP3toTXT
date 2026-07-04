# ConvertorMP3toTXT


![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Whisper](https://img.shields.io/badge/OpenAI-Whisper-412991.svg?style=for-the-badge&logo=openai&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-28a745.svg?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-success.svg?style=for-the-badge)

Современное десктопное приложение для локальной транскрибации аудио в текст с использованием нейросети **Whisper (OpenAI)** и встроенным переводчиком. Проект отличается премиальным темным интерфейсом (Tokyo Night aesthetic) и плавной анимацией взаимодействия.

> **Примечание:** Вся обработка аудио (Speech-to-Text) происходит полностью **офлайн** на вашем компьютере, гарантируя 100% конфиденциальность данных.

---

## ✨ Ключевые возможности

* 🎙️ **Высокоточная транскрибация:** Распознавание речи на множестве языков с помощью модели Whisper.
* 🌍 **Встроенный переводчик:** Мгновенный перевод полученного текста (используется Google Translate API без ограничений).
* 🎨 **Premium UI/UX:** Кастомный темный интерфейс, плавные микро-интеракции, HUD-счетчики слов и символов.
* 🧠 **Умный прогресс:** Индикация процесса дешифровки и таймер реального времени.
* 💾 **Быстрый экспорт:** Сохранение результата в `.txt` или копирование в буфер обмена одним кликом.
* ⚡ **Оптимизация под CPU:** Использование легковесной версии PyTorch для стабильной работы на процессорах без мощных видеокарт.

---

## 📸 Скриншоты интерфейса

<img width="1536" height="815" alt="image" src="https://github.com/user-attachments/assets/13b4a135-448c-44d3-96f9-5d6546f4f694" />


---

## 🛠️ Технологический стек

* **Язык:** Python 3.11
* **ИИ Ядро:** `openai-whisper` + `torch` (CPU-only)
* **Графика:** `customtkinter`
* **Перевод:** `deep-translator`
* **Сборка:** `pyinstaller`

---

## 🚀 Установка и запуск (Для разработчиков)

Если вы хотите запустить проект из исходного кода или внести изменения:

### 1. Системные требования
Для работы Whisper на вашем компьютере должна быть установлена утилита **FFmpeg**.
* Windows (через терминал): `winget install ffmpeg`
* MacOS: `brew install ffmpeg`

### 2. Клонирование и настройка среды
Рекомендуется использовать **Python 3.11** для избежания конфликтов с C++ драйверами нейросетей.

```bash
# Клонируем репозиторий
git clone [https://github.com/ВАШ_НИК/ConvertorMP3.git](https://github.com/ВАШ_НИК/ConvertorMP3.git)
cd ConvertorMP3

# Создаем и активируем виртуальное окружение
py -3.11 -m venv venv
.\venv\Scripts\activate  # Для Windows
