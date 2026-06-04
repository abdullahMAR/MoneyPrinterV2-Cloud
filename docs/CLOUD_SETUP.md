# 🚀 Cloud Faceless Video Generator - Setup Guide

## Objective
Transform MoneyPrinterV2 into a fully automated, cloud-based **YouTube Shorts Generator** with:
- ✅ **Groq API** for fast LLM inference (llama-3.1-70b-versatile)
- ✅ **Pexels API** for free stock video/images
- ✅ **Edge TTS** for natural voiceovers
- ✅ **YouTube OAuth** for direct publishing
- ✅ **GitHub Actions** for daily automated publishing

---

## 📋 Prerequisites

### Local Requirements (for testing)
- Python 3.12+
- FFmpeg
- ImageMagick
- Git

### Cloud Requirements (GitHub)
- GitHub repository with Actions enabled
- GitHub Secrets configured

---

## 🔧 Step 1: Environment Variables Setup

### 1.1 Create `.env` file locally

```bash
cp .env.example .env
```

### 1.2 Fill in your credentials in `.env`:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
PEXELS_API_KEY=563492ad6f91700011000001xxxxxxxxxxx
YOUTUBE_CLIENT_ID=xxxxxxxxxxxx-xxxxxxxxxxxxxxxxxxxxxxxx.apps.googleusercontent.com
YOUTUBE_CLIENT_SECRET=GOCSPX-xxxxxxxxxxxxxxxxxxxxx
EDGE_TTS_VOICE=en-US-AriaNeural
GROQ_MODEL=llama-3.1-70b-versatile
```

### 1.3 Get Your API Keys

#### **Groq API Key**
1. Go to https://console.groq.com/
2. Sign up or login
3. Create an API key
4. Copy the key to `.env`

#### **Pexels API Key**
1. Go to https://www.pexels.com/api/
2. Sign up
3. Create API key
4. Copy to `.env`

#### **YouTube OAuth Credentials**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable YouTube Data API v3
4. Create OAuth 2.0 Desktop Application credentials
5. Download JSON → save as `client_secrets.json`
6. Extract `client_id` and `client_secret` to `.env`

---

## 🔐 Step 2: GitHub Secrets Configuration

### 2.1 Add Secrets to GitHub Repository

Go to your repository → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

Add the following secrets:

| Secret Name | Value | Where to get |
|---|---|---|
| `GROQ_API_KEY` | Your Groq API key | https://console.groq.com/ |
| `PEXELS_API_KEY` | Your Pexels API key | https://www.pexels.com/api/ |
| `YOUTUBE_CLIENT_ID` | From client_secrets.json | Google Cloud Console |
| `YOUTUBE_CLIENT_SECRET` | From client_secrets.json | Google Cloud Console |

### 2.2 Verify Secrets Are Set

```bash
# Local test (do NOT commit .env to GitHub!)
echo "Testing Groq API..."
python -c "from config import get_groq_api_key; print(f'✓ API Key loaded: {get_groq_api_key()[:20]}...')"
```

---

## 💾 Step 3: Local Installation & Testing

### 3.1 Setup Local Environment

```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/MoneyPrinterV2.git
cd MoneyPrinterV2

# Create Python virtual environment
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3.2 Install System Dependencies

**macOS:**
```bash
brew install ffmpeg imagemagick
```

**Ubuntu/Linux:**
```bash
sudo apt-get install ffmpeg imagemagick libmagickwand-dev
```

**Windows:**
```powershell
# Using Chocolatey
choco install ffmpeg imagemagick
```

### 3.3 Test Configuration

```bash
# Verify all components
python scripts/preflight_local.py

# Test Groq LLM
python -c "
from llm_provider import generate_text
result = generate_text('Tell me a fun fact about YouTube in 1 sentence.')
print(f'✓ Groq LLM works: {result}')
"

# Test Edge TTS
python -c "
from classes.Tts import TTS
tts = TTS()
tts.synthesize('Testing text to speech', '.mp/test.wav')
print('✓ Edge TTS works')
"
```

---

## 🎬 Step 4: Manual Video Generation (Local)

```bash
# Start interactive menu
python src/main.py

# Follow prompts:
# 1. Select 'YouTube Shorts Automater'
# 2. Create or select account
# 3. Generate video
# 4. Upload to YouTube
```

---

## ⚙️ Step 5: GitHub Actions Workflow Setup

### 5.1 Workflow File Location
The workflow file is already created at:
```
.github/workflows/auto-publish.yml
```

### 5.2 What the Workflow Does

- **Trigger:** Daily at 9:00 AM UTC (configurable)
- **Steps:**
  1. Checkout repository
  2. Install Python 3.12
  3. Install system dependencies (FFmpeg, ImageMagick)
  4. Create `.env` from GitHub Secrets
  5. Install Python packages
  6. Generate YouTube Shorts video
  7. Upload to YouTube
  8. Upload artifacts for debugging

