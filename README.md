# STAM Downloader

This program is designed for downloading videos and audio from YouTube. It supports downloading single files in MP3 or MP4 format, as well as full playlists in both MP3 and MP4 formats. To run the program, two external dependencies are required: yt-dlp and FFmpeg.

```bash
pip install -r requirements.txt
python3 'stam_downloader.py'
```
When run the commands it will open one window. Is the downloader

![STAM_Downloader](downloader.png)

The application allows you to download YouTube content in different formats. You can choose between a single video (MP4) or audio only (MP3). If you enable the playlist option and paste a playlist link, the program will automatically download all videos in that playlist. After selecting your preferred option, simply click the “Download” button and the file will be saved in the format you selected.


## Installation (Debian / Ubuntu / Kali)

Download `stam-downloader.deb` from the [Releases](https://github.com/giannistamoulakatos/STAM_Downloader/releases/latest) page, then run:

```bash
sudo apt install ./stam-downloader.deb
```

The required dependencies (`yt-dlp` and `ffmpeg`) are installed automatically.

## Usage

After installation, open **STAM Downloader** from your application menu, or run it from the terminal:

```bash
stam-downloader
```

## Uninstall

```bash
sudo apt remove stam-downloader
```

## Disclaimer

This tool is for personal use. You are responsible for following the terms of service of the websites you download from and the copyright laws in your country.