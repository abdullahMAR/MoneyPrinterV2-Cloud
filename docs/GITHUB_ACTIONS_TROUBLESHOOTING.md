# 🔧 GitHub Actions Troubleshooting

Debugging guide for common GitHub Actions workflow issues.

## Workflow Not Triggering

### Problem: Workflow doesn't run on schedule
**Cause:** Scheduled workflows only trigger on default branch

**Solution:**
1. Ensure workflow file is on `main` branch
2. Check workflow YAML syntax: `cron` expression correct?
3. Go to **Actions** tab → **YouTube Shorts Auto-Publisher** → **Run workflow** (manual test)
4. Wait 5 minutes for scheduled run to appear

### Problem: Manual trigger doesn't appear
**Cause:** Workflow file has syntax errors

**Solution:**
```bash
# Check workflow syntax locally
pip install yamllint
yamllint .github/workflows/auto-publish.yml

# Or check GitHub Actions syntax
gh workflow view auto-publish.yml --json
```

---

## Secrets Not Working

### Problem: "GROQ_API_KEY not set" error
**Cause:** Secrets not accessible to workflow

**Solution:**
1. Verify secrets exist: **Settings** → **Secrets and variables** → **Actions**
2. Delete and recreate secrets (GitHub sometimes needs refresh)
3. Wait 5 minutes after adding/updating secrets
4. Try manual workflow run
5. Check value doesn't have extra spaces or quotes

**Debug:** Add this to workflow to check secrets (SAFE):
```yaml
- name: Debug Secrets
  run: |
    echo "Groq Key starts with: ${GROQ_API_KEY:0:10}"
    echo "Pexels Key starts with: ${PEXELS_API_KEY:0:10}"
```

### Problem: "Error: Secret does not exist"
**Cause:** Secret name typo or different organization

**Solution:**
```bash
# List all secrets
gh secret list

# Exact secret names must be:
# GROQ_API_KEY
# PEXELS_API_KEY
# YOUTUBE_CLIENT_ID
# YOUTUBE_CLIENT_SECRET
```

---

## Dependency Installation Failures

### Problem: "pip: command not found"
**Cause:** Python not in PATH

**Solution:**
```yaml
# Workflow already handles this with:
- uses: actions/setup-python@v5
  with:
    python-version: '3.12'
    cache: 'pip'
```

