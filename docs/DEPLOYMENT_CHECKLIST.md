# ✅ Cloud Deployment Checklist

Complete this checklist to deploy your Faceless Video Generator to GitHub Actions.

## 📋 Pre-Deployment (Local Setup)

### Environment Variables
- [ ] Created `.env` file from `.env.example`
- [ ] Added `GROQ_API_KEY` to `.env`
- [ ] Added `PEXELS_API_KEY` to `.env`
- [ ] Added `YOUTUBE_CLIENT_ID` to `.env`
- [ ] Added `YOUTUBE_CLIENT_SECRET` to `.env`
- [ ] Verified `.env` is listed in `.gitignore`

### Local Installation
- [ ] Python 3.12+ installed
- [ ] Virtual environment created: `python3.12 -m venv venv`
- [ ] Virtual environment activated: `source venv/bin/activate`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] System dependencies installed:
  - [ ] FFmpeg
  - [ ] ImageMagick
  - [ ] Firefox (for Selenium)

### Local Testing
- [ ] Preflight check passed: `python scripts/preflight_local.py`
- [ ] Groq LLM test passed:
  ```python
  python -c "from llm_provider import generate_text; print(generate_text('Hello'))"
  ```
- [ ] Edge TTS test passed:
  ```python
  python -c "from classes.Tts import TTS; TTS().synthesize('test', '.mp/test.wav')"
  ```
- [ ] Video generation tested locally (optional but recommended)

## 🔐 GitHub Configuration

### Repository Settings
- [ ] Repository is on GitHub
- [ ] GitHub Actions enabled in repository
- [ ] Branch protection rules configured (optional)

### GitHub Secrets
Navigate to **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

- [ ] Added secret: `GROQ_API_KEY`
  - [ ] Value is correct (starts with `gsk_`)
  - [ ] No extra spaces or quotes
  
- [ ] Added secret: `PEXELS_API_KEY`
  - [ ] Value is correct
  - [ ] No extra spaces or quotes
  
- [ ] Added secret: `YOUTUBE_CLIENT_ID`
  - [ ] Value is correct (ends with `.apps.googleusercontent.com`)
  - [ ] Copied from client_secrets.json
  
- [ ] Added secret: `YOUTUBE_CLIENT_SECRET`
  - [ ] Value is correct (starts with `GOCSPX-`)
  - [ ] Copied from client_secrets.json

## 📦 Code Deployment

### Workflow File
- [ ] `.github/workflows/auto-publish.yml` exists
- [ ] Workflow file has correct Python version: `3.12`
- [ ] Workflow schedule is set correctly (current: 9 AM UTC daily)
- [ ] FFmpeg installation included
- [ ] ImageMagick installation included
- [ ] Firefox installation included

### Configuration Files
- [ ] `config.example.json` updated with cloud settings
- [ ] `requirements.txt` updated:
  - [ ] `groq` package included
  - [ ] `edge-tts` package included
  - [ ] `pexels-api` package included
  - [ ] `python-dotenv` package included
  - [ ] `ollama` removed
  - [ ] `kittentts` removed
  - [ ] Other TTS packages removed

### Code Changes
- [ ] `src/config.py` updated:
  - [ ] `load_dotenv()` call added
  - [ ] `get_groq_api_key()` function added
  - [ ] `get_groq_model()` function added
  - [ ] `get_pexels_api_key()` function added
  - [ ] `get_edge_tts_voice()` function added
  
- [ ] `src/llm_provider.py` replaced:
  - [ ] Uses Groq API instead of Ollama
  - [ ] Imports from `groq` module
  - [ ] `list_models()` returns Groq models
  - [ ] `generate_text()` uses Groq API
  
- [ ] `src/classes/Tts.py` replaced:
  - [ ] Uses `edge-tts` instead of KittenTTS
  - [ ] Async implementation with `asyncio`
  - [ ] `synthesize()` method works
  
- [ ] `src/cloud_runner.py` created:
  - [ ] Non-interactive video generation and upload
  - [ ] Called from GitHub Actions workflow

### Documentation
- [ ] `docs/CLOUD_SETUP.md` created with:
  - [ ] API key acquisition instructions
  - [ ] Local setup guide
  - [ ] GitHub Secrets configuration
  - [ ] Troubleshooting section
  - [ ] Monitoring guide

