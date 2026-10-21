from torch.utils.data import TensorDataset
from torchvision.transforms import ToPILImage
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import torch
import torch.nn as nn


def normalize_data(data:TensorDataset):
    """
    Normalize the data
    """
    features = data.tensors[0]
    bboxes = data.tensors[1]
    labels = data.tensors[2]
    
    mean = [0.485, 0.456, 0.406]
    std = [0.229, 0.224, 0.225]
    
    new_features = (features - torch.tensor(mean).view(1,3,1,1)) / torch.tensor(std).view(1,3,1,1)

    return TensorDataset(new_features, bboxes, labels)


classes = ['person' , 'bird', 'cat', 'cow',
           'dog', 'horse', 'sheep', 'aeroplane',
           'bicycle', 'boat', 'bus', 'car',
           'motorbike', 'train', 'bottle', 'chair',
           'diningtable', 'pottedplant', 'sofa', 'tvmonitor']

index_to_class = {i:classes[i] for i in range(len(classes))}

def visualize_image(image, bbox, label):
    """
    Visualize the image with the bounding box.
    """
    to_pil = ToPILImage()
    image = to_pil(image)
    width, height = image.size
    bbox = bbox.detach().numpy()
    label = label.item()
    cx, cy, w, h = bbox[0], bbox[1], bbox[2], bbox[3]
    xmin = (cx - w/2) * width
    xmax = (cx + w/2) * width
    ymin = (cy - h/2) * height
    ymax = (cy + h/2) * height
    
    fig, ax = plt.subplots(1)
    ax.imshow(image)
    rect = patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin, linewidth=3, edgecolor='r',    facecolor='none')
    ax.text(xmin, ymin-5, index_to_class[label], fontsize=12, color='red')
    ax.add_patch(rect)
    plt.show()
    

    

def train_loop(model, trainloader, validationloader,optimizer, device,
               writer=None,
               epochs=10):
    """
    Train the model

    One epoch is a pass over `trainloader` (one update per batch, the two
    losses summed) followed by `validation_loop` on `validationloader`. The
    trunk `model.features` stays in eval mode so its batch-normalisation
    statistics stay the ImageNet ones: a frozen layer is frozen in its buffers
    too. `writer`, a TensorBoard SummaryWriter, is optional. Returns four
    lists with one value per epoch: training losses, validation losses,
    training accuracies, validation accuracies.
    """
    losses = []
    val_losses = []
    accuracies = []
    val_accuracies = []
    class_loss = nn.CrossEntropyLoss() # Loss function for classification
    bbox_loss = nn.SmoothL1Loss() # Loss function for bounding box regression
    model.to(device) # Move model to device
    for epoch in range(epochs):
        model.train()           # Set the model to training mode: dropout on in the heads...
        model.features.eval()   # ...but the frozen trunk keeps its running statistics
        running_loss = 0
        correct = 0
        for i, data in enumerate(trainloader):
            inputs, bboxes, labels = data # Get the inputs, bounding boxes and labels
            inputs, bboxes, labels = inputs.to(device), bboxes.to(device), labels.to(device) # Move the inputs, bounding boxes and labels to device
            outputs = model(inputs) # The model output is a pair: class scores, box coordinates
            class_pred, bbox_pred = outputs
            
            _, preds = torch.max(class_pred, 1) # Get the class prediction
            loss_label = class_loss(class_pred, labels) # Calculate the loss for the class prediction
            loss_box = bbox_loss(bbox_pred, bboxes) # Calculate the loss for the bounding box prediction
            batch_loss = loss_label + loss_box  #Calculate the total loss
        
            # Backpropagation and optimization step using batch_loss
            optimizer.zero_grad()
            batch_loss.backward()
            optimizer.step()
            
            running_loss += batch_loss.item()
        
            correct += torch.sum(preds==labels.data).detach().cpu().numpy()
        epoch_loss = running_loss / len(trainloader) # Calculate the epoch loss: mean of the batch losses
        epoch_acc = correct / len(trainloader.dataset) # Calculate the epoch accuracy: right labels over images
        losses.append(epoch_loss)
        accuracies.append(epoch_acc)
        
        val_epoch_loss, val_epoch_acc = validation_loop(model, validationloader, device)
        val_losses.append(val_epoch_loss)
        val_accuracies.append(val_epoch_acc)
        
        if writer is not None:
            writer.add_scalars('Loss', {'train':epoch_loss, 'validation':val_epoch_loss}, epoch)
            writer.add_scalars('Accuracy', {'train':epoch_acc, 'validation':val_epoch_acc}, epoch)
        print(f'Epoch {epoch+1}/{epochs} || Train Loss: {epoch_loss:.4f} || Train Acc: {epoch_acc:.4f} || Val Loss: {val_epoch_loss:.4f} || Val Acc: {val_epoch_acc:.4f}')
    
    return losses, val_losses, accuracies, val_accuracies

