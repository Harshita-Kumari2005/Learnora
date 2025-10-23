# AI Video Agent with Composio

> **Production-Ready AI Agent for Video Generation & Social Media Upload**

A terminal-style AI agent that generates creative video prompts using OpenAI GPT-4 and uploads videos to Instagram and YouTube via **Composio's** secure OAuth integration. Built with enterprise-grade standards for code quality, security, and reliability.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

## 🎯 Features

- **AI-Powered Prompts**: OpenAI GPT-4 generates creative, platform-optimized video descriptions
- **Secure Social Media Integration**: Upload to Instagram & YouTube via Composio OAuth
- **Terminal-Style UI**: Minimal, agent-like interface with real-time progress
- **Type-Safe Architecture**: Pydantic models for input/output validation
- **Comprehensive Error Handling**: Graceful degradation and fallback strategies
- **Security-First**: No hard-coded credentials, OAuth-based authentication
- **Production-Ready**: Logging, monitoring, and configuration management

## � Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Technical Conventions](#technical-conventions)
- [API Documentation](#api-documentation)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## �️ Tech Stack

### Backend
- **Python 3.10+** - Runtime environment
- **Flask** - Web framework
- **Pydantic** - Data validation with type safety
- **Composio SDK** - Social media integrations (250+ tools)
- **OpenAI API** - GPT-4 for content generation

### Frontend
- **Vanilla JavaScript** - No framework dependencies
- **Fetch API** - RESTful API communication
- **CSS3** - Terminal-inspired design

## 📋 Prerequisites

1. **Python 3.10 or higher**
   ```bash
   python --version  # Should be 3.10+
   ```

2. **Composio Account** - [Sign up here](https://platform.composio.dev/)
   - Get API key from [Settings](https://platform.composio.dev/settings)
   
3. **OpenAI API Key** - [Get one here](https://platform.openai.com/api-keys)
   - Requires active account with credits

4. **Video Files** (Optional for testing)
   - Place MP4 files in root: `diwali.mp4`, `playing.mp4`, etc.

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to project
cd LearnNora

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

```bash
# Create .env file from template
cp .env.example .env

# Edit .env and add your API keys
# Required:
COMPOSIO_API_KEY=your_composio_key_here
OPENAI_API_KEY=your_openai_key_here
FLASK_SECRET_KEY=generate_random_string_here

# Optional:
OPENAI_MODEL=gpt-4o-mini
FLASK_DEBUG=False
FLASK_PORT=5000
```

⚠️ **Security Warning**: Never commit `.env` file or expose API keys publicly!

### 3. Authorize Social Media (Important!)

Before uploading videos, authorize platforms:

```python
# Run authorization helper
python test_composio.py auth instagram
python test_composio.py auth youtube

# Visit the generated URLs and complete OAuth flow
```

### 4. Run the Application

```bash
# Option A: Using the launcher script (Windows)
start.bat

# Option B: Direct Python execution
python app.py

# Server starts at http://localhost:5000
```

### 5. Open Frontend

```bash
# Open in browser
explorer public\index.html

# Or use a local server
cd public
python -m http.server 8000
# Visit http://localhost:8000
```

## 📁 Project Structure

Following standard Python project conventions:

```
LearnNora/
├── src/                      # Source code (modular architecture)
│   ├── agents/              # AI agent implementations
│   │   ├── video_agent.py  # Video prompt generation
│   │   └── upload_agent.py # Social media uploads
│   ├── config/              # Configuration management
│   │   └── settings.py     # Environment & settings
│   └── models.py            # Pydantic data models
│
├── public/                   # Frontend assets
│   ├── index.html           # Terminal UI
│   ├── style.css            # Styling
│   └── script.js            # API client logic
│
├── tests/                    # Test suite
│   └── (test files)
│
├── app.py                    # Main Flask application
├── backend.py                # Legacy backend (deprecated)
├── requirements.txt          # Python dependencies
├── .env.example              # Environment template
├── .gitignore               # Git exclusions
├── README.md                # This file
├── SETUP.md                 # Detailed setup guide
├── ARCHITECTURE.md          # System architecture
│
└── *.mp4                    # Video files (not committed)
```

## 🏗️ Technical Conventions

### ✅ Code Quality

**Clean, Modular Code**
- Descriptive variable names (e.g., `video_agent`, not `va`)
- Functions/classes encapsulate repeated logic
- Comprehensive inline comments for complex sections
- Type hints throughout (`def func(x: str) -> Dict`)

**Example:**
```python
def generate_prompt(self, topic: str, max_length: int = 200) -> Dict[str, str]:
    """
    Generate a creative video prompt using AI
    
    Args:
        topic: The topic for video generation
        max_length: Maximum length of the prompt
        
    Returns:
        Dictionary with 'prompt' and 'source' keys
    """
    # Implementation with proper error handling
```

### 🔒 Security & Privacy

**No Hard-Coded Secrets**
```python
# ✅ CORRECT - Read from environment
api_key = os.getenv('COMPOSIO_API_KEY')

# ❌ WRONG - Never do this
api_key = "sk-abc123..."  # NEVER!
```

**Secure Authentication**
- Uses Composio OAuth flows ([docs](https://docs.composio.dev))
- User-specific tokens, no shared credentials
- Automatic token refresh

**API Key Safety**
- `.env` file in `.gitignore`
- `.env.example` shows required variables without values
- Environment variables validated on startup

⚠️ **Important**: Do not share MCP URLs or presigned URLs publicly!

### 🛡️ Type Safety

**Pydantic Models** for validation:
```python
class VideoRequest(BaseModel):
    topic: str = Field(..., min_length=1, max_length=50)
    user_id: str = Field(..., min_length=1, max_length=100)
    
    @validator('topic')
    def validate_topic(cls, v):
        allowed = ['diwali', 'playing', 'pollution', 'racism']
        if v.lower() not in allowed:
            raise ValueError(f"Topic must be one of: {allowed}")
        return v.lower()
```

**Benefits:**
- Runtime validation of inputs/outputs
- Auto-generated API documentation
- Type checking with mypy/pylance
- Clear error messages for invalid data

### ⚠️ Error Handling

**Comprehensive Error Management:**

```python
try:
    result = api_call()
except ValidationError as e:
    logger.warning(f"Invalid input: {e}")
    return {'error': 'Invalid data', 'details': e.errors()}, 400
except ConnectionError as e:
    logger.error(f"API unavailable: {e}")
    return {'error': 'Service temporarily unavailable'}, 503
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    return {'error': 'Internal error'}, 500
```

**Fallback Strategies:**
- AI prompt generation → Falls back to pre-defined prompts
- Composio upload → Returns demo URLs in testing mode
- Frontend → Works offline without backend

**User-Friendly Messages:**
```python
# Good error message
"Failed to upload video: Instagram authorization expired. 
Please re-authorize at /api/authorize-platform"

# Bad error message
"Error: 401"
```

### 📝 Documentation

**Comprehensive README**
- Purpose and features
- Step-by-step setup
- API documentation
- Troubleshooting guide
- Security notes

**Inline Comments**
```python
# Calculate optimal post time based on user timezone and engagement data
optimal_time = calculate_best_time(user_tz, engagement_stats)
```

**Docstrings** for all public functions:
```python
def upload_video(platform: str, video_file: str) -> Dict:
    """
    Upload video to social media platform via Composio
    
    Args:
        platform: Target platform ('instagram' or 'youtube')
        video_file: Path to MP4 file
        
    Returns:
        Dict with 'success', 'url', and optional 'error' keys
        
    Raises:
        ValueError: If platform is not supported
        FileNotFoundError: If video file doesn't exist
    
    Example:
        >>> result = upload_video('instagram', 'video.mp4')
        >>> print(result['url'])
        'https://instagram.com/reel/abc123'
    """
```

### 🧪 Testing & Reliability

**Test Your Agent:**
```bash
# Run test script
python test_composio.py

# Expected output:
# ✓ Environment variables loaded
# ✓ Composio initialized
# ✓ OpenAI API working
# ✓ All tools available
```

**Sample Inputs/Outputs:**
```python
# Input
{
    "topic": "diwali",
    "user_id": "user_123"
}

# Output
{
    "success": true,
    "prompt": "Create vibrant Diwali video...",
    "video_file": "diwali.mp4",
    "status": "Video generated successfully"
}
```

**Fresh Installation Testing:**
1. Clone to new directory
2. Follow setup instructions
3. Verify all features work
4. Document any issues

**Graceful Degradation:**
- Backend unavailable → Frontend shows offline mode
- API quota exceeded → Shows rate limit message
- Invalid auth → Redirects to authorization flow

### 📦 Configuration Management

**`.env.example` Template:**
```env
# Required - Get from https://platform.composio.dev/settings
COMPOSIO_API_KEY=your_key_here

# Required - Get from https://platform.openai.com/api-keys
OPENAI_API_KEY=your_key_here

# Required - Generate random string for session security
FLASK_SECRET_KEY=change_this_in_production

# Optional - Defaults provided
OPENAI_MODEL=gpt-4o-mini
FLASK_DEBUG=False
FLASK_PORT=5000
FLASK_HOST=0.0.0.0

# Security
CORS_ORIGINS=["http://localhost:*"]
```

**Config Validation:**
```python
config = Config.from_env()
warnings = config.validate()

if warnings:
    print("⚠️ Configuration Warnings:")
    for warning in warnings:
        print(f"  {warning}")
```

## 🔐 Instagram & YouTube Auth Configuration

### Instagram Setup

1. **Authorize via Composio:**
   ```bash
   python test_composio.py auth instagram
   ```

2. **Complete OAuth Flow:**
   - Visit the generated URL
   - Log in with your Instagram account
   - Grant required permissions:
     - `instagram_basic`
     - `instagram_content_publish`
     - `pages_read_engagement`

3. **Verify Connection:**
   ```bash
   # Check connection status
   curl -X POST http://localhost:5000/api/authorize-platform \
     -H "Content-Type: application/json" \
     -d '{"platform":"instagram","user_id":"your_id"}'
   ```

### YouTube Setup

1. **Authorize via Composio:**
   ```bash
   python test_composio.py auth youtube
   ```

2. **Complete OAuth Flow:**
   - Visit the generated URL
   - Log in with your Google account
   - Grant required permissions:
     - `youtube.upload`
     - `youtube.force-ssl`

3. **Required Scopes:**
   ```
   https://www.googleapis.com/auth/youtube.upload
   https://www.googleapis.com/auth/youtube
   ```

**Security Notes:**
- Authorization tokens stored securely by Composio
- Tokens auto-refresh before expiration
- Each user has isolated credentials
- Revoke access anytime from platform settings

## 📡 API Documentation