## 🚀 Deployment Steps

### Git Preparation
```bash
# Before committing, verify:
- [ ] .env file is NOT staged: `git status | grep .env`
- [ ] client_secrets.json is NOT staged
- [ ] Only necessary files are staged
```

### Commit & Push
```bash
# 1. Stage changes
git add .

# 2. Verify no secrets are staged
git diff --cached | grep -i "api_key\|secret\|password"  # Should return nothing

# 3. Commit
git commit -m "feat: Cloud Faceless Video Generator

- Swap Ollama -> Groq API (llama-3.1-70b)
- Swap KittenTTS -> Edge-TTS
- Add Pexels API integration
- Create GitHub Actions workflow
- Add cloud_runner.py for CI/CD
- YouTube Shorts focus (no TikTok/Twitter)"

# 4. Push to GitHub
git push origin main
```

## ✨ Workflow Verification

### First Run
- [ ] Go to repository → **Actions** tab
- [ ] See **YouTube Shorts Auto-Publisher** workflow
- [ ] Workflow should be **queued** or **in progress**
- [ ] Monitor logs in real-time

### Expected Log Output
```
✅ Environment verified
✅ Using LLM Model: llama-3.1-70b-versatile
✅ All required environment variables found
✅ Created cloud account: [uuid]
🎬 Starting video generation...
📝 Generating video script...
✅ Video generated successfully
📤 Starting YouTube upload...
🎉 WORKFLOW COMPLETED SUCCESSFULLY!
```

### Troubleshooting First Run
If workflow fails:
1. [ ] Check **Actions** tab for error message
2. [ ] Verify all 4 GitHub Secrets are set correctly
3. [ ] Click on failed run → **Logs** to view full output
4. [ ] Review [CLOUD_SETUP.md](docs/CLOUD_SETUP.md) troubleshooting section

## 📊 Post-Deployment Monitoring

### Daily Checks (First Week)
- [ ] Check GitHub Actions daily for success/failure
- [ ] Verify video appears on YouTube within 24 hours
- [ ] Check video metadata (title, description, tags)
- [ ] Monitor video performance (views, engagement)

### Weekly Reviews
- [ ] Review workflow run times (should be 30-40 minutes)
- [ ] Check for any pattern of failures
- [ ] Verify artifact cleanup is working
- [ ] Monitor YouTube channel analytics

### Monthly Maintenance
- [ ] Update Groq model if newer versions released
- [ ] Review and update video scripts/niches
- [ ] Check for API updates:
  - [ ] Groq API changes
  - [ ] Pexels API changes
  - [ ] YouTube API changes
- [ ] Review GitHub Actions usage (free tier: 2,000 min/month)

## 🔒 Security Best Practices

- [ ] `.env` file is in `.gitignore` (verify: `cat .gitignore | grep .env`)
- [ ] Never commit API keys or secrets
- [ ] GitHub Secrets are marked as "Cannot be viewed"
- [ ] Use separate YouTube account for bot if desired
- [ ] Rotate API keys regularly (recommended: every 90 days)
- [ ] Monitor API usage:
  - [ ] Groq Dashboard: https://console.groq.com/
  - [ ] Pexels: Check API quota
  - [ ] YouTube: Monitor API quota

## 📞 Support Resources

### Documentation
- [Cloud Setup Guide](docs/CLOUD_SETUP.md)
- [Configuration Guide](docs/Configuration.md)
- [YouTube Integration Guide](docs/YouTube.md)

### External APIs
- [Groq Console](https://console.groq.com/)
- [Pexels API Docs](https://www.pexels.com/api/)
- [YouTube API Docs](https://developers.google.com/youtube/v3)
- [Edge TTS Voices](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support)

### GitHub Actions
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Workflow Syntax](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)

---

## ✅ Final Verification

Before considering deployment complete:

1. [ ] Local tests passing
2. [ ] All GitHub Secrets configured
3. [ ] Workflow file deployed
4. [ ] Code changes committed and pushed
5. [ ] First workflow run completed
6. [ ] Video generated and uploaded to YouTube
7. [ ] Logs reviewed and no errors
8. [ ] Documentation reviewed

🎉 **Congratulations! Your Cloud Faceless Video Generator is now live!**

Next scheduled run: Check your GitHub Actions schedule or manually trigger another test run.
