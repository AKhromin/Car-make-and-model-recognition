import numpy as np
import pandas as pd
import os
import glob

import matplotlib.pyplot as plt

import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.models as models
import torchvision.transforms as transforms

import time
import os
import PIL.Image as Image
from IPython.display import display

for dirname, _, filenames in os.walk('~/Documents/Computing U6/DATA SCIENCE PROJECT/Kaggle Car Recognition/input/dataset/car_data/car_data/'):
    for filename in filenames:
        print(os.path.join(dirname, filename))

device = torch.device('cpu')

print(device)

dataset_dir = "~/Documents/Computing U6/DATA SCIENCE PROJECT/Kaggle Car Recognition/input/dataset/car_data/car_data/"

train_tfms = transforms.Compose([transforms.Resize((400, 400)), transforms.RandomHorizontalFlip(), transforms.RandomRotation(15), transforms.ToTensor(),
                                 transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])
test_tfms = transforms.Compose([transforms.Resize((400, 400)), transforms.ToTensor(),
                                transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])

dataset = torchvision.datasets.ImageFolder(root=dataset_dir+"train", transform = train_tfms)
trainloader = torch.utils.data.DataLoader(dataset, batch_size = 32, shuffle=True, num_workers = 2)

dataset2 = torchvision.datasets.ImageFolder(root=dataset_dir+"test", transform = test_tfms)
testloader = torch.utils.data.DataLoader(dataset2, batch_size = 32, shuffle=False, num_workers = 2)

listFolders = os.listdir(dataset_dir)

classNames = []
filePaths = []
for folder in listFolders:
    i = 0
    for file in glob.glob(dataset_dir+"/"+folder+"/*.jpg"):
        if(i == 5):
            break
        classNames.append(folder)
        filePaths.append(file)
        i = i+1
