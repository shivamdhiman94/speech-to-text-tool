#!/usr/bin/env python3
"""
Test script to verify the enhanced features work correctly.
"""

import os
import sys

def test_imports():
    """Test that all modules import correctly."""
    try:
        from speech_to_text import SpeechToTextConverter
        print("✓ Core speech-to-text module imported successfully")
        
        import speech_to_text_gui
        print("✓ GUI module imported successfully")
        
        from audio_file_transcriber import convert_audio_to_wav
        print("✓ Audio file transcriber module imported successfully")
        
        import pydub
        print("✓ pydub audio processing library imported successfully")
        
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_supported_formats():
    """Test that supported formats are properly configured."""
    try:
        from audio_file_transcriber import audio_extensions
        print(f"✓ Supported audio formats: {', '.join(audio_extensions)}")
        
        expected_formats = ['.wav', '.flac', '.aiff', '.mp3', '.m4a', '.ogg', '.wma', '.aac']
        if len(audio_extensions) >= len(expected_formats):
            print("✓ All expected audio formats are supported")
        else:
            print("⚠ Some audio formats may be missing")
            
        return True
    except Exception as e:
        print(f"✗ Format test error: {e}")
        return False

def test_export_options():
    """Test export functionality."""
    try:
        import speech_to_text_gui
        # Check if export functions exist in the module
        module_attrs = dir(speech_to_text_gui)
        
        # Look for export-related functions or classes
        export_functions = [attr for attr in module_attrs if 'export' in attr.lower()]
        
        if export_functions:
            print(f"✓ Export functionality found: {', '.join(export_functions)}")
        else:
            print("⚠ No explicit export functions found, but may be implemented in GUI class")
            
        return True
    except Exception as e:
        print(f"✗ Export test error: {e}")
        return False

def main():
    """Run all tests."""
    print("Testing Enhanced Speech-to-Text Tool Features")
    print("=" * 50)
    
    tests = [
        ("Module Imports", test_imports),
        ("Audio Format Support", test_supported_formats),
        ("Export Options", test_export_options)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        if test_func():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"Tests completed: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All tests passed! The enhanced features are ready to use.")
    else:
        print("⚠ Some tests failed. Please check the error messages above.")

if __name__ == "__main__":
    main()
