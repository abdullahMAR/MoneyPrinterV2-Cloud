# 🚀 Quick Start Guide - Cloud Faceless Video Generator

## 5-Minute Setup

### 1. Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/MoneyPrinterV2.git
cd MoneyPrinterV2
```

### 2. Get API Keys (5-10 minutes)

**Groq API Key:**
- Go to https://console.groq.com/
- Sign up → Create API Key
- Copy key (starts with `gsk_`)

**Pexels API Key:**
- Go to https://www.pexels.com/api/
- Sign up → Create API Key
- Copy key

**YouTube OAuth:**
- Go to https://console.cloud.google.com/
- Create project → Enable YouTube API v3
- Create OAuth 2.0 credentials
- Download JSON
- Extract: `client_id` and `client_secret`

### 3. Configure GitHub Secrets
In your GitHub repository:
- **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

Add these 4 secrets:
```
GROQ_API_KEY = gsk_...
PEXELS_API_KEY = 563492...
YOUTUBE_CLIENT_ID = ...apps.googleusercontent.com
YOUTUBE_CLIENT_SECRET = GOCSPX-...
```

### 4. Push Code
```bash
git add .
git commit -m "Setup cloud video generator"
git push origin main
```

### 5. Test Locally (Optional)
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env with your keys
cp .env.example .env
# Edit .env with your API keys

python src/cloud_runner.py
```

### 6. Check GitHub Actions
- Go to **Actions** tab
- See **YouTube Shorts Auto-Publisher**
- Workflow runs daily at 9 AM UTC
- Or trigger manually: **Run workflow**

---

## Key Features

✅ **Fast LLM:** Groq API (0.3 seconds vs 30 seconds)  
✅ **Free TTS:** Microsoft Edge TTS (high quality)  
✅ **Stock Media:** Pexels API (unlimited free videos/images)  
✅ **Auto-Publish:** GitHub Actions (daily at 9 AM UTC)  
✅ **No Local Setup:** Runs on GitHub servers  
✅ **YouTube Only:** Focus on Shorts (no TikTok/Twitter)  

---

## Configuration

### Schedule
Edit `.github/workflows/auto-publish.yml`:
```yaml
on:
  schedule:
    - cron: '0 9 * * *'  # 9 AM UTC daily
    # - cron: '0 */6 * * *'  # Every 6 hours
    # - cron: '0 8-22 * * *'  # Every hour 8 AM-10 PM
```

### Model
Edit `.env`:
```env
GROQ_MODEL=llama-3.1-70b-versatile  # Fast & best quality
# GROQ_MODEL=llama-3.1-8b-instant   # Faster, lower cost
# GROQ_MODEL=mixtral-8x7b-32768     # Alternative
```

### Voice
Edit `.env`:
```env
EDGE_TTS_VOICE=en-US-AriaNeural  # Default (female)
# EDGE_TTS_VOICE=en-US-GuyNeural  # Male voice
# EDGE_TTS_VOICE=en-GB-AmyNeural  # British female
```

---

## Monitoring

### Check Status
```bash
# View workflow runs
gh run list --workflow=auto-publish.yml

# View latest run
gh run view --log
```

### View Generated Videos
- GitHub **Actions** → Select workflow run → **Artifacts**
- Download `video-output-*` to get generated files

### Check YouTube Channel
- Go to [YouTube Studio](https://studio.youtube.com)
- See your published Shorts

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Secrets not working | Regenerate workflow after adding secrets (wait 5 min) |
| Groq API error | Verify `GROQ_API_KEY` starts with `gsk_` |
| TTS not generating | Check `EDGE_TTS_VOICE` is valid format |
| YouTube upload fails | Verify `YOUTUBE_CLIENT_ID/SECRET` are correct |
| Workflow timeout | Increase `timeout-minutes` in workflow YAML |

---

## Free Tier Limits

| Service | Free Tier | Cost |
|---|---|---|
| **Groq** | Up to 30+ API calls/min | Free |
| **Pexels** | Unlimited API calls | Free |
| **YouTube** | Unlimited uploads | Free |
| **GitHub Actions** | 2,000 min/month | Free |
| **Edge TTS** | Unlimited | Free |

---

## File Structure

```
MoneyPrinterV2/
├── .github/workflows/
│   └── auto-publish.yml          # Daily schedule & automation
├── src/
│   ├── main.py                   # Interactive CLI
│   ├── cloud_runner.py           # Automated cloud runner
│   ├── llm_provider.py           # Groq API (updated)
│   ├── config.py                 # Configuration (updated)
│   └── classes/
│       ├── YouTube.py            # Video generation & upload
│       └── Tts.py                # Edge-TTS (updated)
├── .env.example                  # Environment template
├── config.example.json           # Cloud config
├── requirements.txt              # Dependencies (updated)
└── docs/
    ├── CLOUD_SETUP.md            # Full setup guide
    ├── DEPLOYMENT_CHECKLIST.md   # Deployment steps
    └── MIGRATION_GUIDE.md        # Local→Cloud migration
```

---

## API Cost Examples

### Monthly Usage (1 video/day)
| Component | Calls/Month | Cost |
|---|---|---|
| Groq (script gen) | 30 | Free ($0) |
| Pexels API | 30 | Free ($0) |
| YouTube API | 30 | Free ($0) |
| Edge TTS | 30 | Free ($0) |
| **Total** | | **$0** |

### GitHub Actions Cost
- Free tier: 2,000 minutes/month
- Each run: ~30-35 minutes
- Max runs/month: 57 runs
- Cost: **$0** (well within free tier)

---

## Advanced Options

### Multiple YouTube Channels
```bash
# Backup your account data
cp .mp/youtube.json .mp/youtube.backup.json

# Switch YouTube credentials in `config.json`
# Run workflow again
```

### Custom Video Topics
Edit `src/cloud_runner.py` to add your own topic list.

### Modify Video Style
Edit video generation in `src/classes/YouTube.py`:
- Script length
- Image style
- Font size
- Video duration

---

## Next Steps

1. **Complete Setup:** Follow [CLOUD_SETUP.md](docs/CLOUD_SETUP.md)
2. **Deploy:** Use [DEPLOYMENT_CHECKLIST.md](docs/DEPLOYMENT_CHECKLIST.md)
3. **Migrate:** Review [MIGRATION_GUIDE.md](docs/MIGRATION_GUIDE.md) if upgrading
4. **Monitor:** Check GitHub Actions daily for first week
5. **Customize:** Edit config to match your style

---

## Support

- 📖 [Cloud Setup Guide](docs/CLOUD_SETUP.md)
- 📋 [Deployment Checklist](docs/DEPLOYMENT_CHECKLIST.md)
- 🔄 [Migration Guide](docs/MIGRATION_GUIDE.md)
- 🐛 [Issues](https://github.com/YOUR_USERNAME/MoneyPrinterV2/issues)

---

**Ready to automate your YouTube Shorts?** Start with Step 1 above! 🚀
