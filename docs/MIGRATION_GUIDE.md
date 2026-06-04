# 🔄 Migration Guide: Local → Cloud

This guide helps you migrate from the local Ollama-based setup to the cloud-based Groq setup.

## Summary of Changes

| Component | Before | After |
|---|---|---|
| **LLM** | Local Ollama | Groq API (llama-3.1-70b) |
| **TTS** | KittenTTS | Microsoft Edge TTS |
| **Image Gen** | Gemini (Nano Banana 2) | Pexels API |
| **Deployment** | Local/Manual | GitHub Actions (Automated) |
| **Platforms** | YouTube, Twitter, TikTok, Affiliate, Outreach | YouTube Shorts Only |
| **Cost** | Free (but uses local resources) | Free (Groq + Pexels free tiers) |

## Step 1: Understand New Architecture

### Before (Local)
```
User → main.py → Local Ollama → KittenTTS → Gemini → Selenium → YouTube
                  (Internet)
```

### After (Cloud)
```
GitHub Actions Runner → Groq API → Edge TTS → Pexels API → YouTube OAuth → YouTube
                        (Internet)         (Internet)    (Internet)        (Internet)
```

## Step 2: API Key Migration

### Ollama Keys (No longer needed)
- ❌ Delete: Local Ollama installation
- ❌ Delete: Any local LLM models

### New API Keys (Required)
| Key | Get From | Purpose |
|---|---|---|
| `GROQ_API_KEY` | https://console.groq.com/ | Fast LLM inference |
| `PEXELS_API_KEY` | https://www.pexels.com/api/ | Stock video/images |
| `YOUTUBE_CLIENT_ID` | Google Cloud Console | Upload to YouTube |
| `YOUTUBE_CLIENT_SECRET` | Google Cloud Console | Upload to YouTube |

## Step 3: File Changes

### Files Modified
```
src/llm_provider.py          # Groq instead of Ollama
src/classes/Tts.py           # Edge-TTS instead of KittenTTS
src/config.py                # Added Groq/Pexels/Edge-TTS functions
config.example.json          # Removed TikTok/Twitter/Outreach settings
requirements.txt             # Updated dependencies
.gitignore                   # Added .env security
```

### Files Created
```
.env.example                 # Environment template
.github/workflows/auto-publish.yml  # GitHub Actions workflow
src/cloud_runner.py          # Non-interactive cloud entry point
docs/CLOUD_SETUP.md          # Cloud setup guide
docs/DEPLOYMENT_CHECKLIST.md # Deployment steps
docs/MIGRATION_GUIDE.md      # This file
```

### Files Removed (Functionality)
- ❌ Twitter automation (`src/classes/Twitter.py` - still exists but not used)
- ❌ Affiliate marketing (`src/classes/AFM.py` - still exists but not used)
- ❌ Local outreach (`src/classes/Outreach.py` - still exists but not used)

## Step 4: Configuration Update

### Old config.json Structure (Local)
```json
{
  "ollama_base_url": "http://127.0.0.1:11434",
  "ollama_model": "mistral",
  "firefox_profile": "/path/to/profile",
  "twitter_language": "English",
  "nanobanana2_api_key": "...",
  "tts_voice": "Jasper"
}
```

### New config.json Structure (Cloud)
```json
{
  "verbose": false,
  "headless": true,
  "threads": 4,
  "font": "bold_font.ttf",
  "imagemagick_path": "/usr/bin/convert",
  "nanobanana2_api_key": "..."
}
```

### New .env Structure (Secrets)
```env
GROQ_API_KEY=gsk_...
PEXELS_API_KEY=563492ad6...
YOUTUBE_CLIENT_ID=...
YOUTUBE_CLIENT_SECRET=GOCSPX-...
EDGE_TTS_VOICE=en-US-AriaNeural
GROQ_MODEL=llama-3.1-70b-versatile
```

**Key Difference:** Sensitive credentials now in `.env` (local) or GitHub Secrets (cloud) instead of config.json

## Step 5: Dependency Changes

### Remove These
```bash
pip uninstall -y ollama kittentts yagmail
```

### Add These
```bash
pip install groq edge-tts pexels-api python-dotenv
```

## Step 6: Local Testing

Before deploying to cloud, test locally:

