# 🎤 Speech-to-Text Transcription Tool

A powerful and user-friendly Python application that converts audio recordings into text using advanced speech recognition technology.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-windows%20%7C%20linux%20%7C%20macOS-lightgrey.svg)

## ✨ Features

- **🎯 Real-time Speech Recognition** - Convert live audio input to text instantly
- **📁 Audio File Transcription** - Process pre-recorded audio files in multiple formats
- **🔄 Format Conversion** - Automatic conversion from MP3, M4A, OGG, WMA, AAC to WAV
- **📤 Multiple Export Options** - Save as TXT, RTF, JSON, or CSV with metadata
- **🖥️ GUI Application** - User-friendly graphical interface for easy operation
- **⌨️ Command Line Interface** - Powerful CLI for automation and scripting
- **🔄 Batch Processing** - Transcribe multiple files simultaneously
- **🌐 Multiple Engines** - Support for Google Speech Recognition and offline Sphinx
- **💾 Export Options** - Save transcriptions in various text formats
- **🎛️ Noise Handling** - Built-in ambient noise calibration

## 🚀 Quick Start

### Audio Format Support

The tool supports the following audio formats:
- **WAV** (Windows Audio)
- **FLAC** (Free Lossless Audio Codec)
- **AIFF** (Audio Interchange File Format)
- **MP3** (MPEG-1 Audio Layer III)
- **M4A** (MPEG-4 Audio)
- **OGG** (Ogg Vorbis)
- **WMA** (Windows Media Audio)
- **AAC** (Advanced Audio Coding)

All formats are automatically converted to WAV for processing.

## Export Options

You can save your transcriptions in multiple formats:
- **TXT** - Plain text
- **RTF** - Rich Text Format with formatting
- **JSON** - Structured data with metadata
- **CSV** - Comma-separated values for spreadsheet use

## Installation

1. Clone the repository:
```bash
git clone https://github.com/shivam-24-deep/speech-to-text-tool.git
cd speech-to-text-tool
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Install FFmpeg (required for audio format conversion):

**Windows:**
- Download FFmpeg from https://ffmpeg.org/download.html
- Add FFmpeg to your system PATH

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

4. Run the application:
```bash
# GUI Application (Recommended)
python speech_to_text_gui.py

# Command Line Interface
python speech_to_text.py

# Quick Demo
python demo.py
```

### Windows Users
Double-click `run.bat` for an interactive launcher menu.

## 📋 Requirements

- Python 3.7 or higher
- Internet connection (for Google Speech Recognition)
- Microphone (for real-time transcription)
- Audio files in supported formats: WAV, FLAC, AIFF

## 🎮 Usage Examples

### GUI Application
```bash
python speech_to_text_gui.py
```
Launch the graphical interface with buttons for recording, file upload, and transcription management.

### Single File Transcription
```bash
python audio_file_transcriber.py path/to/audio/file.wav
```

### Batch Processing
```bash
python audio_file_transcriber.py --batch /path/to/audio/folder/
```

### Real-time Transcription
```bash
python speech_to_text.py
```

## 🏗️ Project Structure

```
speech-to-text-tool/
├── speech_to_text.py           # Core speech recognition engine
├── speech_to_text_gui.py       # GUI application
├── audio_file_transcriber.py   # File processing tool
├── utils.py                    # Helper functions
├── demo.py                     # Testing and demonstration
├── run.bat                     # Windows launcher
├── requirements.txt            # Python dependencies
├── config.json                 # Configuration settings
├── speech_to_text_tutorial.ipynb  # Educational notebook
└── README.md                   # This file
```

## 🛠️ Configuration

The `config.json` file contains customizable settings:
- Recognition engine preferences
- Audio format settings
- GUI appearance options
- File handling parameters

## 🔧 Supported Audio Formats

| Format | Extension | Notes |
|--------|-----------|-------|
| WAV    | `.wav`    | Recommended for best quality |
| FLAC   | `.flac`   | Lossless compression |
| AIFF   | `.aiff`   | Uncompressed audio |

## 🌟 Recognition Engines

### Google Speech Recognition (Default)
- **Pros**: High accuracy, supports multiple languages
- **Cons**: Requires internet connection
- **Best for**: Production use, highest quality transcription

### CMU Sphinx (Offline)
- **Pros**: Works offline, no API limits
- **Cons**: Lower accuracy than cloud services
- **Best for**: Privacy-sensitive applications, offline use

## 📊 Performance

- **Real-time processing**: < 2 seconds latency
- **File processing**: Depends on file length and internet speed
- **Accuracy**: 85-95% (varies by audio quality and accent)
- **Supported languages**: 100+ (Google), English (Sphinx)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Use Cases

- **Meeting Transcription** - Convert recorded meetings to searchable text
- **Content Creation** - Transcribe podcasts, interviews, and videos
- **Accessibility** - Assist hearing-impaired users
- **Note Taking** - Voice-to-text for quick note capture
- **Language Learning** - Practice pronunciation and comprehension
- **Research** - Transcribe interviews and focus groups

## 🐛 Troubleshooting

### Common Issues

**Microphone not detected:**
- Check system microphone permissions
- Ensure microphone is not used by other applications

**Poor transcription quality:**
- Use a high-quality microphone
- Minimize background noise
- Speak clearly and at moderate pace

**Installation issues:**
- Ensure Python 3.7+ is installed
- Try installing dependencies individually
- Check firewall settings for internet access

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [SpeechRecognition](https://github.com/Uberi/speech_recognition) library
- Google Speech Recognition API
- CMU Sphinx speech recognition toolkit
- Python community for excellent documentation

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/shivam-24-deep/speech-to-text-tool/issues) page
2. Run `python demo.py` to test your installation
3. Create a new issue with detailed information

---

⭐ **Star this repository if you find it helpful!** ⭐
