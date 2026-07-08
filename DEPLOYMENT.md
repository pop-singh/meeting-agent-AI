# 🚀 Free Deployment Guide

## Option 1: Streamlit Community Cloud (Recommended) ⭐

**Completely FREE with custom domain**

### Steps:
1. **Create GitHub Repository**
   - Push this code to your GitHub account
   - Make sure it's public (required for free tier)

2. **Get Google Gemini API Key**
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with Google account
   - Click "Create API Key" 
   - Copy the key (keep it safe!)

3. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Main file: `app.py`
   - Click "Advanced settings"
   - Add secrets:
     ```toml
     GOOGLE_API_KEY = "your_actual_api_key_here"
     ```

4. **Launch!** 
   - Your app will be live at: `https://your-app-name.streamlit.app`
   - Auto-updates when you push to GitHub
   - Free SSL certificate included

---

## Option 2: Hugging Face Spaces 🤗

**FREE with GPU options**

### Steps:
1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Choose "Streamlit" as SDK
4. Upload all project files
5. Add your `GOOGLE_API_KEY` in Space settings > Repository secrets
6. Your app will be at: `https://huggingface.co/spaces/username/space-name`

---

## Option 3: Railway 🚂

**FREE tier with database included**

### Steps:
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" > "Deploy from GitHub repo"
4. Select your repository
5. Add environment variables:
   - `GOOGLE_API_KEY`: Your API key
6. Railway provides free MySQL database if needed
7. Your app gets a custom domain: `https://your-app.up.railway.app`

---

## Option 4: Render 🎨

**FREE with custom domain**

### Steps:
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click "New" > "Web Service"
4. Connect your repository
5. Build Command: `pip install -r requirements.txt`
6. Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
7. Add environment variable: `GOOGLE_API_KEY`
8. Deploy! Gets domain like: `https://your-app.onrender.com`

---

## 💡 Pro Tips

### For better performance:
- Pin exact package versions in `requirements.txt`
- Use `streamlit run app.py --server.enableXsrfProtection false` for some platforms
- Add `.streamlit/config.toml` with custom settings

### For database features:
- **Railway**: Includes free MySQL database
- **PlanetScale**: Free MySQL-compatible database
- **Supabase**: Free PostgreSQL (requires db.py modification)

### Security:
- Never commit API keys to GitHub
- Use secrets/environment variables only
- Keep your repository public for free tiers

---

## 🆘 Troubleshooting

**App won't start?**
- Check Python version (3.8+ required)
- Verify all packages in `requirements.txt`
- Check logs in deployment platform

**API errors?**
- Verify your Google API key is valid
- Check quota limits in Google Console
- Ensure API key has Generative AI access

**Database connection fails?**
- App works without database (just disables history features)
- Check MySQL connection details
- Test connection locally first

---

## 📊 Usage Limits (Free Tiers)

| Platform | Compute | Storage | Bandwidth | Custom Domain |
|----------|---------|---------|-----------|---------------|
| Streamlit Cloud | 1GB RAM | 800MB | Unlimited | ✅ |
| Hugging Face | 2GB RAM | 50GB | Unlimited | ❌ |
| Railway | 512MB RAM | 1GB | 100GB/month | ✅ |
| Render | 512MB RAM | 10GB | 100GB/month | ✅ |

**Recommended**: Start with **Streamlit Community Cloud** - it's the easiest and most reliable for Streamlit apps!