"""
AI Video Agent Backend - Main Application
A production-ready Flask backend with Composio integration for
AI-powered video generation and social media uploads.

Technical Standards:
- Type safety with Pydantic models
- Comprehensive error handling
- Security best practices
- Clean modular architecture
- Detailed logging
"""

from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from pydantic import ValidationError
import logging
import sys
from typing import Dict, Any

# Import our modules
from src.config.settings import init_config, get_config
from src.models import (
    VideoRequest, UploadRequest, AuthRequest,
    VideoResponse, UploadResponse, AuthResponse, HealthResponse
)
from src.agents.video_agent import VideoAgent
from src.agents.upload_agent import UploadAgent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)

# Load and validate configuration
try:
    config = init_config()
    app.config['SECRET_KEY'] = config.flask_secret_key
except Exception as e:
    logger.error(f"Configuration error: {e}")
    sys.exit(1)

# Configure CORS with security
CORS(app, resources={
    r"/api/*": {
        "origins": config.cors_origins,
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"],
        "max_age": 3600
    }
})

# Initialize agents
try:
    video_agent = VideoAgent()
    upload_agent = UploadAgent()
    logger.info("Agents initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize agents: {e}")
    sys.exit(1)


# Error handlers
@app.errorhandler(ValidationError)
def handle_validation_error(error: ValidationError) -> tuple:
    """Handle Pydantic validation errors"""
    logger.warning(f"Validation error: {error}")
    return jsonify({
        'success': False,
        'error': 'Invalid input data',
        'details': error.errors()
    }), 400


@app.errorhandler(ValueError)
def handle_value_error(error: ValueError) -> tuple:
    """Handle value errors"""
    logger.warning(f"Value error: {error}")
    return jsonify({
        'success': False,
        'error': str(error)
    }), 400


@app.errorhandler(Exception)
def handle_generic_error(error: Exception) -> tuple:
    """Handle unexpected errors"""
    logger.error(f"Unexpected error: {error}", exc_info=True)
    return jsonify({
        'success': False,
        'error': 'Internal server error',
        'message': str(error) if config.flask_debug else 'An error occurred'
    }), 500


# API Endpoints
@app.route('/api/health', methods=['GET'])
def health_check() -> Response:
    """
    Health check endpoint
    Returns service status and configuration info
    """
    try:
        composio_status = (
            'connected' if config.composio_api_key else 'not configured'
        )
        openai_status = (
            'connected' if config.openai_api_key else 'not configured'
        )
        
        response = HealthResponse(
            status='healthy',
            composio=composio_status,
            openai=openai_status
        )
        
        return jsonify(response.dict())
        
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return jsonify({
            'status': 'unhealthy',
            'error': str(e)
        }), 500


@app.route('/api/generate-prompt', methods=['POST'])
def generate_prompt() -> Response:
    """
    Generate video prompt using AI
    
    Request Body:
        - topic: str (required) - Topic for video
        - user_id: str (required) - User identifier
    
    Returns:
        VideoResponse with generated prompt
    """
    try:
        # Validate input
        data = VideoRequest(**request.json)
        
        logger.info(
            f"Generating prompt for topic: {data.topic} "
            f"(user: {data.user_id})"
        )
        
        # Generate prompt
        result = video_agent.generate_prompt(data.topic)
        
        # Prepare response
        response = VideoResponse(
            success=True,
            topic=data.topic,
            prompt=result['prompt'],
            video_file=f"{data.topic}.mp4",
            status='Video prompt generated successfully'
        )
        
        logger.info(
            f"Prompt generated for {data.topic} "
            f"(source: {result['source']})"
        )
        
        return jsonify(response.dict())
        
    except ValidationError as e:
        raise e
    except Exception as e:
        logger.error(f"Prompt generation failed: {e}")
        return jsonify(VideoResponse(
            success=False,
            topic=request.json.get('topic', 'unknown'),
            prompt='',
            video_file='',
            status='Failed to generate prompt',
            error=str(e)
        ).dict()), 500


