from PIL import Image
import matplotlib.pyplot as plt


def converter_para_cinza(imagem_rgb):
    """Converte uma imagem RGB para escala de cinza (0 a 255) manualmente."""
    largura, altura = imagem_rgb.size
    imagem_cinza = Image.new("L", (largura, altura))

    pixels_rgb = imagem_rgb.load()
    pixels_cinza = imagem_cinza.load()

    for y in range(altura):
        for x in range(largura):
            r, g, b = pixels_rgb[x, y][:3]
            cinza = int(0.299 * r + 0.587 * g + 0.114 * b)
            pixels_cinza[x, y] = cinza

    return imagem_cinza


def binarizar_imagem(imagem_cinza, limiar=127):
    """Converte uma imagem em níveis de cinza para preto e branco (0 e 255)."""
    largura, altura = imagem_cinza.size
    imagem_binaria = Image.new("L", (largura, altura))

    pixels_cinza = imagem_cinza.load()
    pixels_binaria = imagem_binaria.load()

    for y in range(altura):
        for x in range(largura):
            valor = pixels_cinza[x, y]
            pixels_binaria[x, y] = 255 if valor > limiar else 0

    return imagem_binaria


def main():
    # 1. Carregar a imagem de entrada (substitua pelo caminho da sua imagem)
    caminho_imagem = "images/images.jpeg"
    imagem_original = Image.open(caminho_imagem).convert("RGB")

    # 2. Aplicar as transformações
    imagem_cinza = converter_para_cinza(imagem_original)
    imagem_binaria = binarizar_imagem(imagem_cinza, limiar=127)

    # 3. Salvar os resultados
    imagem_cinza.save("images/images_cinza.png")
    imagem_binaria.save("images/images_binaria.png")

    # 4. Exibir as três imagens lado a lado (como na Figura 1 do desafio)
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    axes[0].imshow(imagem_original)
    axes[0].set_title("Imagem Original")
    axes[0].axis("off")

    axes[1].imshow(imagem_cinza, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Imagem em Cinza")
    axes[1].axis("off")

    axes[2].imshow(imagem_binaria, cmap="gray", vmin=0, vmax=255)
    axes[2].set_title("Imagem Binária")
    axes[2].axis("off")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()