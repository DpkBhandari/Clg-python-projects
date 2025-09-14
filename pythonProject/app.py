# ---------------- Dependencies ----------------
import customtkinter as ctk
import os
import yt_dlp
import re


# ---------------- Helpers ----------------
def clean_filename(name):
    """Remove invalid characters for filenames"""
    return re.sub(r'[\\/*?:"<>|]', "", name)


def run_yt_dlp(url, save_path, audio_only=False):
    os.makedirs(save_path, exist_ok=True)

    if audio_only:
        # Download only audio and convert to mp3
        ydl_opts = {
            "outtmpl": f"{save_path}/%(title)s.%(ext)s",
            "format": "bestaudio/best",
            "postprocessors": [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}],
            "restrictfilenames": True,
        }
    else:
        ydl_opts = {
            "outtmpl": "downloads/videos/%(title)s.%(ext)s",
            "format": "bestvideo+bestaudio/best",  # <-- merge video+audio
            "merge_output_format": "mp4",  # <-- merge into mp4
            "restrictfilenames": True,
            "postprocessors": [],  # no extra processing
        }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return True, None
    except Exception as e:
        return False, str(e)


# ---------------- Functions ----------------
def download_video():
    url = url_entry.get().strip()
    if not url:
        return status_label.configure(text="⚠️ Video URL is missing")

    status_label.configure(text="⏳ Downloading Video...")
    ok, err = run_yt_dlp(url, "downloads/videos")
    if ok:
        status_label.configure(text="✅ Video Downloaded Successfully!")
    else:
        status_label.configure(text=f"❌ Error: {err}")


def download_playlist():
    url = url_entry.get().strip()
    if not url:
        return status_label.configure(text="⚠️ Playlist URL is missing")

    status_label.configure(text="⏳ Downloading Playlist...")

    # Playlist mode
    ydl_opts = {
        "outtmpl": "downloads/playlists/%(title)s.%(ext)s",
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "restrictfilenames": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        status_label.configure(text="🎉 Playlist Download Completed!")
    except Exception as e:
        status_label.configure(text=f"❌ Error: {str(e)}")


def extract_audio():
    url = url_entry.get().strip()
    if not url:
        return status_label.configure(text="⚠️ Video URL is missing")

    status_label.configure(text="⏳ Extracting Audio...")
    ok, err = run_yt_dlp(url, "downloads/audio", audio_only=True)
    if ok:
        status_label.configure(text="🎶 Audio Extracted Successfully!")
    else:
        status_label.configure(text=f"❌ Error: {err}")


# ---------------- UI ----------------
app = ctk.CTk()
app.title("YouTube Downloader & Audio Extractor - by Deepak Bhandari")
app.geometry("500x370")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

url_label = ctk.CTkLabel(app, text="Enter YouTube URL or Playlist URL:")
url_label.pack(pady=20)

url_entry = ctk.CTkEntry(app, width=400, placeholder_text="Paste URL here...")
url_entry.pack(pady=10)

# Buttons
download_btn = ctk.CTkButton(app, text="Download Video", command=download_video)
download_btn.pack(pady=10)

playlist_btn = ctk.CTkButton(app, text="Download Playlist", command=download_playlist)
playlist_btn.pack(pady=10)

extract_audio_btn = ctk.CTkButton(
    app, text="Extract Audio (MP3)", command=extract_audio
)
extract_audio_btn.pack(pady=10)

status_label = ctk.CTkLabel(app, text="Status: Waiting for input...")
status_label.pack(pady=10)

# Run App
app.mainloop()
