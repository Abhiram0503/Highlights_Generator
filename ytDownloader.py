from pytube import YouTube
from sys import argv

link = argv[1]
# Download any sports video to be used to generate highlights
yt = YouTube(link)
yd = yt.streams.get_highest_resolution()
yd.download('output_folder')# downloader.py
from pytube import YouTube
import os

def download_youtube_video(link: str, output_folder: str = "output_folder") -> str:
    """
    Downloads a YouTube video to the given folder.
    Returns the path of the downloaded video.
    """
    os.makedirs(output_folder, exist_ok=True)
    print(f"📥 Downloading from: {link}")

    yt = YouTube(link)
    yd = yt.streams.get_highest_resolution()
    path = yd.download(output_folder)

    print(f"✅ Downloaded to: {path}")
    return path
