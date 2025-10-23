# 🎯 Technical Conventions Summary

This document outlines all technical conventions followed in this project, ensuring enterprise-grade code quality, security, and maintainability.

## ✅ Project Structure

### Standard Organization
```
src/
├── agents/         # AI agent implementations
├── config/         # Configuration management
└── models.py       # Data validation models

public/             # Frontend assets
tests/              # Test suite
```

**Benefits:**
- Clear separation of concerns
- Easy navigation
- Scalable architecture
- Standard Python package structure

**Files Included:**
- ✅ `.env.example` - Lists all required environment variables
- ✅ `requirements.txt` - All dependencies with versions
- ✅ `.gitignore` - Prevents committing secrets
- ✅ `README.md` - Comprehensive documentation

## 🧹 Code Quality

### Clean, Modular Code

**✅ Descriptive Names:**
```python
# Good
video_agent = VideoAgent()
user_upload_request = UploadRequest(...)

# Bad
va = VA()
req = UR(...)
```

**✅ Function Encapsulation:**
```python
class VideoAgent:
    def generate_prompt(self, topic: str) -> Dict[str, str]:
        """Encapsulates prompt generation logic"""
        pass
```

**✅ Comprehensive Comments:**
```python
# Calculate optimal post time based on user timezone
# and historical engagement data from past 30 days
optimal_time = calculate_best_time(user_tz, engagement_stats)
```

**✅ No Hard-Coded Values:**
```python
# Good - Configuration
MAX_VIDEO_SIZE = config.max_video_size_mb

# Bad - Magic number
if file_size > 100:  # What is 100?
```

## 🔒 Security & Privacy

### No Hard-Coded Secrets

**✅ CORRECT:**
```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('COMPOSIO_API_KEY')
```

**❌ WRONG:**
```python
api_key = "sk-abc123def456..."  # NEVER DO THIS!
```

### Secure Authentication with Composio

**OAuth Flow:**
```python
# User-specific authentication
connection = composio.toolkits.authorize(
    user_id=user_id,
    toolkit="instagram"
)

# User completes OAuth in browser
print(f"Visit: {connection.redirect_url}")

# Composio handles:
# - Token storage
# - Token refresh
# - Scope management
# - Revocation
```

**Benefits:**
- No credentials stored in your code
- Users control their access
- Automatic token management
- Platform-specific permissions

### API Key Safety

**✅ Environment Variables:**
```bash
# .env file (never committed)
COMPOSIO_API_KEY=actual_key_here
OPENAI_API_KEY=actual_key_here
```

**✅ .env.example Template:**
```bash
# .env.example (committed to git)
COMPOSIO_API_KEY=your_composio_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

**✅ .gitignore:**
```
.env
*.pyc
__pycache__/
```

### Important Security Notes

⚠️ **Do NOT:**
- Commit `.env` file to git
- Share API keys in screenshots
- Share MCP URLs publicly
- Use weak FLASK_SECRET_KEY in production
- Enable FLASK_DEBUG in production

✅ **DO:**
- Use environment variables
- Rotate keys regularly
- Use different keys for dev/prod
- Monitor API usage
- Set up rate limiting

## 🛡️ Type Safety

### Pydantic Models

**Input Validation:**
```python
from pydantic import BaseModel, Field, validator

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
- Runtime validation
- Clear error messages
- Auto-generated docs
- Type checking support

**Type Hints Throughout:**
```python
def upload_video(
    platform: str,
    user_id: str,
    video_file: str
) -> Dict[str, Any]:
    """Function with type hints"""
    pass
```

## ⚠️ Error Handling

### Comprehensive Error Management

**Multiple Exception Types:**
```python
try:
    result = composio.upload_video(...)
    
except ValidationError as e:
    # Input validation failed
    logger.warning(f"Invalid input: {e}")
    return {'error': 'Invalid data', 'details': e.errors()}, 400
    
except ConnectionError as e:
    # Network/API issue
    logger.error(f"Connection failed: {e}")
    return {'error': 'Service unavailable'}, 503
    
except PermissionError as e:
    # Authorization issue
    logger.error(f"Permission denied: {e}")
    return {'error': 'Not authorized'}, 403
    
except Exception as e:
    # Unexpected error
    logger.error(f"Unexpected error: {e}", exc_info=True)
    return {'error': 'Internal error'}, 500
```

