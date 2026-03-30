import pygame as py
import pandas as pd

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

import joblib

from grid import Grid

class Main:
    def __init__(self):
        py.init()
        self.screen = py.display.set_mode((800,800))

        py.display.set_caption("Digit Classifier")

        try:
            data = joblib.load("model/model.pkl")
            self.model = data['model']
            self.pca = data['pca']
            self.scaler = data['scaler']
            self.feature = data['feature']
        except:
            print("You dont have a model")

        self.grid = Grid(16,16,50, self.screen)
    
    def predict(self):
        grid = self.grid.getGrid(flatten=True, centered=True, reset=False)
        grid = grid.reshape(1, -1)

        grid = pd.DataFrame(grid, columns=self.feature)

        scale = self.scaler.transform(grid)
        pca = self.pca.transform(scale)

        prediction = self.model.predict(pca)
        return prediction[0]

    def mainloop(self):

        self.run = True

        while self.run:
            mouse_pos = py.mouse.get_pos()
            for event in py.event.get():
                if event.type == py.QUIT:
                    self.run = False
                
                if event.type == py.KEYDOWN:
                    if event.key == py.K_a:
                        print(str(self.grid.getGrid(flatten=True, centered=True, reset=False)).replace(' ', ', '))
                    if event.key == py.K_SPACE:
                        self.grid.reset()
                
                if event.type == py.MOUSEBUTTONUP:
                    prediction = self.predict()
                    py.display.set_caption("Digit Classifier        Prediction: "+str(prediction))

                    
            
            if py.mouse.get_pressed()[0]:
                pos = self.grid.getPosition(*mouse_pos)
                self.grid.setValue(pos, 1)
            
            if py.mouse.get_pressed()[2]:
                pos = self.grid.getPosition(*mouse_pos)
                self.grid.setValue(pos, 0)

            self.screen.fill((255,255,255))
            self.grid.draw()
            py.display.update()

if __name__ == "__main__":
    app = Main()
    app.mainloop()