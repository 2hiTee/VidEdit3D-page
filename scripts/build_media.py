#!/usr/bin/env python3
"""Build the project page's video and poster from the final demo MP4."""
import argparse
import hashlib
import re
import subprocess
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demo", type=Path, help="Final demo MP4 with its original soundtrack")
    source = parser.parse_args().demo.resolve(strict=True)
    site = Path(__file__).resolve().parents[1]
    media = site / "media"

    with tempfile.TemporaryDirectory(prefix=".demo-", dir=media) as directory:
        video = Path(directory) / "full-demo.mp4"
        poster = Path(directory) / "hero.jpg"
        ffmpeg = ["ffmpeg", "-nostdin", "-v", "error", "-i", str(source)]
        subprocess.run(ffmpeg + [
            "-map", "0:v:0", "-map", "0:a:0", "-map_metadata", "-1", "-map_chapters", "-1",
            "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-maxrate", "4200k",
            "-bufsize", "8400k", "-pix_fmt", "yuv420p", "-c:a", "copy",
            "-movflags", "+faststart", str(video),
        ], check=True)
        subprocess.run(ffmpeg + [
            "-ss", "1.6", "-map", "0:v:0", "-frames:v", "1",
            "-q:v", "2", "-update", "1", str(poster),
        ], check=True)

        index = site / "index.html"
        html = index.read_text()
        for asset in (video, poster):
            with asset.open("rb") as stream:
                version = hashlib.file_digest(stream, "sha256").hexdigest()[:12]
            url = f"media/{asset.name}"
            html = re.sub(re.escape(url) + r'(?:\?v=[a-zA-Z0-9]+)?(?=")', f"{url}?v={version}", html)
        video.replace(media / video.name)
        poster.replace(media / poster.name)
        index.write_text(html)


if __name__ == "__main__":
    main()
