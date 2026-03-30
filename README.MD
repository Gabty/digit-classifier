# Digit Classifier
## Description
A simple digit classifier using Logistic Regression Model to predict hand-drawn digit on a 16x16 grid.
Users can create their own dataset and train a model to make predictions.
## How to predict
1. Create a data first (run data_collection.py)
2. Train the model (run trainer.py)
3. Run main.py
## How to create a dataset
1. Run the data_collection.py
2. Press any key between 0 to 9 to select number
3. Draw a digit in the 16x16 grid
4. Press W to add data
5. Press Q to save all data as CSV
## How to train a model
1. Run the trainer.py
2. Enter PCA (compression level)
3. Enter max_iter (training iteration)
4. Enter C (model flexibility)
5. Evaluate the model
## Features
- Predict digit written in 16x16 grid
- Create your own data
- Pygame Grid system
- Save the data as csv
- Logistic Regression
- Export the model as .plk file
## Technologies
- Pygame - Grid UI and input handling
- Pandas - dataset handling
- Numpy - data processing
- Scikit Learn - Machine Learning (Logistic Regression)
## Status
Complete