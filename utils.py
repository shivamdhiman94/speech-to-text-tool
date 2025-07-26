"""
Utility Functions for Speech-to-Text Project

Helper functions and utilities for audio processing and file handling.
"""

import os
import wave
import json
from datetime import datetime
from typing import List, Dict, Optional, Tuple
import speech_recognition as sr

def get_audio_info(file_path: str) -> Dict:
    """
    Get information about an audio file.
    
    Args:
        file_path (str): Path to the audio file
        
    Returns:
        Dict: Audio file information
    """
    info = {
        'file_path': file_path,
        'exists': False,
        'file_size': 0,
        'format': None,
        'duration': None,
        'sample_rate': None,
        'channels': None,
        'error': None
    }
    
    try:
        if not os.path.exists(file_path):
            info['error'] = 'File not found'
            return info
        
        info['exists'] = True
        info['file_size'] = os.path.getsize(file_path)
        info['format'] = os.path.splitext(file_path)[1].lower()
        
        # For WAV files, get detailed info
        if info['format'] == '.wav':
            try:
                with wave.open(file_path, 'rb') as wav_file:
                    frames = wav_file.getnframes()
                    sample_rate = wav_file.getframerate()
                    info['duration'] = frames / sample_rate
                    info['sample_rate'] = sample_rate
                    info['channels'] = wav_file.getnchannels()
            except Exception as e:
                info['error'] = f'Error reading WAV file: {e}'
        
        # For other formats, try to get basic info using speech_recognition
        else:
            try:
                with sr.AudioFile(file_path) as source:
                    # This will work for formats supported by speech_recognition
                    audio = sr.Recognizer().record(source, duration=0.1)  # Read just a bit
                    info['format'] = f'{info["format"]} (supported)'
            except Exception as e:
                info['error'] = f'Unsupported format or corrupted file: {e}'
    
    except Exception as e:
        info['error'] = f'Unexpected error: {e}'
    
    return info

def format_duration(seconds: float) -> str:
    """
    Format duration in seconds to human-readable format.
    
    Args:
        seconds (float): Duration in seconds
        
    Returns:
        str: Formatted duration string
    """
    if seconds is None:
        return "Unknown"
    
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"

def format_file_size(size_bytes: int) -> str:
    """
    Format file size in bytes to human-readable format.
    
    Args:
        size_bytes (int): Size in bytes
        
    Returns:
        str: Formatted size string
    """
    if size_bytes == 0:
        return "0 B"
    
    units = ['B', 'KB', 'MB', 'GB']
    size = float(size_bytes)
    unit_index = 0
    
    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1
    
    return f"{size:.1f} {units[unit_index]}"

def validate_audio_file(file_path: str) -> Tuple[bool, str]:
    """
    Validate if an audio file is suitable for transcription.
    
    Args:
        file_path (str): Path to the audio file
        
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    info = get_audio_info(file_path)
    
    if not info['exists']:
        return False, "File does not exist"
    
    if info['error']:
        return False, info['error']
    
    # Check file size (should be reasonable)
    if info['file_size'] == 0:
        return False, "File is empty"
    
    if info['file_size'] > 100 * 1024 * 1024:  # 100 MB limit
        return False, "File is too large (>100MB). Consider splitting it into smaller chunks."
    
    # Check format
    supported_formats = ['.wav', '.flac', '.aiff']
    if info['format'] not in supported_formats:
        return False, f"Unsupported format {info['format']}. Supported: {', '.join(supported_formats)}"
    
    return True, "File is valid for transcription"

def save_transcription_log(transcription: str, metadata: Dict) -> str:
    """
    Save transcription with metadata to a JSON log file.
    
    Args:
        transcription (str): The transcribed text
        metadata (Dict): Metadata about the transcription
        
    Returns:
        str: Path to the saved log file
    """
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'transcription': transcription,
        'metadata': metadata
    }
    
    # Create logs directory if it doesn't exist
    logs_dir = 'transcription_logs'
    os.makedirs(logs_dir, exist_ok=True)
    
    # Generate filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(logs_dir, f"transcription_{timestamp}.json")
    
    # Save to file
    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(log_entry, f, indent=2, ensure_ascii=False)
    
    return log_file

def load_transcription_history() -> List[Dict]:
    """
    Load transcription history from log files.
    
    Returns:
        List[Dict]: List of transcription entries
    """
    history = []
    logs_dir = 'transcription_logs'
    
    if not os.path.exists(logs_dir):
        return history
    
    try:
        for filename in os.listdir(logs_dir):
            if filename.endswith('.json'):
                file_path = os.path.join(logs_dir, filename)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        entry = json.load(f)
                        history.append(entry)
                except Exception as e:
                    print(f"Error loading log file {filename}: {e}")
        
        # Sort by timestamp
        history.sort(key=lambda x: x.get('timestamp', ''))
        
    except Exception as e:
        print(f"Error loading transcription history: {e}")
    
    return history

def get_available_microphones() -> List[Dict]:
    """
    Get list of available microphones.
    
    Returns:
        List[Dict]: List of microphone information
    """
    microphones = []
    
    try:
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            microphones.append({
                'index': index,
                'name': name
            })
    except Exception as e:
        print(f"Error getting microphones: {e}")
    
    return microphones

def test_microphone(mic_index: Optional[int] = None) -> Tuple[bool, str]:
    """
    Test microphone functionality.
    
    Args:
        mic_index (Optional[int]): Microphone index to test
        
    Returns:
        Tuple[bool, str]: (success, message)
    """
    try:
        if mic_index is not None:
            mic = sr.Microphone(device_index=mic_index)
        else:
            mic = sr.Microphone()
        
        r = sr.Recognizer()
        
        with mic as source:
            r.adjust_for_ambient_noise(source, duration=1)
        
        return True, "Microphone test successful"
        
    except Exception as e:
        return False, f"Microphone test failed: {e}"

def create_project_report(transcriptions: List[str], metadata: Dict) -> str:
    """
    Create a comprehensive project report.
    
    Args:
        transcriptions (List[str]): List of transcriptions
        metadata (Dict): Project metadata
        
    Returns:
        str: Report content
    """
    report = f"""
