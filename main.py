# Importações de bibliotecas necessárias
import pygame  # Biblioteca para criar a interface gráfica
import numpy as np  # Biblioteca para operações numéricas com arrays

# Inicializa o Pygame
pygame.init()

# Define as dimensões da janela
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Visualizador Conjunto Mandelbrot")

# Cria um array de pixels com 3 canais (RGB) inicializados com zero (preto)
pixels = np.zeros((width, height, 3), dtype=np.uint8)

# Parâmetros de renderização
interacao = 1  # Número máximo de iterações para calcular o conjunto
txt = f"numero iteração {interacao}"
xmax = 1  # Limite máximo do eixo X
xmin = -2  # Limite mínimo do eixo X
ymax = 1.5  # Limite máximo do eixo Y
ymin = -1.5  # Limite mínimo do eixo Y
c = 0  # Variável para armazenar o número complexo
running = True  # Flag para controlar o loop principal


# Função que calcula e renderiza o Conjunto de Mandelbrot
def calculaMandelbrot():
    # Garante que todos os pixels começam com valor zero (tela preta)
    pixels[:] = 0
    # Itera sobre cada pixel da tela (x = largura, y = altura)
    for x in range(width):
        for y in range(height):
            # Mapeia as coordenadas do pixel para o plano complexo
            cx = x*(xmax - xmin)/width + xmin  # Coordenada real (X)
            cy = y*(ymax - ymin)/height + ymin  # Coordenada imaginária (Y)

            # Cria um número complexo a partir das coordenadas mapeadas
            c = complex(cx, cy)

            z = 0  # Inicializa z como 0 (ponto de partida do cálculo)
            
            # Calcula a iteração: z = z² + c, até atingir o máximo de iterações
            for i in range(interacao):
                z = z*z + c
                # Se o módulo (magnitude) de z exceder 2, o ponto diverge
                if(abs(z) > 2):
                    # Calcula a cor baseada no número de iterações antes de divergir
                    cor = int(255 * i / interacao)
                    # Atribui a cor ao pixel (escala de cinza)
                    pixels[x, y] = [cor, cor, cor]
                    break


# Executa a função para calcular o Conjunto de Mandelbrot
calculaMandelbrot()

# Loop principal da aplicação - continua até que a janela seja fechada
clock = pygame.time.Clock()  # controla FPS

frame_counter = 0
fonte = pygame.font.SysFont("Arial", 24)

#Loop principal
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    frame_counter += 1

    # recalcula Mandelbrot e cria animação
    if interacao < 50 and frame_counter % 2 == 0:
        interacao += 1
        calculaMandelbrot()

    pygame.surfarray.blit_array(screen, pixels)
    texto = fonte.render(f"It={interacao}", True, (255, 0, 0))
    screen.blit(texto, (10, 10))
    pygame.display.flip()

    clock.tick(60)  # força 60 FPS

# Finaliza o Pygame e fecha a aplicação
pygame.quit()

