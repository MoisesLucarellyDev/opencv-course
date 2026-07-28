import cv2
import numpy as ny
import matplotlib.pyplot as mpl

imgG = cv2.imread('testepy.jpeg') #Leitura de imagem para salvar em uma variável(Matriz)

imagemAdd50 = ny.ones(imgG.shape, dtype="uint8") * 50 #criando uma matriz com o mesmo "shape" da matriz da foto com todos os elementos como 50

image_mais_clara = cv2.add(imgG, imagemAdd50) # Adicionando uma matriz a outra

print(imgG)
print(image_mais_clara) #printa a foto como uma matriz
cv2.imshow("janela", imgG) #apresenta na tela
cv2.imshow("test", image_mais_clara)

cv2.imwrite('testepyGrayScale.jpeg', cv2.cvtColor(imgG, cv2.COLOR_RGB2GRAY)) # Salva a imagem com as coros cinzas
k = cv2.waitKey(0)  # O waitKey é pra ele não fechar a janela direto, ele espera uma comando