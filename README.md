# Meeting Intelligence Agent 📋

An AI-powered meeting minutes generator that transforms raw transcripts into structured, actionable insights using Google Gemini AI.

## ✨ Features

- **Smart Analysis**: Automatically extracts summaries, key points, decisions, and action items
- **Multi-format Support**: Text input or PDF file upload
- **Advanced Analytics**: Speaker analysis, sentiment tracking, word clouds
- **Customizable Output**: Multiple languages, tones, and summary lengths
- **Database Integration**: Optional MySQL storage for meeting history
- **RAG Context**: Uses past meetings to provide better analysis

## 🚀 Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

## 🛠️ Setup & Deployment

### Option 1: Streamlit Community Cloud (Recommended)

1. **Fork this repository** to your GitHub account
2. **Get a Google Gemini API key** from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub account
   - Select your forked repository
   - Add your `GOOGLE_API_KEY` in the secrets section
4. **Your app will be live** at `https://your-app-name.streamlit.app`

### Option 2: Local Development

```bash
# Clone the repository
git clone <your-repo-url>
cd meeting-agent

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY

# Run the app
streamlit run app.py
```

### Option 3: Other Free Platforms

- **Hugging Face Spaces**: Create a new Streamlit space and upload files
- **Railway**: Connect GitHub and deploy with automatic HTTPS
- **Render**: Free tier with GitHub integration

## 📋 Configuration

### Required
- `GOOGLE_API_KEY`: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)

### Optional (for history features)
- MySQL database credentials (local or cloud like Railway, PlanetScale)

## 🎯 Usage

1. **Upload Content**: Paste transcript or upload PDF
2. **Configure Settings**: Adjust language, tone, and analysis options
3. **Generate**: Click "Generate Minutes + Analytics"
4. **Export**: Download as Markdown or view analytics dashboard

## 📊 Sample Output

The app generates:
- Executive summary
- Discussion topics
- Key points with sentiment
- Decisions made
- Action items with priorities
- Next steps
- Speaker analysis
- Word frequency analysis

## 🔧 Tech Stack

- **Frontend**: Streamlit
- **AI/ML**: Google Gemini, LangChain, ChromaDB
- **Database**: MySQL (optional)
- **Processing**: PDFMiner, Python

## 📄 License

MIT License - see LICENSE file for details

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 💡 Tips

- Use clear speaker labels in transcripts for better analysis
- Enable MySQL for meeting history and context features
- Try different AI models if quota limits are reached
- Adjust chunk size for very long transcripts

---

**Need help?** Open an issue or check the [documentation](https://docs.streamlit.io/streamlit-community-cloud).