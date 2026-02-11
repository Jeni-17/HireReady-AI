# 🎯 HireReady AI  

HireReady AI is an AI-powered mock interview platform designed to simulate real-world job interviews. It evaluates resumes, generates tailored questions, analyzes spoken answers, and provides structured feedback with performance scoring.

---

## 🌟 Key Features  

- **Smart Resume Processing**  
  Upload your resume (PDF) and automatically extract important highlights.

- **Role-Specific Question Generation**  
  Questions are dynamically created using your resume and job description.

- **Voice-Based Answering System**  
  Speak your answers naturally — the system converts speech to text and evaluates it.

- **Interactive Chat Interface**  
  Clean, conversational UI showing the full interview flow.

- **Answer Evaluation & Scoring**  
  Each response receives a score and detailed feedback.

- **Comprehensive Interview Report**  
  Get an overall performance score and full session summary.

---

## 🚀 How It Works  

### 1️⃣ Initial Setup  

- Upload your resume (PDF format)  
- Paste the job description  
- Optionally select:
  - Number of questions  
  - AI interviewer voice  
- Click **Submit** to process your details  

---

### 2️⃣ Interview Session  

- Click **Start Interview**  
- The AI greets you and begins asking questions  
- Questions are delivered with text-to-speech  
- Record your answer using the built-in audio recorder  
  ⚠ Recommended: Use Google Chrome browser  
- Your response is transcribed and evaluated  
- The next question adapts based on your previous answer  

---

### 3️⃣ Final Evaluation  

After completing the selected number of questions:

- View individual answer scores (0–10)  
- Read personalized feedback  
- See your overall interview rating  
- Access complete conversation history  

---

## 💎 Why Choose HireReady AI?  

- Adaptive questioning based on your answers  
- Realistic interview-style interaction  
- Detailed feedback for skill improvement  
- Modern and intuitive chat interface  
- Complete transcript and scoring breakdown  

---

## 📋 Requirements  

Before running the application, ensure you have:

- Stable internet connection  
- Microphone access enabled  
- Resume in PDF format  
- Job description text  
- LLM API Key  
  - Supported providers via LiteLLM:  
    https://docs.litellm.ai/docs/providers  
  - Configure `LLM_MODEL` inside `.env`  
  - Update API key variable depending on your provider  

- Speech-to-Text API Key (Speechmatics recommended)  
  https://www.speechmatics.com/

---

## 🎨 Interface Overview  

HireReady AI provides a conversational layout:

- **AI messages** appear on the left  
- **Your responses** appear on the right  
- **Progress tracker** shows current question number  
- **Audio recorder** for voice input  

---

## 📊 Scoring Structure  

Each answer includes:

- Score from 0–10  
- Written evaluation  
- Suggestions for improvement  

Final results include:

- Overall interview score  
- Question-by-question breakdown  
- Full transcript  
- Personalized recommendations  

---

## 💻 Running Locally  

1. Clone the repository  
2. Create a virtual environment  
3. Install required dependencies  
4. Add environment variables using `.env.example`  
5. Run the Streamlit application  

```bash
streamlit run app.py