### Graceful Fallbacks

**AI Prompt Generation:**
```python
try:
    prompt = openai.generate(topic)
except Exception:
    # Fallback to pre-defined prompts
    prompt = FALLBACK_PROMPTS[topic]
```

**Social Media Upload:**
```python
try:
    url = composio.upload_video(...)
except Exception:
    # Demo mode with mock URL
    url = DEMO_URLS[platform]
    note = "Demo mode - Composio unavailable"
```

**Frontend Resilience:**
```javascript
try {
    const response = await fetch('/api/process-video');
    const data = await response.json();
} catch (error) {
    console.warn('Backend offline - using local mode');
    // Use local prompts
}
```

### User-Friendly Error Messages

**✅ Good:**
```
"Failed to upload video: Instagram authorization expired. 
Please re-authorize at Settings > Connections"
```

**❌ Bad:**
```
"Error: 401 Unauthorized"
```

## 📝 Documentation

### Comprehensive README

Required sections:
- ✅ Project purpose and features
- ✅ Prerequisites with links
- ✅ Step-by-step setup instructions
- ✅ API documentation
- ✅ Troubleshooting guide
- ✅ Security warnings
- ✅ Contributing guidelines

### Function Docstrings

**Complete Documentation:**
```python
def upload_video(
    platform: str,
    user_id: str,
    video_file: str,
    caption: str = ""
) -> Dict[str, Any]:
    """
    Upload video to social media platform via Composio
    
    This function handles the complete upload workflow including:
    - Video validation
    - Platform-specific formatting
    - OAuth token management
    - Error handling with fallbacks
    
    Args:
        platform: Target platform ('instagram' or 'youtube')
        user_id: Unique user identifier for auth
        video_file: Path to MP4 video file
        caption: Optional video caption/description
        
    Returns:
        Dictionary containing:
        - success (bool): Upload status
        - url (str): Link to uploaded video
        - platform (str): Platform name
        - error (str, optional): Error message if failed
        
    Raises:
        ValueError: If platform is not supported
        FileNotFoundError: If video file doesn't exist
        PermissionError: If user hasn't authorized platform
        
    Example:
        >>> result = upload_video(
        ...     platform='instagram',
        ...     user_id='user_123',
        ...     video_file='diwali.mp4',
        ...     caption='Happy Diwali!'
        ... )
        >>> print(result['url'])
        'https://instagram.com/reel/abc123'
        
    Note:
        Requires prior platform authorization via
        /api/authorize-platform endpoint
        
    Security:
        Uses Composio OAuth - no credentials stored locally
    """
    # Implementation
```

### Inline Comments for Complex Logic

```python
# Extract video metadata for platform optimization
# Instagram requires: 4:5 or 9:16 aspect ratio, max 60s
# YouTube supports: any aspect ratio, max 12 hours
metadata = extract_video_metadata(video_file)

if platform == 'instagram':
    # Validate Instagram requirements
    if metadata.duration > 60:
        raise ValueError("Instagram reels must be ≤60 seconds")
    if metadata.aspect_ratio not in ['4:5', '9:16']:
        logger.warning(f"Non-optimal aspect ratio: {metadata.aspect_ratio}")
```

## 🧪 Testing & Reliability

### Test Script

**Quick Verification:**
```bash
python test_composio.py
```

**Expected Output:**
```
1️⃣ Checking Environment Variables...
   ✓ COMPOSIO_API_KEY found
   ✓ OPENAI_API_KEY found

2️⃣ Initializing Composio...
   ✓ Composio initialized successfully

3️⃣ Testing OpenAI API...
   ✓ OpenAI Response: Setup successful!

4️⃣ Checking Available Toolkits...
   ✓ Toolkits available

✅ All checks passed! Your setup is ready.
```

### Unit Tests

**Test Coverage:**
```python
# tests/test_agents.py
def test_generate_prompt_valid_topic():
    agent = VideoAgent()
    result = agent.generate_prompt('diwali')
    
    assert 'prompt' in result
    assert len(result['prompt']) > 0
    assert result['source'] in ['ai_generated', 'fallback']
```

**Run Tests:**
```bash
# Run all tests
pytest

# With coverage
pytest --cov=src

# Verbose output
pytest -v
```

### Sample Inputs/Outputs

