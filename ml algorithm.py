from cProfile import label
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

def model_training(model, loss_function, optimiser, scheduler, epochs=10):
    """
    model_training trains the CNN model with specified parameters
    :param model: model to be trained
    :param loss_function: loss function
    :param optimiser: training optimiser
    :param scheduler: learning rate scheduler
    :param epochs: the number times the learning algorithm will work through the entire training dataset
    :return:
    """

    # initialise lists to store losses, and accuracy values for training and testing epochs
    train_losses, train_accuracies, test_accuracies = [], [], []

    model.train() # set the model to train mode

    for epoch in range(epochs):     # run 'epochs' number of epochs

        # get the current time to get stats how long the training takes per epoch
        start_time = time.time()

        # initialise running loss
        running_loss = 0.0

        # initialise the running number of correct predictions
        running_correct = 0

        print ("Starting epoch: {}".format(epoch))

        # iterate over the training loading object 'trainloader'
        for i, train_data in enumerate(trainloader, 0):

            # get the inputs (images) and labels (car make and model - from the parent folder)
            inputs, labels = train_data

            # and assign them to PyTorch device
            inputs = inputs.to(device)
            labels = labels.to(device)

            outputs = model(inputs)         # run the model on tensor images in a batch

            predicted = torch.max(outputs.data, 1)[1]   # get predicted indices for images in a batch

            # calculate the current loss/cost using the loss function passed as a parameter
            # labels are "folder names" within the 'trainloader' object
            loss = loss_function(outputs, labels)

            optimiser.zero_grad()   # set the gradients to zero before starting backpropragation
            loss.backward()         # calculate gradients
            optimiser.step()        # update parameters

            # calculate the loss for epoch stats
            running_loss += loss.item()

            # calculate the total number of correct predictions for epoch stats
            running_correct += (labels == predicted).sum().item()

        epoch_duration = time.time() - start_time   # calculate the time it took for this epoch to run

        epoch_loss = running_loss / len(trainloader)            # len(trainloader) = total number of batches
        epoch_accuracy = 100 / 32 * running_correct / len(trainloader)
        print("Epoch %s, Duration: %.2f minutes, Loss: %.4f, Accuracy: %.2f%%" % (epoch + 1, epoch_duration/60, epoch_loss, epoch_accuracy))


        train_losses.append(epoch_loss)         # append the epoch loss to overall losses
        train_accuracies.append(epoch_accuracy) # append epoch accuracy to overall accuracies

        # Now it's time to evaluate the model
        model.eval()    # switch the model to eval mode to evaluate on test data

        # call evaluate_model() function to test the model performance on unseen data
        test_accuracy = evaluate_model(model)

        test_accuracies.append(test_accuracy)

        # re-set the model to train mode after evaluating
        model.train()
        scheduler.step(test_accuracy)

    print('Finished Training')
    return model, train_losses, train_accuracies, test_accuracies


def evaluate_model(model):
    """
    evaluate model on testing images
    :param model: model to be evaluated
    :return: the total number of correctly recognised images over the total number of images in the testing dataset
    """
    # initialisation for the correct number of recognised images per batch
    test_correct = 0

    # initialisation for the total number of processed images
    total = 0

    with torch.no_grad():
        for i, data in enumerate(testloader, 0):

            # get the inputs (images) and labels (car make and model - from the parent folder)
            inputs, labels = data

            # and assign them to PyTorch device
            inputs = inputs.to(device)
            labels = labels.to(device)

            outputs = model(inputs)             # run the model on tensor images in a batch

            predicted = torch.max(outputs.data, 1)[1] # get predicted indices for all images in a batch

            total += labels.size(0)         # calculate the cumulative number of labels
            test_correct += (predicted == labels).sum().item()  # calculate the number of correctly recognised images

    test_accuracy = 100.0 * test_correct / total # calculate testing accuracy
    print('Tested on: {}, Correct: {}, Accuracy on the test images: %.2f %%'.format(total, test_correct, test_acc))
    return test_accuracy

def find_classes(dir):
    """
    tie the car make/model indices to their names
    :param dir: the starting directory where 
    :return: 
    """
    classes = os.listdir(dir)       # list all directories recursively starting from 'dir' as root
    classes.sort()                  # sort the list of directories
    
    # create the list of sequential indices for all directories 
    class_to_idx = {classes[i]: i for i in range(len(classes))}
    return classes, class_to_idx    # return both the list of directories and its indices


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
                            # normalise using ImageNet mean and standard deviation (per RGB channel)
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
                                                                            epochs=10)

        # plot the stats
        f, plot_parameters = plt.subplots(2, 2, figsize=(12, 8))
        plot_parameters[0, 0].plot(training_losses)
        plot_parameters[0, 0].set_title("Training loss")
        plot_parameters[0, 1].plot(training_accuracies)
        plot_parameters[0, 1].set_title("Training accuracy")
        plot_parameters[1, 0].plot(test_accuracies)

        plot_parameters[1, 0].set_title("Test acc")

        classes, c_to_idx = find_classes(dataset_dir + "train")

        # save/deploy the model into a working folder
        torch.save(car_recognition_model, "./working/model.h5")

    else:       # test the trained model (located in the './working' folder)
        # switch the model to evaluation mode to make dropout and batch norm work in eval mode
        # test the model on random images
        dataset_dir = "./input/dataset/car_data/car_data/"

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
