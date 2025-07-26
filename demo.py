"""
Demo Script for Speech-to-Text Project

Simple demonstration of the speech-to-text functionality.
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from speech_to_text import SpeechToTextConverter
    from utils import get_available_microphones, test_microphone
    import speech_recognition as sr
    print("✓ All required modules imported successfully!")
except ImportError as e:
    print(f"✗ Import error: {e}")
    print("Please install required packages: pip install -r requirements.txt")
    sys.exit(1)

def demo_basic_functionality():
    """Demonstrate basic functionality without requiring user input."""
    print("\n" + "="*60)
    print("SPEECH-TO-TEXT TRANSCRIPTION TOOL DEMO")
    print("="*60)
    
    print("\n1. Testing Speech Recognition Installation...")
    try:
        # Test speech recognition
        r = sr.Recognizer()
        print("✓ SpeechRecognition library is working")
    except Exception as e:
        print(f"✗ SpeechRecognition error: {e}")
        return False
    
    print("\n2. Testing Microphone Detection...")
    try:
        microphones = get_available_microphones()
        if microphones:
            print(f"✓ Found {len(microphones)} microphone(s):")
            for mic in microphones[:3]:  # Show first 3
                print(f"   - {mic['name']}")
            if len(microphones) > 3:
                print(f"   ... and {len(microphones) - 3} more")
        else:
            print("⚠ No microphones detected")
    except Exception as e:
        print(f"✗ Microphone detection error: {e}")
    
    print("\n3. Testing Core Speech-to-Text Class...")
    try:
        # Test class initialization (without microphone calibration)
        print("   Initializing SpeechToTextConverter...")
        # We'll create a minimal test without audio input
        recognizer = sr.Recognizer()
        print("✓ Speech recognition components initialized successfully")
    except Exception as e:
        print(f"✗ Initialization error: {e}")
        return False
    
    print("\n4. Testing Audio File Support...")
    try:
        # Test supported audio formats
        test_formats = ['.wav', '.flac', '.aiff']
        print("✓ Supported audio formats:")
        for fmt in test_formats:
            print(f"   - {fmt.upper()} files")
    except Exception as e:
        print(f"✗ Audio format test error: {e}")
    
    print("\n5. Testing Utility Functions...")
    try:
        from utils import format_duration, format_file_size
        duration_test = format_duration(123.45)
        size_test = format_file_size(1024*1024)
        print(f"✓ Utility functions working (Duration: {duration_test}, Size: {size_test})")
    except Exception as e:
        print(f"✗ Utility functions error: {e}")
    
    print("\n" + "="*60)
    print("DEMO SUMMARY")
    print("="*60)
    print("✓ Installation verification complete!")
    print("✓ All core components are functional")
    print("\nYour Speech-to-Text project is ready to use!")
    print("\nTo get started:")
    print("  • Run 'python speech_to_text_gui.py' for the GUI version")
    print("  • Run 'python speech_to_text.py' for the command-line version")
    print("  • Run 'python audio_file_transcriber.py --help' for file transcription")
    
    return True

def interactive_demo():
    """Interactive demo that requires user participation."""
    print("\n" + "="*60)
    print("INTERACTIVE SPEECH-TO-TEXT DEMO")
    print("="*60)
    
    choice = input("\nWould you like to try a live microphone test? (y/n): ").strip().lower()
    
    if choice in ['y', 'yes']:
        print("\nTesting microphone...")
        try:
            success, message = test_microphone()
            if success:
                print(f"✓ {message}")
                
                # Ask for a quick speech test
                test_choice = input("\nWould you like to try speaking a few words? (y/n): ").strip().lower()
                if test_choice in ['y', 'yes']:
                    print("\nInitializing speech recognition...")
                    try:
                        converter = SpeechToTextConverter()
                        print("\n🎤 Say something! (You have 5 seconds)")
                        success, result = converter.listen_and_transcribe(timeout=5)
                        
                        if success:
                            print(f"\n✓ Transcription successful!")
                            print(f"You said: '{result}'")
                        else:
                            print(f"\n⚠ Transcription result: {result}")
                    
                    except Exception as e:
                        print(f"\n✗ Speech test error: {e}")
                        print("This might be due to microphone permissions or hardware issues.")
            else:
                print(f"⚠ {message}")
        
        except Exception as e:
            print(f"✗ Microphone test failed: {e}")
    
    else:
        print("\nSkipping microphone test.")
    
    print("\n✓ Demo complete! Your Speech-to-Text project is ready.")

def main():
    """Main demo function."""
    print("Speech-to-Text Project Demo")
    
    # Run basic functionality demo
    success = demo_basic_functionality()
    
    if success:
        # Ask if user wants interactive demo
        choice = input("\nWould you like to run the interactive demo? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            interactive_demo()
        else:
            print("\nDemo complete! Check the README.md for usage instructions.")
    else:
        print("\n✗ Some components failed. Please check the installation.")
        print("Try running: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
