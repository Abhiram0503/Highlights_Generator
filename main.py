# main.py
import sys
from ytDownloader import download_youtube_video
from highlights import generate_highlights

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <YouTube_Link>")
        return

    link = sys.argv[1]
    output_folder = "output_folder"

    # Step 1 — Download video
    video_path = download_youtube_video(link, output_folder)

    # Step 2 — Generate highlights
    generate_highlights(video_path, output_folder)

if __name__ == "__main__":
    main()
