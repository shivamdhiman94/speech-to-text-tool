"""
Speech-to-Text Core Module

This module provides the core functionality for speech recognition
using various recognition engines.
"""

import speech_recognition as sr
import pyaudio
import wave
import time
from typing import Optional, Tuple
import os

class SpeechToTextConverter:
    """
    Main class for handling speech-to-text conversion operations.
    """
    
    def __init__(self, recognition_engine='google'):
        """
        Initialize the speech-to-text converter.
        
        Args:
            recognition_engine (str): The recognition engine to use
                                    ('google', 'sphinx', 'wit', 'bing')
        """
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.recognition_engine = recognition_engine
        
        # Adjust for ambient noise
        print("Calibrating microphone for ambient noise... Please wait.")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Calibration complete!")
    
    def listen_and_transcribe(self, timeout=5, phrase_time_limit=None) -> Tuple[bool, str]:
        """
        Listen to microphone input and transcribe speech to text.
        
        Args:
            timeout (int): Seconds to wait for speech before giving up
            phrase_time_limit (int): Maximum seconds for a phrase
            
        Returns:
            Tuple[bool, str]: (success, transcription_or_error_message)
        """
        try:
            print("Listening for speech...")
            with self.microphone as source:
                # Listen for audio input
                audio = self.recognizer.listen(source, timeout=timeout, 
                                             phrase_time_limit=phrase_time_limit)
            
            print("Processing speech...")
            
            # Recognize speech using the specified engine
            if self.recognition_engine == 'google':
                text = self.recognizer.recognize_google(audio)
            elif self.recognition_engine == 'sphinx':
                text = self.recognizer.recognize_sphinx(audio)
            elif self.recognition_engine == 'wit':
                # You would need to set up Wit.ai API key
                text = self.recognizer.recognize_wit(audio, key="YOUR_WIT_AI_KEY")
            elif self.recognition_engine == 'bing':
                # You would need to set up Microsoft Bing API key
                text = self.recognizer.recognize_bing(audio, key="YOUR_BING_KEY")
            else:
                return False, f"Unsupported recognition engine: {self.recognition_engine}"
            
            return True, text
            
        except sr.WaitTimeoutError:
            return False, "No speech detected within timeout period"
        except sr.UnknownValueError:
            return False, "Could not understand the audio"
        except sr.RequestError as e:
            return False, f"Recognition service error: {e}"
        except Exception as e:
            return False, f"Unexpected error: {e}"
    
    def transcribe_audio_file(self, audio_file_path: str) -> Tuple[bool, str]:
        """
        Transcribe an audio file to text.
        
        Args:
            audio_file_path (str): Path to the audio file
            
        Returns:
            Tuple[bool, str]: (success, transcription_or_error_message)
        """
        try:
            if not os.path.exists(audio_file_path):
                return False, f"Audio file not found: {audio_file_path}"
            
            print(f"Loading audio file: {audio_file_path}")
            
            with sr.AudioFile(audio_file_path) as source:
                # Read the entire audio file
                audio = self.recognizer.record(source)
            
            print("Transcribing audio file...")
            
            # Recognize speech using the specified engine
            if self.recognition_engine == 'google':
                text = self.recognizer.recognize_google(audio)
            elif self.recognition_engine == 'sphinx':
                text = self.recognizer.recognize_sphinx(audio)
            else:
                return False, f"Engine {self.recognition_engine} not supported for file transcription"
            
            return True, text
            
        except sr.UnknownValueError:
            return False, "Could not understand the audio in the file"
        except sr.RequestError as e:
            return False, f"Recognition service error: {e}"
        except Exception as e:
            return False, f"Error processing audio file: {e}"
    
    def record_audio(self, duration: int, output_file: str = "recorded_audio.wav") -> bool:
        """
        Record audio from microphone and save to file.
        
        Args:
            duration (int): Recording duration in seconds
            output_file (str): Output filename
            
        Returns:
            bool: Success status
        """
        try:
            # Audio recording parameters
            chunk = 1024
            format = pyaudio.paInt16
            channels = 1
            rate = 44100
            
            audio = pyaudio.PyAudio()
            
            print(f"Recording for {duration} seconds...")
            
            # Start recording
            stream = audio.open(format=format,
                              channels=channels,
                              rate=rate,
                              input=True,
                              frames_per_buffer=chunk)
            
            frames = []
            
            for i in range(0, int(rate / chunk * duration)):
                data = stream.read(chunk)
                frames.append(data)
                
                # Progress indicator
                if i % (rate // chunk) == 0:
                    print(f"Recording... {i // (rate // chunk) + 1}/{duration}")
            
            print("Recording finished!")
            
            # Stop and close the stream
            stream.stop_stream()
            stream.close()
            audio.terminate()
            
            # Save the recorded audio
            with wave.open(output_file, 'wb') as wf:
                wf.setnchannels(channels)
                wf.setsampwidth(audio.get_sample_size(format))
                wf.setframerate(rate)
                wf.writeframes(b''.join(frames))
            
            print(f"Audio saved as: {output_file}")
            return True
            
        except Exception as e:
            print(f"Error recording audio: {e}")
            return False
    
    def continuous_transcription(self, callback_function=None):
        """
        Continuously listen and transcribe speech.
        
        Args:
            callback_function: Function to call with transcription results
        """
        print("Starting continuous transcription. Press Ctrl+C to stop.")
        print("Speak into the microphone...")
        
        try:
            while True:
                success, result = self.listen_and_transcribe(timeout=1, phrase_time_limit=5)
                
                if success:
                    print(f"Transcription: {result}")
                    if callback_function:
                        callback_function(result)
                elif "No speech detected" not in result:
                    print(f"Error: {result}")
                
                time.sleep(0.1)  # Brief pause
                
        except KeyboardInterrupt:
            print("\nContinuous transcription stopped.")

def main():
    """
    Demo function showing basic usage of the SpeechToTextConverter.
    """
    print("=== Speech-to-Text Transcription Tool ===")
    print("\n")
    
    # Initialize the converter
    converter = SpeechToTextConverter()
    
    while True:
        print("\nChoose an option:")
        print("1. Single speech recognition")
        print("2. Continuous speech recognition")
        print("3. Record and transcribe")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\nSingle Speech Recognition Mode")
            success, result = converter.listen_and_transcribe(timeout=10)
            if success:
                print(f"\nTranscription: {result}")
            else:
                print(f"\nError: {result}")
        
        elif choice == '2':
            print("\nContinuous Speech Recognition Mode")
            converter.continuous_transcription()
        
        elif choice == '3':
            duration = input("Enter recording duration in seconds (default 5): ").strip()
            try:
                duration = int(duration) if duration else 5
            except ValueError:
                duration = 5
            
            filename = f"recording_{int(time.time())}.wav"
            if converter.record_audio(duration, filename):
                print("\nTranscribing recorded audio...")
                success, result = converter.transcribe_audio_file(filename)
                if success:
                    print(f"\nTranscription: {result}")
                else:
                    print(f"\nError: {result}")
        
        elif choice == '4':
            print("Thank you for using the Speech-to-Text Tool!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
