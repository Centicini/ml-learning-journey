# train.py

import torch
from torch.utils.data import DataLoader
import torch.nn as nn
import torch.optim as optim
import os

from dataset import NTDDataset
from model import CeniviewCNN

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRAIN_DIR = os.path.join(BASE_DIR, "data", "train")
VAL_DIR = os.path.join(BASE_DIR, "data", "val")
MODEL_OUT = os.path.join(BASE_DIR, "models", "ceniview_cnn.pth")
os.makedirs(os.path.dirname(MODEL_OUT), exist_ok=True)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# use GPU if available, otherwise fall back to CPU — keeps the script portable

train_ds = NTDDataset(TRAIN_DIR)
val_ds = NTDDataset(VAL_DIR)

train_loader = DataLoader(train_ds, batch_size=16, shuffle=True)
# batch_size=16 -> feed 16 images at once (not one-by-one -> much faster on GPU)
# shuffle=True  -> randomize order every epoch so the model doesn't memorize sequence
val_loader = DataLoader(val_ds, batch_size=16, shuffle=False)
# no need to shuffle validation data — we're just measuring performance, not learning from it

model = CeniviewCNN(num_classes=3).to(device)
# .to(device) moves all the model's weights onto GPU or CPU memory

criterion = nn.CrossEntropyLoss()
# measures how wrong the predicted logits are vs the true label

optimizer = optim.Adam(model.parameters(), lr=0.001)
# Adam adjusts each weight's learning rate individually based on past gradients
# lr=0.001 is a solid default starting point for Adam

EPOCHS = 15

for epoch in range(EPOCHS):
    model.train()
    # switches on dropout + batchnorm's "training behaviour"

    running_loss = 0.0
    correct, total = 0, 0

    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        # PyTorch ACCUMULATES gradients by default, so we must clear old ones
        # before computing new ones each batch, or they'd stack incorrectly

        outputs = model(images)
        # calls forward() internally -> shape (batch_size, 3) logits

        loss = criterion(outputs, labels)
        # compares predicted logits to true labels, returns a single scalar tensor

        loss.backward()
        # computes gradients of the loss w.r.t every model parameter
        # (backpropagation) — stores them in each parameter's .grad attribute

        optimizer.step()
        # uses those gradients to actually update the model's weights

        running_loss += loss.item()
        # .item() pulls the plain Python float out of the tensor for logging

        _, predicted = torch.max(outputs, dim=1)
        # torch.max along dim=1 returns (max_value, index_of_max) per row
        # we only care about the index -> that's the predicted class

        correct += (predicted == labels).sum().item()
        total += labels.size(0)

    train_acc = 100 * correct / total
    print(f"Epoch {epoch+1}/{EPOCHS} | Loss: {running_loss:.4f} | Train Acc: {train_acc:.2f}%")

    # --- validation pass ---
    model.eval()
    # switches off dropout, freezes batchnorm stats — required for consistent eval

    val_correct, val_total = 0, 0
    with torch.no_grad():
        # tells PyTorch not to track gradients here -> saves memory and speed
        # since we're not calling .backward() during validation
        for images, labels in val_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            _, predicted = torch.max(outputs, dim=1)
            val_correct += (predicted == labels).sum().item()
            val_total += labels.size(0)

    val_acc = 100 * val_correct / val_total
    print(f"           Val Acc: {val_acc:.2f}%")

torch.save(model.state_dict(), MODEL_OUT)
# state_dict() is a dictionary of {layer_name: learned_weights}
# saving just this (not the whole model object) is the recommended PyTorch practice —
# it's smaller, more portable, and version-safe
print(f"Model saved to {MODEL_OUT}")
