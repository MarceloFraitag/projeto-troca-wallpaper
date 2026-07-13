import shutil
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime
from decouple import config

def enviar_wallpaper():
    # Carrega o caminho do arquivo .env
    destino_dir = config('WALLPAPER_PATH', default=r"C:\Temp")
    
    # Seleção do arquivo
    caminho_origem = filedialog.askopenfilename(
        title="Selecione o novo Wallpaper", 
        filetypes=[("Imagens", "*.jpg *.jpeg *.png")]
    )
    
    if not caminho_origem:
        return

    try:
        # Verifica se o diretório existe e se temos permissão de escrita
        if not os.path.exists(destino_dir):
            messagebox.showerror("Erro", f"O diretório não foi encontrado:\n{destino_dir}")
            return
            
        if not os.access(destino_dir, os.W_OK):
            messagebox.showerror("Erro", "Sem permissão de escrita no destino.")
            return

        # Destino principal (substituição)
        arquivo_alvo = os.path.join(destino_dir, "wallpaper.jpg")
        shutil.copy2(caminho_origem, arquivo_alvo)
        
        # Backup com timestamp
        timestamp = datetime.now().strftime("%d-%m-%Y_%H-%M")
        copia_historico = os.path.join(destino_dir, f"backup_{timestamp}.jpg")
        shutil.copy2(caminho_origem, copia_historico)
        
        messagebox.showinfo("Sucesso", "Wallpaper atualizado e backup criado!")
        
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao processar arquivo:\n{str(e)}")

# Configuração da interface gráfica
root = tk.Tk()
root.title("Atualizador de Wallpaper")
root.geometry("350x150")

# Botão para iniciar
btn = tk.Button(root, text="Selecionar e Enviar Wallpaper", command=enviar_wallpaper)
btn.pack(expand=True)

# Loop principal
root.mainloop()