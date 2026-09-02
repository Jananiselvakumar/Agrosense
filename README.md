# AgroSense 🌱

AgroSense is a modern, premium Streamlit application designed for smart agricultural management.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=Jananiselvakumar/Agrosense&branch=main&mainModule=app.py)

---

## 🚀 1-Click Deployment Options

### Option 1: Streamlit Community Cloud (Recommended - Free)
1. Click the **Deploy to Streamlit** badge above or visit [share.streamlit.io](https://share.streamlit.io).
2. Connect your GitHub account and select repository: `Jananiselvakumar/Agrosense`.
3. Set **Main file path** to `app.py` or `agrosense-app.py`.
4. Click **Deploy!**

---

### Option 2: Deploy on Render (Free Web Service)
1. Sign in to [Render.com](https://render.com).
2. Click **New +** -> **Web Service**.
3. Connect your GitHub repository `Jananiselvakumar/Agrosense`.
4. Render will auto-detect `render.yaml` settings. Click **Deploy**.

---

### Option 3: Deploy with Docker / Google Cloud Run / Railway
```bash
# Build the Docker image
docker build -t agrosense .

# Run container locally
docker run -p 8501:8501 agrosense
```

---

## Features
- **📡 Live Dashboard**: Monitor real-time network sensors across greenhouse facilities.
- **📷 Plant Identifier**: Instantly determine crop species and health anomalies using machine vision.
- **🎮 Farm Simulator**: Manage irrigation and nutrient injectors to cultivate crops flawlessly.
- **☀️ Weather Planner**: Cross-reference environmental patterns to foresee crop stress factors.
- **🤖 AI Agronomist Chatbot**: Get quick answers to questions about farm systems and plant diseases.

---

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Jananiselvakumar/Agrosense.git
   cd Agrosense
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```
