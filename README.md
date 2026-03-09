# Realtime Multilingual Voice AI Assistant

A **real-time voice-based AI assistant** that allows users to book, reschedule, and cancel doctor appointments using natural speech.
The system supports **English, Hindi, and Telugu voice interaction** and responds in the english language spoken by the user.

---

## Features

*  Real-time voice input using browser speech recognition
*  Intelligent intent detection for appointments
*  Multilingual support (English, Hindi, Telugu)
*  Voice responses using speech synthesis
*  WebSocket communication for real-time interaction
*  Appointment booking, rescheduling, and cancellation
*  Conversational interface with chat history

---

## Project Architecture

```
Microphone Input
       ↓
Browser Speech Recognition
       ↓
React Frontend
       ↓ WebSocket
FastAPI Backend
       ↓
Intent Detection Agent
       ↓
Appointment Logic
       ↓
Response → Frontend
       ↓
Speech Synthesis
```

---

## Project Structure

```
realtime-voice-ai-assistant
│
├── backend
│   ├── main.py
│   ├── services
│   │   └── agent.py
|   |   └── stt.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   │   ├── App.jsx
│   │   └── components
│   └── package.json
│
└── README.md
```

---

## Technologies Used

### Frontend

* React
* Web Speech API
* WebSocket
* Speech Synthesis API

### Backend

* FastAPI
* Python
* WebSockets

### AI / NLP

* Rule-based intent detection
* Multilingual response generation

---

## Installation & Setup

### Clone the Repository

```bash
git clone https://github.com/TejaChanti/realtime-voice-ai.git
```

---

### Backend Setup

```bash
cd backend

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

Run the backend:

```bash
uvicorn main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

### Frontend Setup

```bash
cd frontend

npm install
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

## Example Conversations

### Booking Appointment

User:

```
Book doctor appointment for tomorrow
```

Assistant:

```
Which doctor would you like to book?
```

User:

```
Cardiologist
```

Assistant:

```
Your cardiologist appointment has been booked for tomorrow.
```

---

### Rescheduling

User:

```
Can you reschedule it for day after tomorrow?
```

Assistant:

```
Your cardiologist appointment has been rescheduled for day after tomorrow.
```

---

### Cancelling

User:

```
Cancel my appointment
```

Assistant:

```
Your cardiologist appointment has been cancelled.
```

---

## Multilingual Support

The assistant automatically detects user language and responds accordingly.

Supported languages:

* English
* Hindi
* Telugu

Example:

**Telugu**

User:

```
Doctor appointment book chai
```

Assistant:

```
Which doctor would you like to book?
```

---

## Future Improvements

* Whisper-based speech recognition
* AI-based intent detection
* Persistent appointment database
* Doctor availability scheduling
* Continuous voice conversation
* Mobile support

---