### 5.3 Customize Schedule

Edit `.github/workflows/auto-publish.yml`:

```yaml
on:
  schedule:
    # Change this cron expression
    - cron: '0 9 * * *'  # 9 AM UTC daily
    # Examples:
    # - cron: '0 */6 * * *'  # Every 6 hours
    # - cron: '0 8-22 * * *'  # Every hour from 8 AM to 10 PM
```

---

## 🚀 Step 6: Deploy to GitHub Actions

### 6.1 Push to GitHub

```bash
# Make sure .env is in .gitignore
echo ".env" >> .gitignore

# Commit and push
git add .
git commit -m "feat: Cloud Faceless Video Generator with Groq + GitHub Actions"
git push origin main
```

### 6.2 Verify Workflow Execution

1. Go to GitHub repository
2. Click **Actions** tab
3. See **YouTube Shorts Auto-Publisher** workflow
4. Watch logs in real-time

### 6.3 Manual Trigger

Go to **Actions** → **YouTube Shorts Auto-Publisher** → **Run workflow** → **Run workflow**

---

## 🔍 Troubleshooting

### Issue: "GROQ_API_KEY not set"
- [ ] Verify secret is added in GitHub Settings
- [ ] Check `.env` file has correct key (local testing)
- [ ] Restart workflow after adding secrets

### Issue: "FFmpeg not found"
- [ ] Ubuntu/Linux: `sudo apt-get install ffmpeg`
- [ ] macOS: `brew install ffmpeg`
- [ ] Windows: `choco install ffmpeg` or download from https://ffmpeg.org/download.html

### Issue: "ImageMagick policy.xml blocks PDF"
- The workflow automatically fixes this with:
  ```bash
  sudo sed -i '/PDF/s/^//' /etc/ImageMagick-6/policy.xml
  ```

### Issue: "YouTube upload fails"
- [ ] Verify `YOUTUBE_CLIENT_ID` and `YOUTUBE_CLIENT_SECRET` are correct
- [ ] Check YouTube channel has no upload restrictions
- [ ] Verify video metadata is valid

### Issue: Workflow timeout (45 minutes)
- Video generation takes ~20-30 minutes
- If consistently timing out, increase `timeout-minutes` in workflow
- Or reduce video quality/duration in config

---

## 📊 Monitoring & Maintenance

### Check Workflow Status
```bash
# View workflow history
gh run list --workflow=auto-publish.yml

# Check latest run
gh run view --log
```

### View Generated Videos
GitHub Actions automatically uploads outputs to **Artifacts**:
1. Go to workflow run
2. Click **Artifacts** section
3. Download `video-output-*` ZIP

### Update Dependencies
```bash
# Check for outdated packages
pip list --outdated

# Update requirements
pip install --upgrade groq edge-tts pexels-api
pip freeze > requirements.txt
git push
```

---

## 🎯 LLM Model Switching

Change the model used by editing `.env`:

| Model | Speed | Quality | Use Case |
|---|---|---|---|
| `llama-3.1-70b-versatile` | Medium | Excellent | Default - best balance |
| `llama-3.1-8b-instant` | Fast | Good | Faster, fewer tokens |
| `mixtral-8x7b-32768` | Medium | Good | Alternative |

---

## 📝 Configuration Reference

### config.json (Cloud-optimized)
```json
{
  "verbose": false,
  "headless": true,
  "threads": 4,
  "nanobanana2_api_key": "YOUR_GEMINI_KEY",
  "font": "bold_font.ttf"
}
```

### .env Variables
```env
GROQ_API_KEY=...
PEXELS_API_KEY=...
YOUTUBE_CLIENT_ID=...
YOUTUBE_CLIENT_SECRET=...
EDGE_TTS_VOICE=en-US-AriaNeural  # Other voices available
GROQ_MODEL=llama-3.1-70b-versatile
HEADLESS=true
VERBOSE=false
```

---

## 🔗 Useful Links

- [Groq Console](https://console.groq.com/)
- [Pexels API](https://www.pexels.com/api/)
- [YouTube API](https://developers.google.com/youtube/v3)
- [Edge TTS Voices](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
- [GitHub Actions Docs](https://docs.github.com/en/actions)

---

## ✅ Checklist

- [ ] Groq API Key obtained and added to `.env`
- [ ] Pexels API Key obtained and added to `.env`
- [ ] YouTube OAuth credentials obtained
- [ ] All GitHub Secrets configured
- [ ] Local installation tested successfully
- [ ] `.github/workflows/auto-publish.yml` committed
- [ ] `.env` added to `.gitignore`
- [ ] First workflow run triggered and monitored
- [ ] Generated video verified on YouTube channel

---

**Next Steps:** Run your first automated YouTube Shorts generation! 🎉