@app.route('/api/process-video', methods=['POST'])
def process_video() -> Response:
    """
    Complete video processing pipeline
    Generates prompt and prepares video
    
    Request Body:
        - topic: str
        - user_id: str
    
    Returns:
        VideoResponse
    """
    try:
        data = VideoRequest(**request.json)
        
        logger.info(
            f"Processing video for topic: {data.topic}"
        )
        
        # Generate prompt
        result = video_agent.generate_prompt(data.topic)
        
        response = VideoResponse(
            success=True,
            topic=data.topic,
            prompt=result['prompt'],
            video_file=f"{data.topic}.mp4",
            status='Video processed successfully'
        )
        
        return jsonify(response.dict())
        
    except Exception as e:
        logger.error(f"Video processing failed: {e}")
        return jsonify(VideoResponse(
            success=False,
            topic=request.json.get('topic', 'unknown'),
            prompt='',
            video_file='',
            status='Processing failed',
            error=str(e)
        ).dict()), 500


@app.route('/api/authorize-platform', methods=['POST'])
def authorize_platform() -> Response:
    """
    Generate authorization URL for social media platform
    
    Request Body:
        - platform: str (instagram/youtube)
        - user_id: str
    
    Returns:
        AuthResponse with authorization URL
    """
    try:
        data = AuthRequest(**request.json)
        
        logger.info(
            f"Authorizing {data.platform} for user: {data.user_id}"
        )
        
        # Generate auth URL
        result = upload_agent.authorize_platform(
            data.platform,
            data.user_id
        )
        
        if result['success']:
            response = AuthResponse(**result)
            return jsonify(response.dict())
        else:
            return jsonify(result), 500
            
    except Exception as e:
        logger.error(f"Authorization failed: {e}")
        return jsonify(AuthResponse(
            success=False,
            error=str(e)
        ).dict()), 500


@app.route('/api/upload-video', methods=['POST'])
def upload_video() -> Response:
    """
    Upload video to social media platform via Composio
    
    Request Body:
        - platform: str
        - user_id: str
        - video_file: str
        - caption: str (optional)
        - topic: str
    
    Returns:
        UploadResponse with upload result and URL
    
    Security Note:
        - Uses Composio for secure OAuth
        - No credentials stored
        - User-specific authentication
    """
    try:
        data = UploadRequest(**request.json)
        
        logger.info(
            f"Uploading video to {data.platform} "
            f"(user: {data.user_id}, file: {data.video_file})"
        )
        
        # Upload video
        result = upload_agent.upload_video(
            platform=data.platform,
            user_id=data.user_id,
            video_file=data.video_file,
            caption=data.caption or '',
            topic=data.topic
        )
        
        response = UploadResponse(**result)
        
        logger.info(
            f"Upload completed for {data.platform} "
            f"(method: {result.get('method', 'unknown')})"
        )
        
        return jsonify(response.dict())
        
    except Exception as e:
        logger.error(f"Upload failed: {e}")
        return jsonify(UploadResponse(
            success=False,
            platform=request.json.get('platform', 'unknown'),
            error=str(e)
        ).dict()), 500


@app.route('/api/topics', methods=['GET'])
def get_topics() -> Response:
    """
    Get list of available topics
    
    Returns:
        List of available topics with metadata
    """
    topics = video_agent.get_available_topics()
    
    return jsonify({
        'success': True,
        'topics': topics,
        'count': len(topics)
    })


# Main entry point
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 AI Video Agent Backend - Starting...")
    print("="*60)
    print(f"📡 Composio: {'✓ Connected' if config.composio_api_key else '✗ Not configured'}")  # noqa: E501
    print(f"🤖 OpenAI: {'✓ Connected' if config.openai_api_key else '✗ Not configured'}")  # noqa: E501
    print(f"🔧 Model: {config.openai_model}")
    print(f"🌐 Server: http://{config.flask_host}:{config.flask_port}")
    print(f"🔒 Debug: {'Enabled' if config.flask_debug else 'Disabled'}")
    print("="*60)
    print("\n📚 API Endpoints:")
    print("   GET  /api/health - Health check")
    print("   GET  /api/topics - Available topics")
    print("   POST /api/generate-prompt - Generate video prompt")
    print("   POST /api/process-video - Process video")
    print("   POST /api/authorize-platform - Authorize social media")
    print("   POST /api/upload-video - Upload to social media")
    print("\n💡 Security Notes:")
    print("   - All API keys loaded from environment")
    print("   - OAuth handled securely via Composio")
    print("   - Input validation with Pydantic")
    print("   - CORS configured for local development")
    print("\n⚠️  Do not share API keys or MCP URLs publicly!")
    print("="*60 + "\n")
    
    # Start server
    app.run(
        host=config.flask_host,
        port=config.flask_port,
        debug=config.flask_debug
    )
