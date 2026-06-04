"""
Cloud Runner for YouTube Shorts Faceless Video Generator
Non-interactive, automated video generation and upload for CI/CD pipelines
"""

import os
import sys
import json
import logging
from uuid import uuid4

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from config import (
    assert_folder_structure,
    get_verbose,
    get_headless,
    get_groq_api_key,
    get_pexels_api_key,
    ROOT_DIR,
)
from cache import get_accounts, add_account
from classes.YouTube import YouTube
from llm_provider import select_model, get_groq_model
from status import success, error, warning, info

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def setup_cloud_environment() -> bool:
    """
    Verify cloud environment is properly configured.
    
    Returns:
        success (bool): True if environment is valid
    """
    logger.info("🔍 Verifying cloud environment...")
    
    # Check required environment variables
    required_vars = {
        'GROQ_API_KEY': 'Groq API Key',
        'PEXELS_API_KEY': 'Pexels API Key',
        'YOUTUBE_CLIENT_ID': 'YouTube Client ID',
        'YOUTUBE_CLIENT_SECRET': 'YouTube Client Secret',
    }
    
    missing = []
    for var, description in required_vars.items():
        if not os.environ.get(var):
            missing.append(f"{description} ({var})")
    
    if missing:
        error(f"❌ Missing environment variables: {', '.join(missing)}")
        return False
    
    logger.info("✅ All required environment variables found")
    return True


def get_or_create_account() -> dict:
    """
    Get existing YouTube account or create a new one for cloud generation.
    
    Returns:
        account (dict): YouTube account data
    """
    logger.info("📋 Checking YouTube accounts...")
    
    accounts = get_accounts("youtube")
    
    if accounts:
        logger.info(f"✅ Found {len(accounts)} existing account(s)")
        return accounts[0]  # Use first account
    
    logger.info("➕ No accounts found, creating new cloud account...")
    
    # Create headless account (no Firefox profile needed for video generation)
    account_data = {
        "id": str(uuid4()),
        "nickname": "cloud-shorts-generator",
        "firefox_profile": "",  # Not needed for generation
        "niche": "educational",
        "language": "English",
        "videos": [],
    }
    
    add_account("youtube", account_data)
    success(f"✅ Created cloud account: {account_data['id']}")
    
    return account_data


def generate_video(account: dict) -> bool:
    """
    Generate a single YouTube Shorts video.
    
    Args:
        account (dict): YouTube account data
    
    Returns:
        success (bool): True if generation succeeded
    """
    logger.info("🎬 Starting video generation...")
    
    try:
        # Initialize YouTube instance
        yt = YouTube(
            account_id=account['id'],
            account_data=account,
        )
        
        # Generate video (this covers script generation, images, TTS, compilation)
        logger.info("📝 Generating video script...")
        video_data = yt.generate_video(
            topic=None,  # Random topic
            niche=account.get('niche', 'educational'),
            language=account.get('language', 'English'),
        )
        
        if video_data:
            success("✅ Video generated successfully")
            logger.info(f"   Video ID: {video_data.get('id')}")
            logger.info(f"   Topic: {video_data.get('topic')}")
            return True
        else:
            error("❌ Video generation failed - no video data returned")
            return False
            
    except Exception as e:
        error(f"❌ Video generation error: {str(e)}")
        logger.exception("Full traceback:")
        return False


def upload_video(account: dict) -> bool:
    """
    Upload generated video to YouTube.
    
    Args:
        account (dict): YouTube account data
    
    Returns:
        success (bool): True if upload succeeded
    """
    logger.info("📤 Starting YouTube upload...")
    
    try:
        # Initialize YouTube instance
        yt = YouTube(
            account_id=account['id'],
            account_data=account,
        )
        
        # Get list of generated videos
        videos = yt.get_videos()
        
        if not videos:
            warning("⚠️  No generated videos to upload")
            return False
        
        # Upload the latest video
        latest_video = videos[-1]
        logger.info(f"Uploading video: {latest_video.get('topic')}")
        
        success_upload = yt.upload_video(
            title=latest_video.get('title'),
            description=latest_video.get('description', ''),
            tags=latest_video.get('tags', []),
            video_id=latest_video.get('id'),
        )
        
        if success_upload:
            success("✅ Video uploaded to YouTube successfully")
            return True
        else:
            error("❌ YouTube upload failed")
            return False
            
    except Exception as e:
        error(f"❌ Upload error: {str(e)}")
        logger.exception("Full traceback:")
        return False


def main():
    """
    Main entry point for cloud-based video generation and upload.
    Handles the complete workflow without user interaction.
    """
    
    print("""
╔════════════════════════════════════════════════════════════════╗
║   🎬 CLOUD FACELESS VIDEO GENERATOR - AUTO PUBLISHER 🚀      ║
║   Powered by Groq + Pexels + Edge TTS + YouTube              ║
╚════════════════════════════════════════════════════════════════╝
    """)
    
    # Setup
    assert_folder_structure()
    
    if not setup_cloud_environment():
        sys.exit(1)
    
    # Select LLM model
    try:
        model = get_groq_model()
        select_model(model)
        success(f"✅ Using LLM Model: {model}")
    except Exception as e:
        error(f"❌ Failed to initialize LLM: {str(e)}")
        sys.exit(1)
    
    # Get or create account
    try:
        account = get_or_create_account()
    except Exception as e:
        error(f"❌ Failed to get/create account: {str(e)}")
        sys.exit(1)
    
    # Generate video
    logger.info("\n" + "="*60)
    logger.info("PHASE 1: VIDEO GENERATION")
    logger.info("="*60)
    
    if not generate_video(account):
        error("❌ Video generation failed. Exiting.")
        sys.exit(1)
    
    # Upload video
    logger.info("\n" + "="*60)
    logger.info("PHASE 2: YOUTUBE UPLOAD")
    logger.info("="*60)
    
    if not upload_video(account):
        warning("⚠️  Video generation succeeded but upload failed")
        # Don't exit with error - upload failures are recoverable
        sys.exit(0)
    
    # Success!
    logger.info("\n" + "="*60)
    success("🎉 WORKFLOW COMPLETED SUCCESSFULLY!")
    logger.info("="*60)
    sys.exit(0)


if __name__ == "__main__":
    main()