# Speech-to-Text Transcription Project Report

**Generated on:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

---

## Project Overview

This report summarizes the transcription activities for the Speech-to-Text Project.

### Statistics

- **Total Transcriptions:** {len(transcriptions)}
- **Total Words:** {sum(len(t.split()) for t in transcriptions)}
- **Total Characters:** {sum(len(t) for t in transcriptions)}
- **Average Words per Transcription:** {sum(len(t.split()) for t in transcriptions) / len(transcriptions) if transcriptions else 0:.1f}

### Metadata

"""
    
    for key, value in metadata.items():
        report += f"- **{key.replace('_', ' ').title()}:** {value}\n"
    
    report += "\n---\n\n## Transcriptions\n\n"
    
    for i, transcription in enumerate(transcriptions, 1):
        report += f"### Transcription {i}\n\n"
        report += f"**Content:** {transcription}\n\n"
        report += f"**Word Count:** {len(transcription.split())}\n\n"
        report += "---\n\n"
    
    report += """
## Technical Details

### Recognition Engines Used
- Google Speech Recognition (Primary)
- CMU Sphinx (Offline backup)

### Supported Audio Formats
- WAV (Recommended)
- FLAC
- AIFF

### Project Components
1. **Core Module** (`speech_to_text.py`) - Main speech recognition functionality
2. **GUI Application** (`speech_to_text_gui.py`) - User-friendly interface
3. **File Transcriber** (`audio_file_transcriber.py`) - Batch processing tool
4. **Utilities** (`utils.py`) - Helper functions and tools

---

*This report was automatically generated by the Speech-to-Text Transcription Tool.*
*Demonstrating practical applications of speech recognition technology.*
"""
    
    return report

def cleanup_temp_files(directory: str = ".") -> int:
    """
    Clean up temporary audio files.
    
    Args:
        directory (str): Directory to clean
        
    Returns:
        int: Number of files deleted
    """
    deleted_count = 0
    temp_patterns = ['temp_recording_', 'recording_']
    
    try:
        for filename in os.listdir(directory):
            if any(filename.startswith(pattern) for pattern in temp_patterns):
                if filename.endswith('.wav'):
                    file_path = os.path.join(directory, filename)
                    try:
                        os.remove(file_path)
                        deleted_count += 1
                        print(f"Deleted temporary file: {filename}")
                    except Exception as e:
                        print(f"Error deleting {filename}: {e}")
    
    except Exception as e:
        print(f"Error during cleanup: {e}")
    
    return deleted_count

# Example usage and testing functions
def main():
    """Demo function showing utility usage."""
    print("Speech-to-Text Utilities Demo")
    print("=" * 40)
    
    # Test microphone listing
    print("\nAvailable Microphones:")
    mics = get_available_microphones()
    for mic in mics:
        print(f"  {mic['index']}: {mic['name']}")
    
    # Test microphone functionality
    print("\nTesting default microphone...")
    success, message = test_microphone()
    print(f"Result: {message}")
    
    # Cleanup demo
    print("\nCleaning up temporary files...")
    deleted = cleanup_temp_files()
    print(f"Deleted {deleted} temporary files")

if __name__ == "__main__":
    main()
