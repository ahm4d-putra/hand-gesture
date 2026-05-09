# 🖐️ Hand Gesture Recognition

Real-time hand gesture recognition menggunakan webcam, dibangun dengan Python, OpenCV, dan MediaPipe.

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-red?style=flat-square&logo=opencv&logoColor=white)](https://opencv.org)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-green?style=flat-square)](https://mediapipe.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

---

## Tentang Project

Project ini dibuat untuk belajar computer vision dan gesture recognition. Program mendeteksi posisi jari secara real-time dari webcam menggunakan **MediaPipe Hands**, lalu mengklasifikasikan gesture menjadi kata-kata berdasarkan pola jari yang terangkat.

Gesture yang dikenali saat ini dirancang untuk membentuk kalimat perkenalan:

| Gesture | Output |
|---|---|
| 👍 Jempol saja | `Perkenalkan` |
| ☝️ Telunjuk saja | `Ahmad` |
| ✌️ Telunjuk + Tengah | `Saya` |
| 🤙 Telunjuk + Kelingking | `Putra` |
| 🖐️ Semua jari terbuka | `Ramadhan` |
| ✊ Semua jari tertutup | `Terimakasih` |

---

## Tech Stack

- **[Python](https://python.org)** — Bahasa utama
- **[OpenCV](https://opencv.org)** — Capture & rendering webcam
- **[MediaPipe](https://mediapipe.dev)** — Hand landmark detection (21 titik per tangan)

---

## Cara Kerja

1. Webcam mengambil frame secara real-time
2. Frame dikonversi dari BGR → RGB lalu diproses MediaPipe
3. MediaPipe mendeteksi 21 landmark titik di setiap tangan
4. Fungsi `detect_gesture()` membandingkan posisi Y antar landmark untuk menentukan jari mana yang terangkat
5. Hasil gesture ditampilkan sebagai teks overlay di tengah layar

```
Webcam → OpenCV → MediaPipe → Landmark Detection → Gesture Logic → Display
```

---

## Instalasi & Menjalankan

### 1. Clone repo

```bash
git clone https://github.com/ahm4d-putra/hand-gesture.git
cd hand-gesture
```

### 2. Install dependencies

```bash
pip install opencv-python mediapipe
```

### 3. Jalankan

```bash
python handGestureRecognitionmp.py
```

Tekan **ESC** untuk keluar.

---

## Requirements

- Python 3.8+
- Webcam (built-in atau eksternal)
- `opencv-python`
- `mediapipe`

---

## Author

**Ahmad Putra Ramadhan** — [@ahm4d-putra](https://github.com/ahm4d-putra)
