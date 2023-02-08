import os                           # For reading and writing files at OS level
import matplotlib.pyplot as plt     # To plot model training stats
import numpy as np  # linear algebra
import pandas as pd  # data processing, CSV file I/O (e.g. pd.read_csv)
import torch
import torch.nn as nn
import torch.optim as optim

import torchvision
import torchvision.models as models
import torchvision.transforms as transforms     # image transformations

import time
import PIL.Image as Image           # To work with images
from IPython.display import display

import glob

def model_training(model, loss_func, optimiser, scheduler, n_epochs=10):
    # initialise lists to store losses, and accuracy values for training and testing epochs
    losses, train_accuracies, test_accuracies = [], [], []

    # set the model to train mode
    model.train()
    for epoch in range(n_epochs):

        # get the current time
        current_time = time.time()
        running_loss = 0.0
        running_correct = 0.0
        for i, data in enumerate(trainloader, 0):
            # get the inputs and assign them to PyTorch device
            inputs, labels = data
            # inputs = inputs.to(device).half() # uncomment for half precision model
            inputs = inputs.to(device)
            labels = labels.to(device)
            optimiser.zero_grad()

            # forward + backward + optimize
            outputs = model(inputs)
            _, predicted = torch.max(outputs.data, 1)
            loss = loss_func(outputs, labels)
            loss.backward()
            optimiser.step()

            # calculate the loss/acc later
            running_loss += loss.item()
            running_correct += (labels == predicted).sum().item()

        epoch_duration = time.time() - current_time
        epoch_loss = running_loss / len(trainloader)
        epoch_acc = 100 / 32 * running_correct / len(trainloader)
        print("Epoch %s, duration: %d sec, loss: %.4f, accuracy: %.4f" % (epoch + 1, epoch_duration, epoch_loss, epoch_acc))

        losses.append(epoch_loss)
        train_accuracies.append(epoch_acc)

        # switch the model to eval mode to evaluate on test data
        model.eval()
        test_acc = eval_model(model)
        test_accuracies.append(test_acc)

        # re-set the model to train mode after validating
        model.train()
        scheduler.step(test_acc)
        current_time = time.time()
    print('Finished Training')
    return model, losses, train_accuracies, test_accuracies


def eval_model(model):
    correct = 0.0
    total = 0.0
    with torch.no_grad():
        for i, data in enumerate(testloader, 0):
            images, labels = data
            # images = images.to(device).half() # uncomment for half precision model
            images = images.to(device)
            labels = labels.to(device)

            outputs = car_recognition_model(images)
            _, predicted = torch.max(outputs.data, 1)

            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    test_acc = 100.0 * correct / total
    print('Accuracy of the network on the test images: %d %%' % (test_acc))
    return test_acc


# tie the class indices to their names

def find_classes(dir):
    classes = os.listdir(dir)
    classes.sort()
    class_to_idx = {classes[i]: i for i in range(len(classes))}
    return classes, class_to_idx


