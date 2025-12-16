# MIKA - Mental Support Bot 🤖💙

A voice-based emotional support chatbot powered by AI, built as a thesis project. MIKA (Mental support chatbot with Intelligent Knowledge and Assistance) provides empathetic conversations in Indonesian language, with crisis detection and professional knowledge from mental health journals.

## 🎯 Features

- **Voice-First Interface**: Talk to MIKA using your voice with automatic speech recognition
- **Intelligent Responses**: Powered by Google Gemini 2.0 Flash for natural, empathetic conversations
- **Emotion Analysis**: Detects and responds to user emotions (happy, sad, anxious, etc.)
- **Intent Classification**: Understands user intents (greeting, seeking support, sharing story, etc.)
- **Crisis Detection**: Automatically detects crisis keywords and provides emergency hotline information
- **Knowledge Base**: RAG system with ChromaDB for retrieving relevant information from mental health journals
- **Text-to-Speech**: Natural voice responses using ElevenLabs
- **Conversation Memory**: Maintains conversation history for context-aware responses
- **User Authentication**: Secure login/register with JWT tokens

## 🏗️ Architecture

### Tech Stack

**Frontend:**
- React 18 with TypeScript
- Vite for build tooling
- TailwindCSS for styling
- Axios for API calls
- React Router for navigation
- Lucide React for icons

**Backend:**
- Python 3.9-3.11
- FastAPI for REST API
- Motor (async MongoDB driver)
- ChromaDB for vector database
- LangChain for RAG
- Google Gemini AI for LLM
- ElevenLabs for TTS
- NLTK for text processing

**Database:**
- MongoDB for user data and conversations
- ChromaDB for vector embeddings and RAG

### System Flow

```
User Input (Voice/Text)
    ↓
Speech-to-Text (Browser API / ElevenLabs)
    ↓
NLP Pipeline
├── Preprocessing
├── Intent Classification
├── Emotion Analysis
└── Crisis Detection
    ↓
RAG System (if needed)
├── Query Vector DB
└── Retrieve Relevant Context
    ↓
LLM (Gemini)
├── Generate Context-Aware Response
└── Apply Crisis Protocol (if needed)
    ↓
Text-to-Speech (ElevenLabs)
    ↓
User Output (Voice + Text)
```

## 🚀 Installation

See [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed instructions.

### Quick Start

**Prerequisites:**
- Python 3.9-3.11
- Node.js 20.19+
- MongoDB
- Gemini API Key
- ElevenLabs API Key

**Backend:**
```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # Edit with your API keys
python run.py
```

**Frontend:**
```bash
cd frontend
npm install
cp .env.example .env  # Edit if needed
npm run dev
```

Open http://localhost:5173 in your browser.

## 📁 Project Structure

```
mika-mental-support-bot/
├── backend/
│   ├── app/
│   │   ├── models/          # Data models
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── database/        # DB connections
│   │   └── utils/           # Helper functions
│   ├── data/
│   │   ├── pdfs/            # Knowledge base journals
│   │   └── chroma_db/       # Vector database
│   ├── requirements.txt
│   └── run.py
│
└── frontend/
    ├── src/
    │   ├── components/      # React components
    │   ├── contexts/        # React contexts
    │   ├── hooks/           # Custom hooks
    │   ├── services/        # API services
    │   ├── types/           # TypeScript types
    │   └── utils/           # Utilities
    ├── package.json
    └── vite.config.ts
```

## 🔑 Environment Variables

### Backend (.env)
```env
MONGODB_URI=mongodb://localhost:27017/mika_db
SECRET_KEY=your-secret-key-here
GEMINI_API_KEY=your-gemini-api-key
ELEVENLABS_API_KEY=your-elevenlabs-api-key
ELEVENLABS_VOICE_ID=21m00Tcm4TlvDq8ikWAM
CORS_ORIGINS=http://localhost:5173
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

## 📚 API Documentation

Once the backend is running, visit:
- API Docs: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc

### Key Endpoints

**Authentication:**
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user
- `POST /auth/logout` - Logout user

**Chat:**
- `POST /chat/message` - Send message and get response
- `GET /chat/history` - Get conversation history
- `DELETE /chat/history` - Clear conversation history

**Voice:**
- `POST /voice/speech-to-text` - Convert speech to text
- `POST /voice/text-to-speech` - Convert text to speech

## 🧪 Testing

### Manual Testing

1. **Register/Login**: Create account and login
2. **Normal Conversation**: Ask general questions
3. **Emotion Detection**: Express different emotions
4. **Crisis Detection**: Use crisis keywords (carefully)
5. **Voice Recording**: Test microphone input
6. **Knowledge Base**: Ask questions related to your PDF journals

### Crisis Keywords (Indonesian)
- "aku ingin bunuh diri"
- "rasanya ingin mati"
- "tidak tahan lagi"
- "ingin mengakhiri hidup"

⚠️ **Important**: These are for testing only. System will provide crisis hotlines.

## 🔒 Security

- JWT-based authentication
- Password hashing with bcrypt
- CORS protection
- Input validation
- Environment variable protection
- No storing of sensitive data in logs

## 🌟 Key Components

### NLP Pipeline
- **Text Preprocessing**: Cleaning and normalization
- **Intent Classification**: Rule-based with keyword matching
- **Emotion Analysis**: Multi-emotion detection with confidence scores
- **Crisis Detection**: Keyword-based safety system

### RAG System
- **Vector Database**: ChromaDB with cosine similarity
- **Document Loading**: PyPDF for journal extraction
- **Chunking Strategy**: Recursive character splitter (1000 chars, 200 overlap)
- **Retrieval**: Top-3 most relevant contexts

### LLM Integration
- **Model**: Gemini 2.0 Flash (or 2.5 Flash Experimental)
- **Context Window**: Includes system prompt, RAG context, conversation history
- **Safety Settings**: Configured for mental health support
- **Temperature**: 0.7 for balanced creativity/consistency

## 🎓 Thesis Context

This project demonstrates:
1. **NLP Techniques**: Intent classification, emotion analysis, text preprocessing
2. **RAG Implementation**: Vector database, semantic search, context retrieval
3. **LLM Integration**: Prompt engineering, context management
4. **Full-Stack Development**: React frontend, FastAPI backend, MongoDB
5. **Voice Interface**: Real-time recording, silence detection
6. **Crisis Management**: Ethical AI, safety protocols

## 📝 Future Improvements

- [ ] Implement actual STT using ElevenLabs or Whisper
- [ ] Add 3D avatar animation
- [ ] Multi-language support
- [ ] Advanced emotion recognition using transformers
- [ ] Session analytics and insights
- [ ] Export conversation transcripts
- [ ] Mobile app version
- [ ] Integration with professional counselor network

## 🤝 Contributing

This is a thesis project, but feedback and suggestions are welcome!

## 📄 License

MIT License - See LICENSE file for details

## 👨‍💻 Author

Created as part of a thesis project on AI-powered mental health support systems.

## 🙏 Acknowledgments

- Google Gemini AI for language model
- ElevenLabs for voice synthesis
- ChromaDB for vector database
- FastAPI and React communities
- Mental health professionals for guidance

## 📞 Emergency Contacts (Indonesia)

If you're in crisis, please reach out:
- **119 ext 8** - Layanan Kesehatan Mental 24 Jam
- **021-500-454** - Jakarta Crisis Center
- **0811-1114-336** - LSM Jangan Bunuh Diri

---

**Note**: This is an educational project and should not replace professional mental health services. If you're experiencing a mental health crisis, please contact a qualified professional or emergency services.