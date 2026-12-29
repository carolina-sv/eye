# Eye Halftone

(PT)
Animação procedural em tempo real de um olho estilizado com efeito de meio-tom (halftone) em grade de pontos, desenvolvida em Python com NumPy e OpenCV. A íris possui formato floral de pétalas rotativas, brilho especular e acompanhamento suave do cursor do mouse.

(ENG)
(Real-time procedural animation of a stylized eye featuring a dot-grid halftone effect, developed in Python using NumPy and OpenCV. The iris has a floral design with rotating petals, a specular highlight, and smooth tracking of the mouse cursor.)

# Amostra / Sample

https://github.com/user-attachments/assets/4d7a2b4a-8b39-43dc-9bcf-0b25a15249c6


## Funcionalidades / Features

(PT)
- Renderização procedural quadro a quadro em grade de pontos circulares com suavização (anti-aliasing).
- Contorno em formato de amêndoa calculado por dois arcos de circunferência com distância assinalada (signed distance).
- Halo luminoso externo com desvanecimento oval nas bordas.
- Íris floral rotativa definida por curva polar, com pupila, anel limbal e recorte na ponta das pétalas.
- Interação em tempo real: a íris acompanha o movimento do cursor dentro da janela.

(ENG)
- Frame-by-frame procedural rendering on a grid of circular dots, with anti-aliasing.
- Almond-shaped outline calculated using two circular arcs based on a signed distance function.
- External luminous halo with an oval fade at the edges.
- Rotating, floral-style iris defined by a polar curve, featuring a pupil, a limbal ring, and cutouts at the tips of the petals.
- Real-time interaction: the iris tracks the movement of the cursor within the window.

## Como funciona a curva da íris / How the iris curve works

(PT)
O contorno das pétalas utiliza a expressão polar:

- c = |cos(PETALS * phi / 2)|
- r(phi) = 0.14 + 0.74 * c^0.75 - 0.17 * c^18

O termo c^0.75 define o formato dos lóbulos, enquanto - 0.17 * c^18 cria o entalhe na ponta de cada pétala. A conversão para halftone calcula o raio de cada ponto a partir da raiz quadrada da luminosidade local dentro de células de DOT x DOT pixels.

(ENG)
The outline of the petals uses the following polar expression:

- c = |cos(PETALS * phi / 2)|
- r(phi) = 0.14 + 0.74 * c^0.75 - 0.17 * c^18

The term c^0.75 defines the shape of the lobes, while - 0.17 * c^18 creates the notch at the tip of each petal. The conversion to halftone calculates the radius of each dot based on the square root of the local luminosity within cells of DOT x DOT pixels.

## Requisitos / Requirements

- Python 3
- numpy
- opencv-python

## Instalação / Installation

bash
pip install numpy opencv-python


## Execução / Execution

bash
python eye.py

(PT)
Para encerrar o programa, pressione *q, *Esc** ou feche a janela da animação.
(ENG)
To exit the program, press 'q', 'Esc', or close the animation window.

## Parâmetros configuráveis / Configurable parameters

(PT)
Os principais ajustes ficam no início do arquivo eye.py:

| Constante | Valor padrão | Descrição |
| :--- | :--- | :--- |
| DOT | 5 | Tamanho da célula de cada ponto em pixels |
| `PETALS | 6 | Número de pétalas |


(ENG)
The main adjustments are located at the beginning of the `eye.py` file:

| Constant | Default value | Description |
| :--- | :--- | :--- |
| DOT | 5 | Size of each dot cell in pixels |
| `PETALS` | 6 | Number of petals |
