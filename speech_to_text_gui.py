"""
Speech-to-Text GUI Application

A user-friendly graphical interface for the speech-to-text transcription tool.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import threading
from speech_to_text import SpeechToTextConverter
import os
from datetime import datetime
from pydub import AudioSegment
import tempfile
import json

class SpeechToTextGUI:
    """
    GUI application for speech-to-text transcription.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Speech-to-Text Transcription Tool")
        self.root.geometry("800x600")
        
        # Initialize converter
        self.converter = None
        self.is_listening = False
        self.transcription_history = []
        
        self.setup_gui()
        
    def setup_gui(self):
        """Set up the GUI components."""
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Speech-to-Text Transcription Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Recognition engine selection
        ttk.Label(main_frame, text="Recognition Engine:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.engine_var = tk.StringVar(value="google")
        engine_combo = ttk.Combobox(main_frame, textvariable=self.engine_var, 
                                   values=["google", "sphinx"], state="readonly", width=15)
        engine_combo.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        # Initialize button
        self.init_button = ttk.Button(main_frame, text="Initialize", command=self.initialize_converter)
        self.init_button.grid(row=1, column=2, sticky=tk.W, padx=(10, 0), pady=5)
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Click 'Initialize' to start", foreground="blue")
        self.status_label.grid(row=2, column=0, columnspan=3, sticky=tk.W, pady=5)
        
        # Control buttons frame
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=3, column=0, columnspan=3, pady=10, sticky=tk.W)
        
        # Buttons
        self.listen_button = ttk.Button(control_frame, text="Start Listening", 
                                       command=self.toggle_listening, state="disabled")
        self.listen_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.record_button = ttk.Button(control_frame, text="Record & Transcribe", 
                                       command=self.record_and_transcribe, state="disabled")
        self.record_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.file_button = ttk.Button(control_frame, text="Transcribe File", 
                                     command=self.transcribe_file, state="disabled")
        self.file_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_button = ttk.Button(control_frame, text="Clear", command=self.clear_text)
        self.clear_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.save_button = ttk.Button(control_frame, text="Save", command=self.save_transcription)
        self.save_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.export_button = ttk.Button(control_frame, text="Export Options", command=self.show_export_menu)
        self.export_button.pack(side=tk.LEFT)
        
        # Text area for transcriptions
        text_frame = ttk.LabelFrame(main_frame, text="Transcription Results", padding="5")
        text_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        
        self.text_area = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, width=70, height=20)
        self.text_area.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Progress bar (initially hidden)
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        
    def initialize_converter(self):
        """Initialize the speech recognition converter."""
        def init_thread():
            try:
                self.update_status("Initializing speech recognition...", "blue")
                self.show_progress()
                
                self.converter = SpeechToTextConverter(self.engine_var.get())
                
                self.hide_progress()
                self.update_status("Ready for speech recognition!", "green")
                
                # Enable buttons
                self.listen_button.config(state="normal")
                self.record_button.config(state="normal")
                self.file_button.config(state="normal")
                self.init_button.config(state="disabled")
                
            except Exception as e:
                self.hide_progress()
                self.update_status(f"Initialization failed: {str(e)}", "red")
                messagebox.showerror("Error", f"Failed to initialize: {str(e)}")
        
        # Run initialization in separate thread
        threading.Thread(target=init_thread, daemon=True).start()
    
    def toggle_listening(self):
        """Toggle continuous listening mode."""
        if not self.is_listening:
            self.start_listening()
        else:
            self.stop_listening()
    
    def start_listening(self):
        """Start continuous speech recognition."""
        self.is_listening = True
        self.listen_button.config(text="Stop Listening")
        self.update_status("Listening for speech... (Speak now)", "green")
        
        def listen_thread():
            while self.is_listening:
                try:
                    success, result = self.converter.listen_and_transcribe(timeout=1, phrase_time_limit=5)
                    
                    if success:
                        # Add transcription to text area
                        timestamp = datetime.now().strftime("%H:%M:%S")
                        self.append_text(f"[{timestamp}] {result}\n")
                        self.transcription_history.append(result)
                    elif "No speech detected" not in result and "timeout" not in result.lower():
                        self.update_status(f"Recognition error: {result}", "red")
                        
                except Exception as e:
                    self.update_status(f"Listening error: {str(e)}", "red")
                    break
        
        # Start listening in separate thread
        threading.Thread(target=listen_thread, daemon=True).start()
    
    def stop_listening(self):
        """Stop continuous speech recognition."""
        self.is_listening = False
        self.listen_button.config(text="Start Listening")
        self.update_status("Stopped listening", "blue")
    
    def record_and_transcribe(self):
        """Record audio and transcribe it."""
        def record_thread():
            try:
                # Get recording duration
                duration_dialog = tk.Toplevel(self.root)
                duration_dialog.title("Recording Duration")
                duration_dialog.geometry("300x150")
                duration_dialog.transient(self.root)
                duration_dialog.grab_set()
                
                ttk.Label(duration_dialog, text="Recording duration (seconds):").pack(pady=10)
                duration_var = tk.StringVar(value="5")
                duration_entry = ttk.Entry(duration_dialog, textvariable=duration_var, width=10)
                duration_entry.pack(pady=5)
                
                result_var = tk.StringVar()
                
                def on_ok():
                    result_var.set(duration_var.get())
                    duration_dialog.destroy()
                
                def on_cancel():
                    result_var.set("")
                    duration_dialog.destroy()
                
                button_frame = ttk.Frame(duration_dialog)
                button_frame.pack(pady=20)
                ttk.Button(button_frame, text="OK", command=on_ok).pack(side=tk.LEFT, padx=5)
                ttk.Button(button_frame, text="Cancel", command=on_cancel).pack(side=tk.LEFT, padx=5)
                
                duration_dialog.wait_window()
                
                if not result_var.get():
                    return
                
                try:
                    duration = int(result_var.get())
                except ValueError:
                    messagebox.showerror("Error", "Please enter a valid number")
                    return
                
                self.update_status(f"Recording for {duration} seconds...", "blue")
                self.show_progress()
                
                # Record audio
                filename = f"temp_recording_{int(datetime.now().timestamp())}.wav"
                if self.converter.record_audio(duration, filename):
                    self.update_status("Transcribing recorded audio...", "blue")
                    
                    # Transcribe the recorded audio
                    success, result = self.converter.transcribe_audio_file(filename)
                    
                    if success:
                        timestamp = datetime.now().strftime("%H:%M:%S")
                        self.append_text(f"[{timestamp}] Recorded: {result}\n")
                        self.transcription_history.append(result)
                        self.update_status("Recording transcribed successfully!", "green")
                    else:
                        self.update_status(f"Transcription failed: {result}", "red")
                        messagebox.showerror("Error", f"Transcription failed: {result}")
                    
                    # Clean up temporary file
                    try:
                        os.remove(filename)
                    except:
                        pass
                else:
                    self.update_status("Recording failed", "red")
                    messagebox.showerror("Error", "Recording failed")
                
                self.hide_progress()
                
            except Exception as e:
                self.hide_progress()
                self.update_status(f"Recording error: {str(e)}", "red")
                messagebox.showerror("Error", f"Recording error: {str(e)}")
        
        threading.Thread(target=record_thread, daemon=True).start()
    
    def convert_audio_to_wav(self, input_file):
        """Convert various audio formats to WAV for speech recognition."""
        try:
            if input_file.lower().endswith('.wav'):
                return input_file
            
            self.update_status("Converting audio to WAV format...", "blue")
            
            audio = AudioSegment.from_file(input_file)
            audio = audio.set_frame_rate(16000).set_channels(1)
            
            temp_dir = tempfile.gettempdir()
            base_name = os.path.splitext(os.path.basename(input_file))[0]
            temp_wav = os.path.join(temp_dir, f"{base_name}_converted.wav")
            
            audio.export(temp_wav, format="wav")
            return temp_wav
            
        except Exception as e:
            self.update_status(f"Audio conversion error: {str(e)}", "red")
            return None

    def transcribe_file(self):
        """Transcribe an audio file."""
        file_path = filedialog.askopenfilename(
            title="Select Audio File",
            filetypes=[
                ("All Supported Audio", "*.wav *.flac *.aiff *.mp3 *.m4a *.ogg *.wma *.aac"),
                ("WAV Files", "*.wav"),
                ("FLAC Files", "*.flac"),
                ("AIFF Files", "*.aiff"),
                ("MP3 Files", "*.mp3"),
                ("M4A Files", "*.m4a"),
                ("OGG Files", "*.ogg"),
                ("WMA Files", "*.wma"),
                ("AAC Files", "*.aac"),
                ("All Files", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        def transcribe_thread():
            try:
                self.update_status("Processing audio file...", "blue")
                self.show_progress()
                
                # Convert audio to WAV if needed
                wav_file = self.convert_audio_to_wav(file_path)
                if not wav_file:
                    self.hide_progress()
                    return
                
                success, result = self.converter.transcribe_audio_file(wav_file)
                
                # Clean up temporary file if it was created
                if wav_file != file_path and os.path.exists(wav_file):
                    try:
                        os.remove(wav_file)
                    except:
                        pass
                
                self.hide_progress()
                
                if success:
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    filename = os.path.basename(file_path)
                    self.append_text(f"[{timestamp}] File '{filename}': {result}\n")
                    self.transcription_history.append(result)
                    self.update_status("File transcribed successfully!", "green")
                else:
                    self.update_status(f"Transcription failed: {result}", "red")
                    messagebox.showerror("Error", f"Transcription failed: {result}")
                    
            except Exception as e:
                self.hide_progress()
                self.update_status(f"File transcription error: {str(e)}", "red")
                messagebox.showerror("Error", f"File transcription error: {str(e)}")
        
        threading.Thread(target=transcribe_thread, daemon=True).start()
    
    def clear_text(self):
        """Clear the text area."""
        self.text_area.delete(1.0, tk.END)
        self.transcription_history.clear()
        self.update_status("Text cleared", "blue")
    
    def show_export_menu(self):
        """Show export options menu."""
        if not self.text_area.get(1.0, tk.END).strip():
            messagebox.showwarning("Warning", "No transcription to export")
            return
        
        export_window = tk.Toplevel(self.root)
        export_window.title("Export Options")
        export_window.geometry("400x300")
        export_window.transient(self.root)
        export_window.grab_set()
        
        # Export format selection
        format_frame = ttk.LabelFrame(export_window, text="Export Format", padding="10")
        format_frame.pack(fill="x", padx=10, pady=5)
        
        format_var = tk.StringVar(value="txt")
        
        ttk.Radiobutton(format_frame, text="Plain Text (.txt)", 
                       variable=format_var, value="txt").pack(anchor="w")
        ttk.Radiobutton(format_frame, text="Rich Text (.rtf)", 
                       variable=format_var, value="rtf").pack(anchor="w")
        ttk.Radiobutton(format_frame, text="JSON (.json)", 
                       variable=format_var, value="json").pack(anchor="w")
        ttk.Radiobutton(format_frame, text="CSV (.csv)", 
                       variable=format_var, value="csv").pack(anchor="w")
        
        # Export options
        options_frame = ttk.LabelFrame(export_window, text="Export Options", padding="10")
        options_frame.pack(fill="x", padx=10, pady=5)
        
        include_timestamp = tk.BooleanVar(value=True)
        include_metadata = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="Include timestamps", 
                       variable=include_timestamp).pack(anchor="w")
        ttk.Checkbutton(options_frame, text="Include metadata", 
                       variable=include_metadata).pack(anchor="w")
        
        # Buttons
        button_frame = ttk.Frame(export_window)
        button_frame.pack(fill="x", padx=10, pady=10)
        
        def export_file():
            self.export_transcription(format_var.get(), include_timestamp.get(), include_metadata.get())
            export_window.destroy()
        
        ttk.Button(button_frame, text="Export", command=export_file).pack(side="right", padx=5)
        ttk.Button(button_frame, text="Cancel", command=export_window.destroy).pack(side="right")

    def export_transcription(self, format_type, include_timestamp, include_metadata):
        """Export transcription in different formats."""
        extensions = {
            "txt": ".txt",
            "rtf": ".rtf", 
            "json": ".json",
            "csv": ".csv"
        }
        
        file_types = {
            "txt": [("Text Files", "*.txt")],
            "rtf": [("Rich Text Files", "*.rtf")],
            "json": [("JSON Files", "*.json")],
            "csv": [("CSV Files", "*.csv")]
        }
        
        file_path = filedialog.asksaveasfilename(
            title=f"Export as {format_type.upper()}",
            defaultextension=extensions[format_type],
            filetypes=file_types[format_type] + [("All Files", "*.*")]
        )
        
        if file_path:
            try:
                content = self.text_area.get(1.0, tk.END).strip()
                
                if format_type == "txt":
                    self.export_as_text(file_path, content, include_timestamp, include_metadata)
                elif format_type == "rtf":
                    self.export_as_rtf(file_path, content, include_timestamp, include_metadata)
                elif format_type == "json":
                    self.export_as_json(file_path, content, include_timestamp, include_metadata)
                elif format_type == "csv":
                    self.export_as_csv(file_path, content, include_timestamp, include_metadata)
                
                self.update_status(f"Exported to {file_path}", "green")
                messagebox.showinfo("Success", f"Successfully exported to:\n{file_path}")
                
            except Exception as e:
                self.update_status(f"Export error: {str(e)}", "red")
                messagebox.showerror("Error", f"Failed to export file:\n{str(e)}")

    def export_as_text(self, file_path, content, include_timestamp, include_metadata):
        """Export as plain text."""
        with open(file_path, 'w', encoding='utf-8') as f:
            if include_metadata:
                f.write("Speech-to-Text Transcription Results\n")
                f.write("=" * 50 + "\n")
                if include_timestamp:
                    f.write(f"Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total Words: {len(content.split())}\n")
                f.write(f"Total Characters: {len(content)}\n")
                f.write("=" * 50 + "\n\n")
            f.write(content)

    def export_as_rtf(self, file_path, content, include_timestamp, include_metadata):
        """Export as Rich Text Format."""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(r"{\rtf1\ansi\deff0 {\fonttbl {\f0 Times New Roman;}}") 
            if include_metadata:
                f.write(r"\f0\fs24 \b Speech-to-Text Transcription Results\b0\par")
                if include_timestamp:
                    f.write(f"\\par Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\\par")
                f.write(f"\\par Total Words: {len(content.split())}\\par")
                f.write("\\par\\par")
            f.write(content.replace('\n', '\\par '))
            f.write("}")

    def export_as_json(self, file_path, content, include_timestamp, include_metadata):
        """Export as JSON."""
        data = {"transcription": content}
        if include_metadata:
            data["metadata"] = {
                "word_count": len(content.split()),
                "character_count": len(content),
                "line_count": len(content.split('\n'))
            }
            if include_timestamp:
                data["metadata"]["export_date"] = datetime.now().isoformat()
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def export_as_csv(self, file_path, content, include_timestamp, include_metadata):
        """Export as CSV."""
        import csv
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if include_metadata:
                writer.writerow(['Field', 'Value'])
                if include_timestamp:
                    writer.writerow(['Export Date', datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
                writer.writerow(['Word Count', len(content.split())])
                writer.writerow(['Character Count', len(content)])
                writer.writerow([''])
                writer.writerow(['Transcription'])
            
            # Split content into lines and write each as a row
            for line in content.split('\n'):
                if line.strip():
                    writer.writerow([line.strip()])

    def save_transcription(self):
        """Save transcriptions to a file."""
        if not self.text_area.get(1.0, tk.END).strip():
            messagebox.showwarning("Warning", "No transcription to save")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Transcription",
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write("Speech-to-Text Transcription Results\n")
                    f.write("=" * 50 + "\n\n")
                    f.write(self.text_area.get(1.0, tk.END))
                
                self.update_status(f"Transcription saved to {file_path}", "green")
                messagebox.showinfo("Success", f"Transcription saved to:\n{file_path}")
                
            except Exception as e:
                self.update_status(f"Save error: {str(e)}", "red")
                messagebox.showerror("Error", f"Failed to save file:\n{str(e)}")
    
    def append_text(self, text):
        """Append text to the text area."""
        self.text_area.insert(tk.END, text)
        self.text_area.see(tk.END)
    
    def update_status(self, message, color="black"):
        """Update the status label."""
        self.status_label.config(text=message, foreground=color)
        self.root.update_idletasks()
    
    def show_progress(self):
        """Show the progress bar."""
        self.progress.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        self.progress.start()
    
    def hide_progress(self):
        """Hide the progress bar."""
        self.progress.stop()
        self.progress.grid_remove()

def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = SpeechToTextGUI(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("Application closed by user")

if __name__ == "__main__":
    main()
