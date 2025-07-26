"""
Audio File Transcriber

Command-line tool for transcribing audio files to text.
"""

import sys
import os
from speech_to_text import SpeechToTextConverter
import argparse
from datetime import datetime
from pydub import AudioSegment
import tempfile

# Supported audio file extensions
audio_extensions = ['.wav', '.flac', '.aiff', '.mp3', '.m4a', '.ogg', '.wma', '.aac']

def get_file_size(file_path):
    """Get human-readable file size."""
    try:
        size = os.path.getsize(file_path)
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    except:
        return "Unknown"

def convert_audio_to_wav(input_file):
    """
    Convert various audio formats to WAV for speech recognition.
    
    Args:
        input_file (str): Path to the input audio file
        
    Returns:
        str: Path to the converted WAV file
    """
    try:
        # Check if file is already WAV
        if input_file.lower().endswith('.wav'):
            return input_file
        
        print(f"Converting {os.path.basename(input_file)} to WAV format...")
        
        # Load audio file with pydub
        audio = AudioSegment.from_file(input_file)
        
        # Convert to WAV with standard settings
        audio = audio.set_frame_rate(16000).set_channels(1)
        
        # Create temporary WAV file
        temp_dir = tempfile.gettempdir()
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        temp_wav = os.path.join(temp_dir, f"{base_name}_converted.wav")
        
        # Export as WAV
        audio.export(temp_wav, format="wav")
        
        print(f"✓ Converted to: {temp_wav}")
        return temp_wav
        
    except Exception as e:
        print(f"Error converting audio: {e}")
        return None

def transcribe_file(file_path, engine='google', output_file=None):
    """
    Transcribe an audio file to text.
    
    Args:
        file_path (str): Path to the audio file
        engine (str): Recognition engine to use
        output_file (str): Optional output file path
        
    Returns:
        bool: Success status
    """
    
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return False
    
    print(f"Audio File Transcriber")
    print("=" * 50)
    print(f"File: {file_path}")
    print(f"Engine: {engine}")
    print("=" * 50)
    
    try:
        # Convert audio to WAV if needed
        wav_file = convert_audio_to_wav(file_path)
        if not wav_file:
            return False
        
        # Initialize converter (without microphone calibration for file mode)
        print("Initializing speech recognition...")
        converter = SpeechToTextConverter(engine)
        
        # Transcribe the file
        print("Transcribing audio file...")
        success, result = converter.transcribe_audio_file(wav_file)
        
        # Clean up temporary file if it was created
        if wav_file != file_path and os.path.exists(wav_file):
            try:
                os.remove(wav_file)
                print("✓ Cleaned up temporary file")
            except:
                pass
        
        if success:
            print("\nTranscription Result:")
            print("-" * 30)
            print(result)
            print("-" * 30)
            
            # Save to output file if specified
            if output_file:
                save_transcription(result, output_file, file_path)
            else:
                # Ask if user wants to save
                save_choice = input("\nSave transcription to file? (y/n): ").strip().lower()
                if save_choice in ['y', 'yes']:
                    # Generate default filename
                    base_name = os.path.splitext(os.path.basename(file_path))[0]
                    default_output = f"{base_name}_transcription.txt"
                    
                    custom_name = input(f"Enter filename (default: {default_output}): ").strip()
                    output_path = custom_name if custom_name else default_output
                    
                    save_transcription(result, output_path, file_path)
            
            return True
            
        else:
            print(f"\nTranscription failed: {result}")
            return False
            
    except Exception as e:
        print(f"\nError during transcription: {e}")
        return False

