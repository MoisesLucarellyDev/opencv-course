import cv2 as cv
import numpy as np

img = cv.imread("exemplo.jpeg", 1)

print("1 - filtro cinza")
print("2 - filtro borrado")
print("3 - aumentar brilho")
print("4 - desejar fechar")

while True:


    cv.imshow("Original", img)

    tecla = cv.waitKey(0) & 0xFF


    if tecla == ord("1"):
        imgGray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
        cv.waitKey(1)
        cv.imshow("Cinza", imgGray)
        cv.imwrite("fotoCinza.jpeg", imgGray)
        
    if tecla == ord("2"):
        imgBlur = cv.GaussianBlur(img,(7,7), 0)
        cv.imshow("Blur", imgBlur)
        cv.imwrite("fotoBlur.jpeg", imgBlur)
        
    if tecla == ord("3"):
        
        #Aumentar brilho 50%

        brilho = np.ones(img.shape, dtype="uint8") * 50
        imgBrilho = cv.add(img, brilho)
        cv.imshow("Brilho", imgBrilho)
        cv.imwrite("fotoBrilho.jpeg", imgBrilho)

    if tecla == ord('4'):
        break

cv.destroyAllWindows()
