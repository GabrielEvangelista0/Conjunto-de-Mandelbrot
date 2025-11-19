# Visualizador do Conjunto de Mandelbrot

Um programa em Python que renderiza e visualiza o famoso Conjunto de Mandelbrot em tempo real usando Pygame.

## O que é o Conjunto de Mandelbrot?

O Conjunto de Mandelbrot é um conjunto de números complexos que possui uma propriedade matemática fascinante. Para cada ponto no plano complexo, é verificado se a iteração da função `z = z² + c` (iniciando com z = 0) converge ou diverge. Se o valor permanecer limitado, o ponto pertence ao conjunto e é colorido; caso contrário, é colorido de acordo com o número de iterações necessárias para divergir.

## Requisitos

- Python 3.x
- Pygame
- NumPy

## Instalação

1. Clone ou baixe o projeto
2. Instale as dependências:

```bash
pip install pygame numpy
```

## Como usar

Execute o programa:

```bash
python main.py
```

Uma janela será aberta exibindo a visualização do Conjunto de Mandelbrot em escala de cinza.

## Como funciona

1. **Mapeamento de Pixels**: Cada pixel da tela é mapeado para uma coordenada no plano complexo
2. **Cálculo Iterativo**: Para cada ponto, a função `z = z² + c` é iterada até 50 vezes
3. **Colorização**: A cor de cada pixel é determinada pelo número de iterações antes de divergir (abs(z) > 2)
4. **Renderização**: O resultado é exibido em uma janela de 800x600 pixels

## Parâmetros personalizáveis

Você pode modificar os seguintes parâmetros no código para explorar diferentes regiões:

- `width`, `height`: Dimensões da janela (padrão: 800x600)
- `interacao`: Número máximo de iterações (padrão: 50)
- `xmin`, `xmax`, `ymin`, `ymax`: Limites do plano complexo a visualizar

## Estrutura do código

- **Inicialização**: Configura a janela do Pygame e os parâmetros iniciais
- **`calculaMandelbrot()`**: Função principal que calcula o valor de cada pixel
- **Loop Principal**: Mantém a janela aberta e atualiza a exibição