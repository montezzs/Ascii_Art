## Made by Tezlimão 🍋‍🟩 ##

import os
import time
import cv2
from PIL import Image
from tkinter import Tk, filedialog

ASCII_CHARS = "@%#*+=-:. "

def escolher_arquivo(tipos=[("Todos os arquivos", "*.*")]):
    root = Tk()
    root.withdraw()
    caminho = filedialog.askopenfilename(filetypes=tipos)
    root.destroy()
    return caminho

def escolher_pasta():
    root = Tk()
    root.withdraw()
    pasta = filedialog.askdirectory()
    root.destroy()
    return pasta

def gerar_ascii_de_imagem(imagem, largura=100, altura=None):
    if altura is None:
        proporcao = imagem.height / imagem.width
        altura = int(largura * proporcao * 0.55)  
    imagem = imagem.resize((largura, altura))
    imagem = imagem.convert("L")  
    pixels = imagem.getdata()
    ascii_str = "".join(ASCII_CHARS[pixel * (len(ASCII_CHARS)-1)//255] for pixel in pixels)

    ascii_img = ""
    for i in range(0, len(ascii_str), largura):
        ascii_img += ascii_str[i:i+largura] + "\n"
    return ascii_img

def gerar_ascii_imagem(caminho_imagem, largura=100, altura=None):
    imagem = Image.open(caminho_imagem)
    return gerar_ascii_de_imagem(imagem, largura, altura)

def gerar_ascii_video(caminho_video, largura=80):
    cap = cv2.VideoCapture(caminho_video)
    if not cap.isOpened():
        print("Erro ao abrir vídeo!")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        ascii_frame = gerar_ascii_de_imagem(frame_pil, largura=largura)

        os.system('cls' if os.name=='nt' else 'clear')
        print(ascii_frame)
        time.sleep(1/60)  

    cap.release()

def menu():
    while True:
        print("\n===== Menu ASCII =====")
        print("1. Gerar ASCII para fotos")
        print("2. Gerar ASCII para vídeos")
        print("3. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            caminho = escolher_arquivo([("Imagens", "*.png *.jpg *.jpeg *.bmp")])
            print ("Escolha um arquivo para converter em ASCII: ")
            if not caminho:
                continue
            salvar = escolher_pasta()
            print ("Escolha um arquivo para salvar a foto: ")
            largura = input("Digite a largura máxima (ex: 80): ")
            altura = input("Digite a altura máxima (ou deixe vazio): ")
            try:
                largura = int(largura)
            except:
                largura = 80
            try:
                altura = int(altura)
            except:
                altura = None

            ascii_art = gerar_ascii_imagem(caminho, largura, altura)
            print("\n" + ascii_art)
            nome = os.path.join(salvar, "ascii_output.txt")
            with open(nome, "w", encoding="utf-8") as f:
                f.write(ascii_art)
            print(f"\n✅ ASCII salvo em {nome}")

        elif escolha == "2":
            print ("Escolha um arquivo para carregar o video em ASCII: ")
            caminho = escolher_arquivo([("Vídeos", "*.mp4 *.avi *.mov *.mkv")])
            if not caminho:
                continue
            largura = input("Digite a largura máxima em caracteres (ex: 80): ")
            try:
                largura = int(largura)
            except:
                largura = 80
            print("\n🎬 Rodando vídeo em ASCII...")
            gerar_ascii_video(caminho, largura)

        elif escolha == "3":
            print("Obrigado! Até a próxima.")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()
