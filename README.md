# AI Real-Time Gym Coach

Real-time fitness coaching system using computer vision pose detection, LLM-based form feedback, and voice synthesis. 

<img width="6004" height="5292" alt="mojo-jojoo-ai-realtime-gym-coach-diagram" src="https://github.com/user-attachments/assets/9d2c85cf-8057-4cab-8882-d104a4a04f0f" />

Currently in **Phase 1 (Baseline Prototype)** — built to validate end-to-end pose tracking, rep/set counting, and voice feedback before migrating to a production stack.

## Current Stack (Phase 1 Baseline)
- **UI / Streaming:** Streamlit + `streamlit-webrtc`
- **Pose Estimation:** MediaPipe Pose Landmarker (`0.10.15`)
- **LLM Coaching:** Groq API (`openai/gpt-oss-120b`)
- **Voice Output:** gTTS (Google Text-to-Speech)
- **Storage:** SQLite (`data.db`)
- **Vision / Metrics:** OpenCV, NumPy, Pandas

## Core Features Implemented
- Multi-user login & session state handling
- Real-time webcam pose tracking via WebRTC
- Exercise tracking & joint-angle metrics for 5 movements:
  - Squats, Push-ups, Biceps Curls, Shoulder Press, Lunges
- Automatic rep & set counting with target plan tracking
- Event-driven LLM coaching cues (workout start, form issue, set/workout completion)
- Local workout history aggregation and table view

## Compatibility Notes (Resolved during setup)
- **Python 3.11** used for stable MediaPipe task runner compatibility
- Pinned `mediapipe==0.10.15`, `protobuf==4.25.9`, `numpy==1.26.4`, `pyarrow<26` to avoid ABI/serialization conflicts
- `load_dotenv()` added to load `GROQ_API_KEY` from `.env`
- Groq model updated to active `openai/gpt-oss-120b`

## Project Structure
```text
Main App/
├── core/               # Base exercise abstractions
├── detectors/          # Exercise-specific angle & form logic
├── ml_models/          # Pose landmarker model (.task)
├── services/
│   ├── auth/           # Login wall
│   ├── coaching/       # Groq LLM, gTTS, voice pipeline
│   ├── config/         # Workout options
│   ├── persistence/    # SQLite repository
│   ├── state/          # Session defaults
│   ├── tracking/       # Metrics sync
│   ├── ui/             # CSS & font loaders
│   └── vision/         # WebRTC video processor
├── static/             # Styles & fonts
├── main.py             # Entry point
└── requirements.txt




Local Setup
bash
cd "Main App"
uv venv --python 3.11
source .venv/bin/activate
uv pip install -r requirements.txt
Create .env inside Main App/:

env
GROQ_API_KEY=your_groq_api_key_here
Run app:

bash
.venv/bin/streamlit run main.py
