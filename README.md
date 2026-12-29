# Eye Halftone

Animação procedural em tempo real de um olho estilizado com efeito de meio-tom (halftone) em grade de pontos, desenvolvida em Python com NumPy e OpenCV. A íris possui formato floral de pétalas rotativas, brilho especular e acompanhamento suave do cursor do mouse.

# Amostra

https://github.com/user-attachments/assets/4d7a2b4a-8b39-43dc-9bcf-0b25a15249c6



## Funcionalidades

- Renderização procedural quadro a quadro em grade de pontos circulares com suavização (anti-aliasing).
- Contorno em formato de amêndoa calculado por dois arcos de circunferência com distância assinalada (signed distance).
- Halo luminoso externo com desvanecimento oval nas bordas.
- Íris floral rotativa definida por curva polar, com pupila, anel limbal e recorte na ponta das pétalas.
- Interação em tempo real: a íris acompanha o movimento do cursor dentro da janela.

## Como funciona a curva da íris

O contorno das pétalas utiliza a expressão polar:

- c = |cos(PETALS * phi / 2)|
- r(phi) = 0.14 + 0.74 * c^0.75 - 0.17 * c^18

O termo c^0.75 define o formato dos lóbulos, enquanto - 0.17 * c^18 cria o entalhe na ponta de cada pétala. A conversão para halftone calcula o raio de cada ponto a partir da raiz quadrada da luminosidade local dentro de células de DOT x DOT pixels.

## Requisitos

- Python 3
- numpy
- opencv-python

## Instalação

bash
pip install numpy opencv-python


## Execução

bash
python eye.py


Para encerrar o programa, pressione *q, *Esc** ou feche a janela da animação.

## Parâmetros configuráveis

Os principais ajustes ficam no início do arquivo eye.py:

| Constante | Valor padrão | Descrição |
| :--- | :--- | :--- |
| DOT | 5 | Tamanho da célula de cada ponto em pixels |
| `PETALS
