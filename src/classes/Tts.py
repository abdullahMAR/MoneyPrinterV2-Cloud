"""
Text-to-Speech using Microsoft Edge TTS
Provides high-quality voice synthesis without requiring paid APIs
"""

import os
import asyncio
import edge_tts

from config import ROOT_DIR, get_edge_tts_voice


class TTS:
    """
    Text-to-Speech synthesizer using Edge TTS
    Supports multiple voices and languages
    """
    
    def __init__(self) -> None:
        """Initialize TTS with default voice from config"""
        self._voice = get_edge_tts_voice()
    
    async def _synthesize_async(
        self,
        text: str,
        output_file: str = os.path.join(ROOT_DIR, ".mp", "audio.wav")
    ) -> str:
        """
        Asynchronously synthesize speech from text.
        
        Args:
            text (str): Text to convert to speech
            output_file (str): Path where to save the WAV file
        
        Returns:
            output_file (str): Path to generated audio file
        """
        # Ensure output directory exists
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        # Create TTS communicate object
        communicate = edge_tts.Communicate(text, self._voice, rate=0)
        
        # Save to file
        await communicate.save(output_file)
        
        return output_file
    
    def synthesize(
        self,
        text: str,
        output_file: str = os.path.join(ROOT_DIR, ".mp", "audio.wav")
    ) -> str:
        """
        Synchronous wrapper for text-to-speech synthesis.
        
        Args:
            text (str): Text to convert to speech
            output_file (str): Path where to save the WAV file
        
        Returns:
            output_file (str): Path to generated audio file
        """
        # Run async function in event loop
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(
                self._synthesize_async(text, output_file)
            )
        finally:
            loop.close()