def validation_loop(model, loader, device):
    """
    Validation loop

    One pass over `loader` in eval mode, without gradients, with the same two
    losses as `train_loop`. Returns the mean batch loss and the accuracy.
    """
    model.eval() # Set the model to evaluation mode
    class_loss = nn.CrossEntropyLoss()
    bbox_loss = nn.SmoothL1Loss()
    with torch.no_grad():
        running_loss = 0.0
        correct = 0
        for i, data in enumerate(loader):
            inputs, bboxes, labels = data
            inputs, bboxes, labels = inputs.to(device), bboxes.to(device), labels.to(device)
            class_pred, bbox_pred = model(inputs) # Get the model output
            _, preds = torch.max(class_pred, 1) # Get the class prediction
            loss_label = class_loss(class_pred, labels) # Calculate the loss for the class prediction
            loss_box = bbox_loss(bbox_pred, bboxes) # Calculate the loss for the bounding box prediction
            batch_loss = loss_label + loss_box
            running_loss += batch_loss.item()
            
            correct += torch.sum(preds==labels.data).detach().cpu().numpy()
        epoch_loss = running_loss / len(loader) # Calculate the epoch loss
        epoch_acc = correct / len(loader.dataset) # Calculate the epoch accuracy
    return epoch_loss, epoch_acc

def predict(model, data, show=True):
    """
    Predict the data
    """
    feature = data.unsqueeze(0)
    class_pred, bbox_pred = model(feature)
    class_pred = torch.argmax(class_pred, dim=1)
    bbox_pred = bbox_pred.squeeze().detach()
    
    # Re-normalize image
    mean = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    data = data * std + mean 
    if show:
        visualize_image(data, bbox_pred, class_pred)
    return class_pred, bbox_pred


def box_iou(predicted, target):
    """
    Intersection over union of two batches of boxes, one value per row.

    Both are (n, 4) tensors of (cx, cy, w, h) as fractions of the image side,
    the encoding the dataset uses; the result is in [0, 1], 1 for identical boxes.
    """
    def corners(box):
        cx, cy, w, h = box.unbind(dim=1)
        return cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    x0, y0, x1, y1 = corners(predicted)
    u0, v0, u1, v1 = corners(target)
    inter_w = (torch.minimum(x1, u1) - torch.maximum(x0, u0)).clamp(min=0)
    inter_h = (torch.minimum(y1, v1) - torch.maximum(y0, v0)).clamp(min=0)
    intersection = inter_w * inter_h
    union = (x1 - x0) * (y1 - y0) + (u1 - u0) * (v1 - v0) - intersection
    return intersection / union


def predict_loader(model, loader, device):
    """
    Predict every image of `loader` in eval mode, without gradients.

    Returns four tensors on the CPU, one row per image: predicted label,
    true label, predicted box, true box, in the loader's order.
    """
    model.to(device).eval()
    labels_pred, labels_true, boxes_pred, boxes_true = [], [], [], []
    with torch.no_grad():
        for inputs, bboxes, labels in loader:
            class_pred, bbox_pred = model(inputs.to(device))
            labels_pred.append(class_pred.argmax(dim=1).cpu())
            boxes_pred.append(bbox_pred.cpu())
            labels_true.append(labels)
            boxes_true.append(bboxes)
    return (torch.cat(labels_pred), torch.cat(labels_true),
            torch.cat(boxes_pred), torch.cat(boxes_true))


def plot_curves(losses, val_losses, accuracies, val_accuracies):
    """
    Plot the four per-epoch lists `train_loop` returns: loss on the left, accuracy on the right.
    """
    epochs = range(1, len(losses) + 1)
    fig, (loss_ax, acc_ax) = plt.subplots(1, 2, figsize=(10, 3.5))
    loss_ax.plot(epochs, losses, marker='o', label='train')
    loss_ax.plot(epochs, val_losses, marker='o', label='validation')
    loss_ax.set_xlabel('epoch'); loss_ax.set_ylabel('cross-entropy + smooth L1'); loss_ax.legend()
    acc_ax.plot(epochs, accuracies, marker='o', label='train')
    acc_ax.plot(epochs, val_accuracies, marker='o', label='validation')
    acc_ax.set_xlabel('epoch'); acc_ax.set_ylabel('accuracy'); acc_ax.legend()
    plt.tight_layout()
    plt.show()