```bash
# 1. Create .env file
cp .env.example .env
# Edit .env with your API keys

# 2. Install new dependencies
pip install -r requirements.txt

# 3. Test each component
python -c "
from config import get_groq_api_key, get_edge_tts_voice
print(f'✓ Groq API Key: {get_groq_api_key()[:10]}...')
print(f'✓ Edge TTS Voice: {get_edge_tts_voice()}')
"

# 4. Test LLM
python -c "
from llm_provider import generate_text
result = generate_text('Say hello in 5 words')
print(f'✓ Groq LLM: {result}')
"

# 5. Test TTS
python -c "
from classes.Tts import TTS
tts = TTS()
tts.synthesize('Test audio', '.mp/test.wav')
print('✓ Edge TTS: Audio generated')
"

# 6. Test Cloud Runner
python src/cloud_runner.py
```

## Step 7: GitHub Deployment

### Option A: Fresh Repository
```bash
# Create new repo
git init
git add .
git commit -m "Initial commit: Cloud Faceless Video Generator"
git remote add origin https://github.com/YOUR_USERNAME/MoneyPrinterV2.git
git push -u origin main
```

### Option B: Existing Repository
```bash
# Update existing repo
git add .
git commit -m "migrate: Local Ollama → Cloud Groq setup"
git push origin main
```

### Add GitHub Secrets
```bash
gh secret set GROQ_API_KEY -b "gsk_..."
gh secret set PEXELS_API_KEY -b "563492..."
gh secret set YOUTUBE_CLIENT_ID -b "...apps.googleusercontent.com"
gh secret set YOUTUBE_CLIENT_SECRET -b "GOCSPX-..."
```

## Step 8: Verify Deployment

### Check Workflow Status
1. Go to GitHub repository
2. Click **Actions** tab
3. See **YouTube Shorts Auto-Publisher** workflow
4. Click to view logs

### Expected First Run
```
✅ Environment verified
✅ Using LLM Model: llama-3.1-70b-versatile
🎬 Starting video generation...
✅ Video generated successfully
📤 Starting YouTube upload...
🎉 WORKFLOW COMPLETED SUCCESSFULLY!
```

## Common Issues & Solutions

### Issue: "ImportError: No module named 'ollama'"
**Solution:** Old code still importing Ollama. Update `llm_provider.py` to use Groq.

### Issue: "GROQ_API_KEY not set"
**Solution:** 
- Local: Add to `.env` file
- Cloud: Add to GitHub Secrets

### Issue: "Edge TTS not found"
**Solution:** `pip install edge-tts`

### Issue: "Pexels API returns 401"
**Solution:** Check `PEXELS_API_KEY` is correct in `.env` or GitHub Secrets

### Issue: YouTube upload fails
**Solution:**
- Verify `YOUTUBE_CLIENT_ID` and `YOUTUBE_CLIENT_SECRET` are correct
- Run `scripts/preflight_local.py` to test connectivity

## Rollback Plan

If you need to go back to local Ollama setup:

```bash
# Restore old files
git revert HEAD~5..HEAD

# Reinstall old dependencies
pip install ollama kittentts

# Restore old config
cp config.old.json config.json

# Run local setup
bash scripts/setup_local.sh
```

## Performance Comparison

| Metric | Local Ollama | Cloud Groq |
|---|---|---|
| **Script Generation Time** | 2-5 min | 30-60 sec ⚡ |
| **Cost** | Free (GPU/CPU) | Free tier (millions tokens/month) |
| **Uptime** | 99% (your machine) | 99.9% (Groq infrastructure) |
| **Maintenance** | Manual (install models) | Zero (API managed) |
| **Automation** | Manual cron setup | GitHub Actions (built-in) |

## Next Steps

1. [ ] Review [CLOUD_SETUP.md](docs/CLOUD_SETUP.md)
2. [ ] Complete [DEPLOYMENT_CHECKLIST.md](docs/DEPLOYMENT_CHECKLIST.md)
3. [ ] Test locally with `python src/cloud_runner.py`
4. [ ] Deploy to GitHub
5. [ ] Monitor first automated run
6. [ ] Verify video on YouTube

---

**Need help?** Check [CLOUD_SETUP.md](docs/CLOUD_SETUP.md) troubleshooting section or open an issue.