def save_transcription(text, output_file, original_file):
    """
    Save transcription to a text file.
    
    Args:
        text (str): Transcribed text
        output_file (str): Output file path
        original_file (str): Original audio file path
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Audio File Transcription\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Original File: {original_file}\n")
            f.write(f"Transcription Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"File Size: {get_file_size(original_file)}\n")
            f.write(f"Format: {os.path.splitext(original_file)[1].upper()}\n")
            f.write("=" * 50 + "\n\n")
            f.write("Transcription:\n")
            f.write(text)
            f.write("\n\n" + "=" * 50 + "\n")
            f.write("End of Transcription\n")
        
        print(f"\nTranscription saved to: {output_file}")
        
    except Exception as e:
        print(f"\nError saving file: {e}")

def batch_transcribe(directory_path, engine='google', output_dir=None):
    """
    Transcribe all audio files in a directory.
    
    Args:
        directory_path (str): Directory containing audio files
        engine (str): Recognition engine to use
        output_dir (str): Output directory for transcriptions
    """
    
    if not os.path.exists(directory_path):
        print(f"Error: Directory '{directory_path}' not found.")
        return
    
    # Find all audio files
    audio_files = []
    for file in os.listdir(directory_path):
        if any(file.lower().endswith(ext) for ext in audio_extensions):
            audio_files.append(os.path.join(directory_path, file))
    
    if not audio_files:
        print(f"No supported audio files found in '{directory_path}'")
        print(f"Supported formats: {', '.join(audio_extensions)}")
        return
    
    print(f"Batch Audio Transcription")
    print("=" * 60)
    print(f"Directory: {directory_path}")
    print(f"Files found: {len(audio_files)}")
    print(f"Engine: {engine}")
    print("=" * 60)
    
    # Create output directory if needed
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    else:
        output_dir = os.path.join(directory_path, "transcriptions")
        os.makedirs(output_dir, exist_ok=True)
    
    successful = 0
    failed = 0
    
    for i, file_path in enumerate(audio_files, 1):
        print(f"\nProcessing file {i}/{len(audio_files)}: {os.path.basename(file_path)}")
        
        # Generate output filename
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        output_file = os.path.join(output_dir, f"{base_name}_transcription.txt")
        
        # Transcribe file
        success = transcribe_file(file_path, engine, output_file)
        
        if success:
            successful += 1
        else:
            failed += 1
    
    print(f"\nBatch transcription complete!")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Output directory: {output_dir}")

def main():
    """Main function for command-line interface."""
    
    parser = argparse.ArgumentParser(
        description="Audio File Transcriber",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python audio_file_transcriber.py audio.wav
  python audio_file_transcriber.py audio.wav --engine sphinx
  python audio_file_transcriber.py audio.wav --output transcription.txt
  python audio_file_transcriber.py --batch /path/to/audio/files/
        """
    )
    
    parser.add_argument('input', nargs='?', help='Audio file path or directory for batch processing')
    parser.add_argument('--engine', choices=['google', 'sphinx'], default='google',
                       help='Speech recognition engine (default: google)')
    parser.add_argument('--output', '-o', help='Output file path for transcription')
    parser.add_argument('--batch', action='store_true', 
                       help='Batch process all audio files in the input directory')
    parser.add_argument('--output-dir', help='Output directory for batch processing')
    
    # Parse arguments
    args = parser.parse_args()
    
    # Check if input is provided
    if not args.input:
        print("Audio File Transcriber")
        print("=" * 50)
        
        # Interactive mode
        print("Interactive Mode")
        print("1. Transcribe single file")
        print("2. Batch transcribe directory")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == '1':
            file_path = input("Enter audio file path: ").strip()
            if file_path:
                transcribe_file(file_path)
        
        elif choice == '2':
            dir_path = input("Enter directory path: ").strip()
            if dir_path:
                batch_transcribe(dir_path)
        
        elif choice == '3':
            print("Goodbye!")
        
        else:
            print("Invalid choice.")
        
        return
    
    # Process command-line arguments
    if args.batch:
        batch_transcribe(args.input, args.engine, args.output_dir)
    else:
        transcribe_file(args.input, args.engine, args.output)

if __name__ == "__main__":
    main()
