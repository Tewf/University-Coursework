import torch.nn as nn
import torch
from torchvision.models.resnet import resnet18
from torchinfo import summary

# Width of the two hidden blocks of each head, from the 512 trunk features down;
# halving twice keeps every head under 170 k parameters, small next to the
# 11.2 M frozen ones, which is what a few thousand images can fit.
CLASSIFIER_HIDDEN = (256, 128)
REGRESSOR_HIDDEN = (256, 128)
DROPOUT_RATE = 0.5  # the usual rate for dense layers (Srivastava et al. 2014)
BBOX_COORDINATES = 4  # (cx, cy, w, h), each a fraction of the image side


class ResnetObjectDetector(nn.Module):
    """ Resnet18 based feature extraction layers """
    def __init__(self, nb_classes):
        super().__init__()
        # copy resnet up to the last conv layer prior to fc layers, and flatten
        features = list(resnet18(weights='DEFAULT').children())[:9]
        self.features = nn.Sequential(*features, nn.Flatten())

        # freeze all ResNet18 layers during the training process
        for param in self.features.parameters():
            param.requires_grad = False

        # create classifier path for class label prediction
        self.classifier = nn.Sequential(
            # First Block
            nn.Linear(512, CLASSIFIER_HIDDEN[0]),
            nn.ReLU(),
            nn.Dropout(DROPOUT_RATE),
            # Second Block
            nn.Linear(CLASSIFIER_HIDDEN[0], CLASSIFIER_HIDDEN[1]),
            nn.ReLU(),
            nn.Dropout(DROPOUT_RATE),

            # Final Fully connected Layer
            nn.Linear(CLASSIFIER_HIDDEN[1], nb_classes),
        )

        # create regressor path for bounding box coordinates prediction
        self.bbox_regressor = nn.Sequential(
            # First Block
            nn.Linear(512, REGRESSOR_HIDDEN[0]),
            nn.ReLU(),

            # Second Block
            nn.Linear(REGRESSOR_HIDDEN[0], REGRESSOR_HIDDEN[1]),
            nn.ReLU(),

            # Final Block
            nn.Linear(REGRESSOR_HIDDEN[1], BBOX_COORDINATES),  #4 coordinates for the bounding box
            nn.Sigmoid(),  # the coordinates are fractions of the image side, so they live in [0, 1]
        )

    def forward(self, x):
        x = self.features(x)
        class_pred = self.classifier(x)
        bbox_pred = self.bbox_regressor(x)
        return class_pred, bbox_pred