### Problem: "error: Microsoft Visual C++ 14.0+ is required"
**Cause:** Windows runner (workflow uses Ubuntu - shouldn't happen)

**Solution:**
```yaml
# Ensure runner is Ubuntu:
runs-on: ubuntu-latest
```

### Problem: "No module named 'groq'"
**Cause:** Dependencies not installed or cache issue

**Solution:**
```yaml
# Clear pip cache (add to workflow):
- name: Clear pip cache
  run: pip cache purge

# Reinstall requirements
- name: Install dependencies
  run: pip install --no-cache-dir -r requirements.txt
```

---

## System Dependency Failures

### Problem: "ffmpeg: command not found"
**Cause:** FFmpeg not installed

**Solution:**
```yaml
# Workflow installs FFmpeg with:
- name: Install System Dependencies
  run: |
    sudo apt-get update
    sudo apt-get install -y ffmpeg imagemagick

# Verify installation in next step:
- name: Verify Dependencies
  run: |
    ffmpeg -version | head -5
    convert -version | head -5
```

### Problem: "ImageMagick: not authorized"
**Cause:** ImageMagick security policy blocks operations

**Solution:**
```yaml
# Workflow fixes this with:
sudo sed -i '/PDF/s/^//' /etc/ImageMagick-6/policy.xml || true
sudo sed -i '/PDF/s/^//' /etc/ImageMagick-7/policy.xml || true
```

---

## Video Generation Failures

### Problem: "Groq API Error: 429"
**Cause:** Rate limit exceeded

**Solution:**
1. Check usage in [Groq Console](https://console.groq.com/)
2. Default limit: 30 requests per minute
3. Add retry logic in code:
   ```python
   from tenacity import retry, stop_after_attempt, wait_exponential
   
   @retry(stop=stop_after_attempt(3), wait=wait_exponential())
   def generate_text(...):
       # Your code
   ```
4. Reduce generation frequency or upgrade account

### Problem: "Pexels API: 401 Unauthorized"
**Cause:** Invalid API key

**Solution:**
```bash
# Verify key format:
# - Should be a long alphanumeric string
# - No spaces or quotes
# - Check https://www.pexels.com/api/

# Test locally:
python -c "
from pexels_api import API
api = API(os.environ['PEXELS_API_KEY'])
print(api.search_videos('nature', 1))
"
```

### Problem: "TTS Synthesis Failed"
**Cause:** Edge TTS connectivity issue

**Solution:**
```python
# Add retry logic to Tts.py:
import asyncio
from tenacity import retry, stop_after_attempt

@retry(stop=stop_after_attempt(3))
async def _synthesize_async(...):
    # Your code
```

### Problem: "YouTube Upload 403: Forbidden"
**Cause:** Invalid credentials or API quota exceeded

**Solution:**
1. **Verify credentials:**
   ```bash
   python -c "
   import json
   with open('client_secrets.json') as f:
       secrets = json.load(f)
   print('Client ID:', secrets['installed']['client_id'][:20])
   "
   ```

2. **Check YouTube quota:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Check YouTube API v3 quota usage
   - Increase quota if needed

3. **Verify upload account:**
   - Make sure YouTube channel accepts API uploads
   - Check age verification (required for uploads)

---

## Timeout Issues

### Problem: "Workflow timed out after 45 minutes"
**Cause:** Video generation takes too long

**Solution:**
1. Check `.github/workflows/auto-publish.yml`:
   ```yaml
   timeout-minutes: 45  # Increase if needed
   ```

2. **Optimize video generation:**
   - Reduce image count in YouTube.py
   - Use faster TTS voice
   - Reduce video duration

3. **Check logs for bottleneck:**
   - Script generation: ~10 sec
   - Image generation: ~5 min
   - Video compilation: ~5 min
   - Upload: ~10 min

---

## Log Analysis

### View Full Logs
1. Go to **Actions** tab
2. Click workflow run
3. Click job name
4. Click each step to expand

### Common Log Indicators

| Log Message | Meaning |
|---|---|
| `::set-output::` | Step completed successfully |
| `::error::` | Step failed |
| `Error: Process completed with exit code 1` | Workflow failed |
| `Timeout reached` | Step took too long |

### Download Logs
```bash
# Using GitHub CLI
gh run view RUN_ID --log > workflow.log

# View specific job
gh run view RUN_ID --job JOB_ID --log
```

---

## Environment Variable Issues

### Problem: Variables not recognized in workflow
**Cause:** Variable scope or syntax error

**Solution:**
```yaml
# Correct usage:
env:
  MY_VAR: value

steps:
  - name: Use variable
    run: echo ${{ env.MY_VAR }}
```

### Problem: .env file not loading
**Cause:** File path or format issue

**Solution:**
```yaml
# Workflow creates .env file:
- name: Create .env File
  run: |
    cat > .env << EOF
    GROQ_API_KEY=${{ secrets.GROQ_API_KEY }}
    # ... other variables
    EOF

# Python loads it:
# from dotenv import load_dotenv
# load_dotenv()
```

---

## Artifact Issues

### Problem: Artifacts not uploading
**Cause:** Files not found or permissions issue

**Solution:**
```yaml
# Check file exists first:
- name: Check artifacts
  run: ls -la .mp/

# Then upload:
- uses: actions/upload-artifact@v4
  with:
    name: video-output
    path: .mp/
    if-no-files-found: warn  # Don't fail
```

### Problem: Artifact storage quota exceeded
**Cause:** Too many artifacts retained

**Solution:**
```yaml
# Set retention:
- uses: actions/upload-artifact@v4
  with:
    retention-days: 7  # Auto-delete after 7 days
```

---

## Debugging Checklist

When workflow fails:

- [ ] Check **Actions** → workflow → **Logs**
- [ ] Look for red `::error::` messages
- [ ] Check step that failed first
- [ ] Verify GitHub Secrets are set
- [ ] Verify secret values don't have extra spaces
- [ ] Check .env file creation step
- [ ] Verify Python version matches (3.12)
- [ ] Check system dependencies installed
- [ ] Verify API keys are valid
- [ ] Check GitHub Actions quota (2000 min/month free)
- [ ] Review [GitHub Actions Docs](https://docs.github.com/en/actions)

---

## Getting More Help

### GitHub CLI Debugging
```bash
# List all runs
gh run list --workflow=auto-publish.yml

# View failed run details
gh run view FAILED_RUN_ID --json

# Re-run failed job
gh run rerun FAILED_RUN_ID

# View logs locally
gh run view FAILED_RUN_ID --log > debug.log
```

### Manual Testing
```bash
# Test locally without GitHub
python src/cloud_runner.py

# Check each component:
python -c "from config import get_groq_api_key; print(get_groq_api_key())"
python -c "from llm_provider import generate_text; print(generate_text('test'))"
python -c "from classes.Tts import TTS; TTS().synthesize('test', '.mp/test.wav')"
```

### Create Minimal Workflow for Testing
```yaml
name: Debug Test
on: workflow_dispatch

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: |
          python -c "print('Python works')"
          echo "GROQ_API_KEY: ${{ secrets.GROQ_API_KEY }}"
```

---

**Still stuck?** Review the [CLOUD_SETUP.md](CLOUD_SETUP.md) troubleshooting section or open an issue on GitHub.
