# SnapClass – AI-Powered Smart Attendance System

An intelligent attendance management system that automatically marks attendance by analyzing classroom photos using facial recognition, with a voice-ID fallback option. Built in 48 hours at the **Zentrix Hackathon** — and won! 🏆

🔗 **Live Demo**: [snapclass-landingpage-one.vercel.app](https://snapclass-landingpage-one.vercel.app/)

---

## 🚀 Tech Stack

| Layer            | Technology                              |
|------------------|------------------------------------------|
| Frontend/UI      | Streamlit                                |
| Backend          | Flask, Python                            |
| Face Recognition | Dlib, OpenCV, face_recognition library   |
| Voice ID         | Librosa, SpeechRecognition               |
| Database/Cloud   | Supabase (PostgreSQL + Storage)          |
| Deployment       | Streamlit Cloud, Vercel (Landing Page)   |

---

## ✨ Features

- 📸 **Photo-based Attendance** — Upload or capture a classroom photo; system detects and identifies all faces automatically
- 🎙️ **Voice ID Fallback** — Students can mark attendance via voice recognition if face detection fails
- ☁️ **Cloud Storage** — Student face embeddings and attendance records stored securely on Supabase
- 📊 **Attendance Dashboard** — Real-time view of marked/unmarked students per session
- 🔒 **Secure & Scalable** — Built on Supabase's PostgreSQL backend with row-level security

---