**Document Expected Behavior:**
```python
# Input
request = {
    "topic": "diwali",
    "user_id": "user_123"
}

# Expected Output
response = {
    "success": true,
    "topic": "diwali",
    "prompt": "Create vibrant Diwali video with...",
    "video_file": "diwali.mp4",
    "status": "Video generated successfully"
}
```

### Fresh Installation Testing

**Checklist:**
- [ ] Clone to new directory
- [ ] Follow README instructions
- [ ] Install dependencies
- [ ] Configure .env
- [ ] Run tests
- [ ] Start server
- [ ] Test all features
- [ ] Document any issues

## 📦 Configuration Best Practices

### .env.example Template

**Complete Documentation:**
```bash
# ====================================================================
# AI Video Agent - Environment Configuration
# ====================================================================
#
# SECURITY WARNING:
# - Never commit .env with actual values
# - Do not share API keys publicly
# - Generate unique FLASK_SECRET_KEY for production
#
# ====================================================================

# REQUIRED: Composio API Key
# Get from: https://platform.composio.dev/settings
COMPOSIO_API_KEY=your_composio_api_key_here

# REQUIRED: OpenAI API Key
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here

# REQUIRED: Flask Secret (generate random string)
FLASK_SECRET_KEY=change_this_in_production

# OPTIONAL: Configuration
FLASK_DEBUG=False
FLASK_PORT=5000
OPENAI_MODEL=gpt-4o-mini
```

### Configuration Validation

**Startup Checks:**
```python
config = Config.from_env()

# Validate required fields
if not config.composio_api_key:
    raise ValueError("COMPOSIO_API_KEY is required")

# Check for common mistakes
warnings = config.validate()
if warnings:
    print("⚠️  Configuration Warnings:")
    for warning in warnings:
        print(f"   {warning}")
```

## 🔐 Platform Authentication (Instagram & YouTube)

### Instagram Authorization

**OAuth Scopes Required:**
```python
scopes = [
    'instagram_basic',
    'instagram_content_publish',
    'pages_read_engagement'
]
```

**Authorization Flow:**
```python
# 1. Generate auth URL
connection = composio.toolkits.authorize(
    user_id="user_123",
    toolkit="instagram"
)

# 2. User visits URL and grants permission
print(f"Visit: {connection.redirect_url}")

# 3. Composio handles callback and stores tokens

# 4. Ready to upload
upload_agent.upload_video(
    platform='instagram',
    user_id='user_123',
    video_file='video.mp4'
)
```

### YouTube Authorization

**OAuth Scopes Required:**
```python
scopes = [
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube'
]
```

**Best Practices:**
- Authorize once per user
- Tokens auto-refresh
- Handle revocation gracefully
- Test with personal account first

## 📋 Checklist

### Before Deployment

- [ ] All API keys in environment variables
- [ ] `.env` in `.gitignore`
- [ ] `.env.example` documented
- [ ] Type hints on all functions
- [ ] Pydantic validation on inputs
- [ ] Error handling with fallbacks
- [ ] Logging configured
- [ ] Tests written and passing
- [ ] README comprehensive
- [ ] Security reviewed
- [ ] FLASK_DEBUG=False
- [ ] Unique FLASK_SECRET_KEY
- [ ] Rate limiting configured
- [ ] CORS properly set

### Code Review Checklist

- [ ] No hard-coded secrets
- [ ] Descriptive variable names
- [ ] Functions properly documented
- [ ] Error messages user-friendly
- [ ] Edge cases handled
- [ ] Type safety enforced
- [ ] Tests cover main paths
- [ ] Security best practices followed

## 🎉 Summary

This project demonstrates production-ready code with:

✅ **Clean Architecture**: Modular, organized, scalable  
✅ **Type Safety**: Pydantic models, type hints throughout  
✅ **Security**: No hard-coded secrets, OAuth authentication  
✅ **Error Handling**: Comprehensive with fallbacks  
✅ **Documentation**: README, docstrings, comments  
✅ **Testing**: Unit tests, integration tests, manual testing  
✅ **Configuration**: Environment-based, validated  
✅ **Best Practices**: PEP 8, clean code, SOLID principles

---

**Remember**: 
- 🔒 Security first
- 📝 Document everything  
- 🧪 Test thoroughly
- 🛡️ Handle errors gracefully
- 🎯 Keep it simple and maintainable
