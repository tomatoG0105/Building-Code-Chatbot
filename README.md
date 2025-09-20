# 💬 ibcChat

**AI Building Code Assistant** - An intelligent chat application that helps answer questions about the US International Building Code (IBC) and related building regulations using AI-powered semantic search and question answering.

## 🏗️ Overview

ibcChat is a research project that leverages modern AI technologies to make building codes more accessible and understandable. The application combines:

- **Semantic Search**: Uses sentence transformers to find relevant IBC clauses based on meaning, not just keywords
- **Question Answering**: Provides intelligent answers to building code questions using fine-tuned language models
- **Vector Database**: Stores IBC clause embeddings in Qdrant for fast similarity search
- **Modern Web UI**: Clean, responsive interface built with React and Mantine

## 🚀 Features

- **Natural Language Queries**: Ask questions about building codes in plain English
- **Semantic Search**: Find relevant clauses based on meaning and context
- **Intelligent Answers**: Get AI-generated responses with source citations
- **Real-time Health Monitoring**: Backend status indicator in the UI
- **Responsive Design**: Works on desktop and mobile devices
- **Source Attribution**: Each answer includes references to specific IBC clauses

## 🏛️ What is IBC?

The **International Building Code (IBC)** is a comprehensive building code developed by the International Code Council (ICC) that provides minimum regulations for building systems using prescriptive and performance-related provisions. It covers:

- Building classification and occupancy
- Fire safety and protection systems
- Structural design requirements
- Accessibility standards
- Energy efficiency requirements
- And much more...

## 🛠️ Technology Stack

### Backend
- **Python 3.9** - Core runtime
- **Flask** - Web framework
- **Qdrant** - Vector database for semantic search
- **Sentence Transformers** - Embedding generation
- **Transformers/Hugging Face** - Question answering models
- **NumPy/Pandas** - Data processing

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Mantine** - Component library
- **Vite** - Build tool
- **React Query** - Data fetching
- **Axios** - HTTP client

## 📋 Prerequisites

- **Python 3.9+**
- **Node.js 16+**
- **Docker** (for Qdrant vector database)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ibcChat
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Start Qdrant Vector Database

```bash
# Using Docker (recommended)
docker run -p 6333:6333 qdrant/qdrant

# Or using Docker Compose (if you have a docker-compose.yml)
docker-compose up qdrant
```

### 4. Initialize IBC Data

```bash
# Generate embeddings from IBC clauses
python generate_ibc_embeddings.py

# Populate the vector database
python init_ibc_clauses.py
```

### 5. Start the Backend Server

```bash
# From the backend directory
flask run --host=0.0.0.0 --port=5000
```

The backend API will be available at `http://localhost:5000`

### 6. Frontend Setup

```bash
# Navigate to webapp directory (in a new terminal)
cd webapp

# Install dependencies
npm install

# Start development server
npm run dev
```

The web application will be available at `http://localhost:5173`

## 📡 API Endpoints

### Health Check
```
GET /health-check
```
Returns the status of the backend service.

### Search
```
POST /search
Content-Type: application/json

{
  "query": "fire safety requirements for high-rise buildings",
  "topK": 5
}
```
Returns the most similar IBC clauses to the query.

### Question Answering
```
POST /query
Content-Type: application/json

{
  "query": "What are the fire safety requirements for buildings over 10 meters tall?",
  "topK": 5,
  "allAnswers": false
}
```
Returns AI-generated answers based on relevant IBC clauses.

## 🗂️ Project Structure

```
ibcChat/
├── backend/                 # Python Flask backend
│   ├── app/                # Main application code
│   │   ├── question_answer/ # QA service implementation
│   │   ├── config.py       # Configuration settings
│   │   ├── db.py          # Database connections
│   │   └── schema.py      # Request/response schemas
│   ├── data/              # IBC clauses data and embeddings
│   ├── tests/             # Backend tests
│   └── qdrant_storage/    # Vector database storage
├── webapp/                # React frontend
│   ├── src/
│   │   ├── components/    # Reusable UI components
│   │   ├── features/      # Feature-based modules
│   │   ├── lib/          # Utilities and configurations
│   │   └── providers/    # React context providers
│   └── public/           # Static assets
└── README.md             # This file
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd webapp
npm test
```

## 🔧 Configuration

### Backend Configuration (`backend/app/config.py`)

- `QDRANT_HOST`: Qdrant server host (default: localhost)
- `QDRANT_PORT`: Qdrant server port (default: 6333)
- `SENTENCE_MODEL`: Sentence transformer model for embeddings
- `QA_MODEL`: Question answering model

### Frontend Configuration (`webapp/src/config/index.ts`)

- API base URL configuration
- Default query parameters

## 📊 Data

The application uses sample IBC clauses data stored in:

- `backend/data/sample-ibc-clauses.csv` - Original clause data
- `backend/data/sample-ibc-clauses.npy` - Generated embeddings
- `backend/data/test-clauses.json` - Test data for development

## ⚠️ Important Disclaimer

**ibcChat is a research project designed for demonstration purposes.** 

- This application uses sample data and is not a substitute for official IBC documentation
- Always consult official IBC documentation and qualified professionals for compliance
- Use at your own discretion
- The AI-generated answers should be verified against authoritative sources

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **International Code Council (ICC)** for the IBC framework
- **Hugging Face** for pre-trained language models
- **Qdrant** for vector database capabilities
- **Mantine** for the beautiful UI components

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-repo/ibcChat/issues) page
2. Create a new issue with detailed information
3. Include system information and error logs

---

**Made with ❤️ for the building and construction community**