# AI Video Agent Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                      (Terminal-Style Web)                       │
├─────────────────────────────────────────────────────────────────┤
│  • Select Topic (Diwali, Playing, Pollution, Racism)           │
│  • View AI-Generated Prompt                                     │
│  • Watch Video Preview                                          │
│  • Upload to Instagram/YouTube                                  │
└────────────┬────────────────────────────────────┬───────────────┘
             │                                    │
             │ HTTP/REST API                      │ Video Files
             ▼                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK BACKEND API                          │
│                     (Python Backend)                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Endpoints:                                                      │
│  • POST /api/generate-prompt    → AI Prompt Generation         │
│  • POST /api/process-video      → Complete Pipeline            │
│  • POST /api/authorize-platform → OAuth Flow                   │
│  • POST /api/upload-video       → Social Media Upload          │
│                                                                  │
└──────┬──────────────────────┬────────────────────┬──────────────┘
       │                      │                    │
       │                      │                    │
       ▼                      ▼                    ▼
┌─────────────┐    ┌──────────────────┐    ┌────────────────┐
│   OpenAI    │    │    Composio      │    │   Video Files  │
│   GPT-4     │    │   Integration    │    │   (Local)      │
├─────────────┤    ├──────────────────┤    ├────────────────┤
│             │    │                  │    │                │
│ • Generate  │    │ • OAuth Handler  │    │ • Diwali.mp4   │
│   Prompts   │    │ • Instagram API  │    │ • playing.mp4  │
│             │    │ • YouTube API    │    │ • pollution... │
│ • Creative  │    │ • Tool Execution │    │ • racism.mp4   │
│   Content   │    │                  │    │                │
│             │    │ 250+ Tools       │    │                │
└─────────────┘    └──────┬───────────┘    └────────────────┘
                          │
                          │
                          ▼
                 ┌──────────────────┐
                 │  Social Media    │
                 │   Platforms      │
                 ├──────────────────┤
                 │  • Instagram     │
                 │  • YouTube       │
                 └──────────────────┘
```

## Data Flow

### 1. Video Generation Flow
```
User Clicks Topic
    ↓
Frontend → Backend: POST /api/process-video
    ↓
Backend → OpenAI: Generate creative prompt
    ↓
OpenAI → Backend: Return generated prompt
    ↓
Backend → Frontend: {prompt, video_file}
    ↓
Frontend: Display video + prompt
```

### 2. Upload Flow
```
User Clicks "Upload to Instagram"
    ↓
Frontend → Backend: POST /api/upload-video
    ↓
Backend → Composio: Get Instagram tools
    ↓
Composio → Instagram API: Upload video
    ↓
Instagram API → Composio: Return post URL
    ↓
Composio → Backend: Upload result
    ↓
Backend → Frontend: {success, url}
    ↓
Frontend: Display success + link
```

## Technology Stack

### Frontend
- **HTML5**: Structure
- **CSS3**: Terminal-style UI with animations
- **Vanilla JavaScript**: API calls, DOM manipulation
- **Fetch API**: HTTP requests to backend

### Backend
- **Flask**: Python web framework
- **Flask-CORS**: Cross-origin requests
- **Python 3.10+**: Backend runtime

### AI & Integrations
- **OpenAI GPT-4**: Prompt generation
- **Composio SDK**: Social media integration
- **OAuth 2.0**: Platform authentication

### Development Tools
- **python-dotenv**: Environment variables
- **pip**: Package management

## Security Features

1. **API Key Management**
   - Stored in .env (not committed)
   - Server-side only
   - Never exposed to frontend

2. **OAuth Authentication**
   - Handled by Composio
   - User-specific tokens
   - Automatic refresh

3. **CORS Protection**
   - Configured for local development
   - Can be restricted for production

## Scalability

- **Multi-user Support**: Each user gets unique ID
- **Rate Limiting**: Handled by Composio
- **Error Handling**: Graceful fallbacks
- **Offline Mode**: Frontend works without backend

## Future Enhancements

1. **Video Editing**
   - Add filters
   - Trim/crop
   - Add music

2. **More Platforms**
   - TikTok
   - Twitter
   - LinkedIn

3. **Scheduling**
   - Schedule posts
   - Best time to post
   - Analytics

4. **AI Improvements**
   - Video generation from text
   - Automatic captioning
   - Hashtag suggestions
