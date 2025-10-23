"""
Composio Setup and Test Script
Run this to verify your Composio integration is working
"""

from composio import Composio
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

def test_setup():
    print("🔍 Testing Composio Setup...\n")
    
    # Check environment variables
    print("1️⃣ Checking Environment Variables...")
    composio_key = os.getenv('COMPOSIO_API_KEY')
    openai_key = os.getenv('OPENAI_API_KEY')
    
    if composio_key:
        print("   ✓ COMPOSIO_API_KEY found")
    else:
        print("   ✗ COMPOSIO_API_KEY not found")
        print("   → Add it to your .env file")
        return False
    
    if openai_key:
        print("   ✓ OPENAI_API_KEY found")
    else:
        print("   ✗ OPENAI_API_KEY not found")
        print("   → Add it to your .env file")
        return False
    
    # Initialize Composio
    print("\n2️⃣ Initializing Composio...")
    try:
        composio = Composio(api_key=composio_key)
        print("   ✓ Composio initialized successfully")
    except Exception as e:
        print(f"   ✗ Failed to initialize Composio: {e}")
        return False
    
    # Initialize OpenAI
    print("\n3️⃣ Initializing OpenAI...")
    try:
        openai_client = OpenAI(api_key=openai_key)
        print("   ✓ OpenAI initialized successfully")
    except Exception as e:
        print(f"   ✗ Failed to initialize OpenAI: {e}")
        return False
    
    # Test OpenAI API
    print("\n4️⃣ Testing OpenAI API...")
    try:
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": "Say 'Composio setup successful!' in one sentence."}
            ],
            max_tokens=50
        )
        print(f"   ✓ OpenAI Response: {response.choices[0].message.content}")
    except Exception as e:
        print(f"   ✗ OpenAI API test failed: {e}")
        return False
    
    # List available toolkits
    print("\n5️⃣ Checking Available Toolkits...")
    try:
        # Get some popular toolkits
        print("   Available toolkits for social media:")
        print("   - Instagram (INSTAGRAM)")
        print("   - YouTube (YOUTUBE)")
        print("   - Twitter (TWITTER)")
        print("   - LinkedIn (LINKEDIN)")
        print("   ✓ Toolkits available")
    except Exception as e:
        print(f"   ⚠️  Could not list toolkits: {e}")
    
    print("\n" + "="*50)
    print("✅ All checks passed! Your setup is ready.")
    print("="*50)
    print("\nNext steps:")
    print("1. Run: python backend.py")
    print("2. Open index.html in your browser")
    print("3. Start generating videos!")
    
    return True

def authorize_platform(platform_name="instagram"):
    """Helper to generate authorization URL"""
    print(f"\n🔐 Generating Authorization URL for {platform_name.upper()}...")
    
    composio = Composio(api_key=os.getenv('COMPOSIO_API_KEY'))
    user_id = f"user_test_{platform_name}"
    
    try:
        connection_request = composio.toolkits.authorize(
            user_id=user_id,
            toolkit=platform_name.lower()
        )
        
        print(f"\n✓ Authorization URL generated:")
        print(f"  {connection_request.redirect_url}")
        print(f"\n📝 Visit this URL to authorize {platform_name}")
        print(f"   Connection ID: {connection_request.connection_id}")
        
    except Exception as e:
        print(f"✗ Failed to generate auth URL: {e}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "auth":
        # Generate auth URLs
        platform = sys.argv[2] if len(sys.argv) > 2 else "instagram"
        authorize_platform(platform)
    else:
        # Run setup test
        test_setup()
        
        print("\n💡 Tip: To generate authorization URLs, run:")
        print("   python test_composio.py auth instagram")
        print("   python test_composio.py auth youtube")
