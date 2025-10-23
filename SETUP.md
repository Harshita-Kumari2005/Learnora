# 🚀 Quick Setup Guide for AI Video Agent with Composio

## Step 1: Get Your API Keys

### Composio API Key
1. Go to https://platform.composio.dev/
2. Sign up or log in
3. Navigate to Settings → API Keys
4. Copy your API key

### OpenAI API Key
1. Go to https://platform.openai.com/
2. Sign up or log in
3. Go to API Keys section
4. Create a new secret key
5. Copy the key (you won't see it again!)

## Step 2: Configure Environment

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your keys:
   ```
   COMPOSIO_API_KEY=your_actual_composio_key
   OPENAI_API_KEY=your_actual_openai_key
   FLASK_SECRET_KEY=any_random_string
   ```

## Step 3: Install Dependencies

Run in PowerShell or Command Prompt:
```bash
pip install -r requirements.txt
```

This will install:
- composio-core
- composio-openai
- openai
- flask
- flask-cors
- python-dotenv

## Step 4: Test Your Setup

```bash
python test_composio.py
```

This will verify:
- ✅ Environment variables are set
- ✅ Composio SDK initializes
- ✅ OpenAI API is working
- ✅ All toolkits are available

## Step 5: Authorize Social Media (Important!)

Before you can upload videos, you need to authorize Instagram and YouTube:

### For Instagram:
```bash
python test_composio.py auth instagram
```
This will give you a URL like:
```
https://backend.composio.dev/authorize?connection_id=xxx
```

Visit this URL and:
1. Log in with your Instagram account
2. Grant permissions
3. You'll be redirected when done

### For YouTube:
```bash
python test_composio.py auth youtube
```
Follow the same process with your YouTube/Google account.

## Step 6: Start the Backend

### Option A: Using the batch script (Windows)
```bash
start.bat
```

### Option B: Manual start
```bash
python backend.py
```

You should see:
```
🚀 Starting AI Video Agent Backend...
📡 Composio API: ✓ Configured
🤖 OpenAI API: ✓ Configured
🌐 Server running on http://localhost:5000
```

## Step 7: Open the Frontend

1. Open `index.html` in your web browser
   - Or use: `explorer index.html`

2. You should see a terminal-style interface

## Step 8: Use the App!

1. Click **"▶ Execute"** to fetch topics
2. Select a topic (e.g., Diwali)
3. Watch the AI generate a video prompt
4. Video will display
5. Click **"📷 Upload to Instagram"** or **"▶️ Upload to YouTube"**
6. Video will be uploaded via Composio!

## 🔍 Troubleshooting

### "Backend API not available"
- Make sure backend.py is running
- Check http://localhost:5000/api/health in browser
- Look for errors in the terminal where backend.py is running

### "Composio API Key Invalid"
- Verify your key in .env file
- Check it matches the key in Composio dashboard
- Try regenerating the key

### "OpenAI API Error"
- Verify your API key
- Check if you have credits in your OpenAI account
- Try with gpt-3.5-turbo instead of gpt-4o-mini in backend.py

### "Upload Failed"
- Make sure you authorized the platform (Step 5)
- Check if authorization is still valid in Composio dashboard
- Try re-authorizing the platform

### Video Not Playing
- Make sure video files exist in the root directory
- Check file names match: Diwali.mp4, playing.mp4, etc.
- Try a different browser

## 📝 Advanced Configuration

### Using Different AI Models

Edit `backend.py` and change the model:
```python
model="gpt-4o-mini",  # or "gpt-4", "gpt-3.5-turbo"
```

### Adding More Topics

1. Add to VIDEO_PROMPTS dict in `backend.py`
2. Add to videoPrompts in `script.js`
3. Add topic card in `index.html`
4. Add video file

### Custom Video Captions

Edit the upload function in `backend.py`:
```python
caption = data.get('caption', 'Your custom caption')
```

## 🎉 You're All Set!

Your AI Video Agent is now ready to:
- ✅ Generate creative video prompts with AI
- ✅ Display videos in terminal-style UI
- ✅ Upload to Instagram via Composio
- ✅ Upload to YouTube via Composio
- ✅ Handle real OAuth authentication
- ✅ Show real-time progress

## 📚 Next Steps

- Customize the video prompts
- Add more social media platforms (Twitter, TikTok, etc.)
- Implement video editing features
- Add scheduling capabilities
- Create analytics dashboard

## 🆘 Need Help?

- Check the main README.md for detailed documentation
- Visit Composio docs: https://docs.composio.dev
- OpenAI docs: https://platform.openai.com/docs

Happy video creating! 🎬✨
