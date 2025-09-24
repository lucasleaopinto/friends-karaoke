import tkinter as tk
from tkinter import messagebox
from app.controllers.video_controller import VideoController

def start_download():
    
    video_url =  url_entry.get()
    
    if not video_url:
        messagebox.showerror("Erro", "Por favor, insira uma URL valida")
        return
    
    output__path = VideoController.download_video(video_url=video_url)
    if output__path:
        messagebox.showinfo("Sucesso",f"Video baixo em: {output__path}")
    else:
        messagebox.showerror("Error","Falha ao baixar o video")

#janela principaç
root = tk.Tk()
root.tittle("Downloader de video")

# Layout
tk.Label(root, text="URL do Video").pack(pady=5)
url_entry =  tk.Entry(root, width=50)
url_entry.pack(pady=5)

download_button = tk.Button(root, text="Baixar Video", command=start_download)
download_button.pack(pady=10)

#inicio da interface
root.mainloop()
