import yt_dlp
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import threading
import os

cancel = False
tlvideo = 0
curvideo = 0

def fin():
    statusl.config(text="Finish")


def proc(d):
    global cancel
    global curvideo
    global tlvideo

    if cancel:
        raise Exception("Cancelled")

    if d["status"] == "downloading":

        downloaded = d.get("downloaded_bytes", 0)
        total = d.get("total_bytes") or d.get("total_bytes_estimate")


        if total:
            val = downloaded / total * 100
            per = f"{val:.1f}%"
            window.after(0, lambda v=val, p=per: ui(v, p))


    elif d["status"] == "finished":
        if playlist_var.get() and tlvideo > 0:
            curvideo = curvideo + 1
            window.after(0,lambda cur=curvideo,tl=tlvideo:playlist_count.config(text=f"Youtube Videos is Downloaded {cur} / {tl}"))
        window.after(0,fin)                 


def ui(val,per):
    canvas.coords(bar, 0, 0, (val/100)*450, 20)
    statusl.config(text=per)
    window.update_idletasks()


def downloader():
    url = url_entry.get()
    choice = format_var.get()
    playlist_choice = playlist_var.get()

    global tlvideo
    global curvideo

    tlvideo = 0
    curvideo = 0

    if not url:
        messagebox.showerror("Error", "Error please try again")
        return

    options_down = {
        "progress_hooks": [proc],
        "noplaylist": not playlist_choice
    }

    if choice == "MP3":

        options_down.update({
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192"
            }]
        })

    else:

        options_down.update({
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4"
        })

    if playlist_choice:

        playlist_count.config(
            text="playlist is downloading please wait"
        )

        try:

            with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
                info = ydl.extract_info(
                    url,
                    download=False
                )

            if "entries" in info:

                tlvideo = len(
                    [entry for entry in info["entries"] if entry]
                )

                playlist_count.config(
                    text=f"Starting 0 / {tlvideo}"
                )

        except Exception:

            playlist_count.config(
                text="Counting videos..."
            )

    statusl.config(text="Download is starting...")

    threading.Thread(target=down2,args=(url, options_down),daemon=True).start()

def down2(url, options_down):

    try:

        with yt_dlp.YoutubeDL(options_down) as ydl:
            ydl.download([url])

    except Exception as e:

        if not cancel:

            window.after(
                0,
                lambda err=e:
                messagebox.showerror(
                    "Error try again",
                    str(err)
                )
            )

window = tk.Tk()
window.title("STAM Downloader mp3 mp4")
window.geometry("500x350")

title_window=tk.Label(window ,text="STAM Downloader", font=("Arial",16))

title_window.pack(pady=10)

tk.Label(window ,text="Your URL: ").pack()

url_entry = tk.Entry(window, width=50)
url_entry.pack(pady=5)
format_var = tk.StringVar(value="MP3")

tk.Label(window,text="Choose format you want").pack()

tk.Radiobutton(window,text="MP3", variable=format_var, value="MP3").pack()
tk.Radiobutton(window,text="MP4", variable=format_var, value="MP4").pack()

playlist_var = tk.BooleanVar()
tk.Checkbutton(window,text="playlist", variable=playlist_var).pack()

d_buttondown = tk.Button(window, text="Download", command=downloader)
d_buttondown.pack(pady=10)

statusl = tk.Label(window,text="Are you Ready?")
statusl.pack()

canvas = tk.Canvas(window, width=450, height=20, bg="white", highlightthickness=0)
canvas.pack(pady=10)

playlist_count = tk.Label(window,text="")
playlist_count.pack()

bar = canvas.create_rectangle(0, 0, 0, 20, fill="blue", width=0)


window.mainloop()