def main():
    dataset_path = "./input/dataset/car_data/car_data/"    # I have the Stanford car dataset for model training in this folder

    # check if the './working' folder has a trained model
    # if not, then train the model. Otherwise, test the trained model

    # check if 'working' folder has a trained model
    # "./working/model.h5"
    # print(os.path.exists('./working/model.h5'))
    if not os.path.exists('./working/model.h5'):

        # check if CUDA-enabled GPU device is available, and pass "cuda" to torch.device
        # otherwise, pass "cpu"
        # this will tell the program to run model training on a GPU device if available
        global device
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        # ------ TRAIN DATA TRANSFORMS AND LOADER ---------
        # transformations to be applied to training car images
        train_data_transformations = transforms.Compose([
                            transforms.Resize((400, 400)),  # resizing the image to 400 x 400 pixels
                            transforms.RandomRotation(10),  # randomly rotating the image by an angle b/w -10 to 10 degrees
                            transforms.RandomHorizontalFlip(), # randomly flip an image horizontally
                            transforms.ToTensor(), # converting the image from a PIL image to a tensor
                            # normalise using ImageNet mean and standard deviation
                            transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))
                            ])

        # create the image loader from the folder with training images
        training_dataset = torchvision.datasets.ImageFolder(root=dataset_path + "train",
                                                            transform=train_data_transformations)

        global trainloader
        # create an iterable data loader for training images to iterate on in model_training() function
        trainloader = torch.utils.data.DataLoader(training_dataset, batch_size=32, shuffle=True, num_workers=2)
        # ~~~~~~~~ END TRAIN DATA PREPARATION ~~~~~~~~~~~

        # ------ TEST DATA TRANSFORMS AND LOADER ---------
        # transformations to be applied to testing car images
        test_data_transformations = transforms.Compose([
                            transforms.Resize((400, 400)),  # resizing the image to 400 x 400 pixels
                            transforms.ToTensor(),          # converting the image from a PIL image to a tensor
                            # normalise using ImageNet mean and standard deviation
                            transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))])

        # create the image loader from the folder with test images
        test_dataset = torchvision.datasets.ImageFolder(root=dataset_path + "test", transform=test_data_transformations)

        global testloader
        # create an iterable data loader for test images to iterate on in model_training() function
        testloader = torch.utils.data.DataLoader(test_dataset, batch_size=32, shuffle=False, num_workers=2)
        # ~~~~~~~~ END TEST DATA PREPARATION ~~~~~~~~


        # instantiate ResNet-34 CNN model
        global car_recognition_model
        car_recognition_model = models.resnet34(weights=True)

        # get the number of input features to the final fully connected layer of the pre-trained model
        input_features_count = car_recognition_model.fc.in_features

        # replace the final fully connected layer with a linear layer
        car_recognition_model.fc = nn.Linear(input_features_count, 196)

        # move to model to a detected device: either CPU (default) or GPU, if available
        car_recognition_model = car_recognition_model.to(device)

        # define the loss function - CrossEntropyLoss() is commonly used for image classification
        loss_function = nn.CrossEntropyLoss()

        # define the optimiser - Stochastic Gradient Descent (SGD)
        # learning rate (lr) = 0.01
        # momentum = 0.9
        optimiser = optim.SGD(car_recognition_model.parameters(), lr=0.01, momentum=0.9)

        # define learning rate scheduler
        # passing the optimiser from the previous line
        # mode='max' - reduce the learning rate when the quantity monitored has stopped increasing
        # threshold = value for the quantity monitored, beyond which the learning rate will be reduced
        learning_rate_scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimiser, mode='max', patience=3, threshold=0.9)

        # TRAIN THE MODEL on Stanford Car Dataset
        car_recognition_model, training_losses, training_accuracies, test_accuracies = model_training(
                                                                            car_recognition_model,
                                                                            loss_function,
                                                                            optimiser,
                                                                            learning_rate_scheduler,
                                                                            n_epochs=10)

        # plot the stats
        f, axarr = plt.subplots(2, 2, figsize=(12, 8))
        axarr[0, 0].plot(training_losses)
        axarr[0, 0].set_title("Training loss")
        axarr[0, 1].plot(training_accs)
        axarr[0, 1].set_title("Training acc")
        axarr[1, 0].plot(test_accs)

        axarr[1, 0].set_title("Test acc")

        classes, c_to_idx = find_classes(dataset_dir + "train")

        # test the model on random images
        dataset_dir = "./input/dataset/car_data/car_data/"
        torch.save(car_recognition_model, "./working/model.h5")

    else:       # test the trained model (located in the './working' folder)
        # switch the model to evaluation mode to make dropout and batch norm work in eval mode
        car_recognition_model = torch.load('./working/model.h5')
        car_recognition_model.eval()
        # car_recognition_modelcar_recognition_model.save('/kaggle/working/car_recognition_model.h5')

        # transforms for the input image
        # Transforms are common image transformations available in the torchvision.transforms module
        # Compose - Composes several transforms together
        # ToTensor() - Convert a PIL Image or numpy. ndarray to tensor
        # Normalize - Normalize a tensor image with mean and standard deviation.
        loader = transforms.Compose([transforms.Resize((400, 400)),
                                     transforms.ToTensor(),
                                     transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])
        image = Image.open(dataset_dir + "test/Mercedes-Benz C-Class Sedan 2012/01977.jpg")  # Opens PIL image
        image = loader(image).float()
        image = torch.autograd.Variable(image, requires_grad=True)
        image = image.unsqueeze(0)
        image = image.cuda()

        output = car_recognition_model(image)
        conf, predicted = torch.max(output.data, 1)

        classes, c_to_idx = find_classes(dataset_dir + "test")

        # get the class name of the prediction
        display(Image.open(dataset_dir + "test/Mercedes-Benz C-Class Sedan 2012/01977.jpg"))
        print(classes[predicted.item()], "confidence: ", conf.item())

        dataset_dir = "./input/dataset/car_data/car_data/test"

        listFolders = os.listdir(dataset_dir)

        # classNames = []
        # filePaths = []
        # for folder in listFolders:
        #    i = 0
        #    for file in glob.glob(dataset_dir + "/" + folder + "/*.jpg"):
        #        if (i == 5):
        #            break
        #        classNames.append(folder)
        #        filePaths.append(file)
        #        i = i + 1

        # count = 0
        # for imgPath in filePaths:
        #    # transforms for the input image
        #    try:
        #        loader = transforms.Compose([transforms.Resize((400, 400)),
        #                                     transforms.ToTensor(),
        #                                     transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])
        #        image = Image.open(imgPath)
        #        if (image is None):
        #            continue
        #        image = loader(image).float()
        #        image = torch.autograd.Variable(image, requires_grad=True)
        #        image = image.unsqueeze(0)
        #        image = image.cuda()
        #        output = car_recognition_model(image)
        #        conf, predicted = torch.max(output.data, 1)
        #        #display(Image.open(imgPath))
        #        print(classes[predicted.item()], "confidence: ", conf.item())
        #        count += 1
        #        if count >= 10:
        #            break
        #    except:
        #        print("Error")


if __name__ == '__main__':
    main()
    