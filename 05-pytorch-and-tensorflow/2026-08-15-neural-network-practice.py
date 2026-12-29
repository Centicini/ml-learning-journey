# model.py

import torch
import torch.nn as nn

class CeniviewCNN(nn.Module):
    # every PyTorch model subclasses nn.Module — it gives you automatic
    # parameter tracking, .to(device), .train()/.eval() mode switching, etc.

    def __init__(self, num_classes=3):
        super().__init__()
        # MUST call the parent class's __init__ first, or nn.Module's internal
        # bookkeeping (for tracking layers/parameters) never gets set up

        # --- Block 1 ---
        self.conv1 = nn.Conv2d(in_channels=3, out_channels=16, kernel_size=3, padding=1)
        # in_channels=3  -> input is an RGB image
        # out_channels=16 -> learn 16 different filters, each detecting a pattern
        #                    (edges, colour blobs, texture at this stage)
        # kernel_size=3  -> each filter is a 3x3 sliding window
        # padding=1      -> pad the border with zeros so output stays same H/W as input
        self.bn1 = nn.BatchNorm2d(16)
        # normalizes activations across the batch so training is faster/more stable
        # (keeps values from drifting to extremes as they pass through layers)
        self.pool1 = nn.MaxPool2d(kernel_size=2, stride=2)
        # slides a 2x2 window, keeps only the MAX value in each window
        # this halves H and W (128 -> 64) and keeps the strongest signal —
        # makes the network care less about exact pixel position (translation tolerance)

        # --- Block 2 ---
        self.conv2 = nn.Conv2d(16, 32, kernel_size=3, padding=1)
        # takes the 16 feature maps from block 1, learns 32 NEW filters
        # combining them — this level starts detecting more complex shapes
        # (nodule edges, ellipse curvature) built from block 1's simple edges
        self.bn2 = nn.BatchNorm2d(32)
        self.pool2 = nn.MaxPool2d(2, 2)
        # 64 -> 32

        # --- Block 3 ---
        self.conv3 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        # deepest conv block: 64 filters, capturing high-level patterns
        # like "cluster of dark nodules" or "swollen discoloured region"
        self.bn3 = nn.BatchNorm2d(64)
        self.pool3 = nn.MaxPool2d(2, 2)
        # 32 -> 16

        self.relu = nn.ReLU(inplace=True)
        # activation function applied after every conv+batchnorm:
        # ReLU(x) = max(0, x) — kills negative values, keeps positive ones
        # this is what lets the network learn NON-linear patterns
        # (without it, stacking layers would collapse to one big linear function)
        # inplace=True modifies the tensor directly to save memory, no separate copy

        self.dropout = nn.Dropout(p=0.4)
        # during TRAINING only: randomly zeroes 40% of neurons each forward pass
        # forces the network to not over-rely on any single feature -> reduces overfitting
        # automatically disabled during model.eval() (inference mode)

        # after 3 pooling layers: 128 -> 64 -> 32 -> 16
        # so final feature map is 64 channels x 16 x 16 spatial size
        self.fc1 = nn.Linear(64 * 16 * 16, 128)
        # fully connected layer: flattens the 3D feature map into a long vector
        # (64*16*16 = 16384 numbers) and learns to compress it down to 128
        # "summary" features — this is where the network starts reasoning about
        # the WHOLE image rather than local patches
        self.fc2 = nn.Linear(128, num_classes)
        # final output layer: 128 -> 3 (one raw score per class)
        # NOTE: no softmax here — we output raw "logits" and let the loss
        # function (CrossEntropyLoss) apply softmax internally during training

    def forward(self, x):
        # forward() defines how data actually flows through the layers
        # PyTorch calls this automatically when you do model(x) — never call
        # forward() directly, always call the model instance itself

        x = self.pool1(self.relu(self.bn1(self.conv1(x))))
        # read right to left: conv1 -> batchnorm -> relu -> maxpool
        x = self.pool2(self.relu(self.bn2(self.conv2(x))))
        x = self.pool3(self.relu(self.bn3(self.conv3(x))))

        x = x.view(x.size(0), -1)
        # x.size(0) = batch size (kept as-is)
        # -1 tells PyTorch "flatten everything else into one dimension"
        # so shape goes from (batch, 64, 16, 16) -> (batch, 16384)

        x = self.dropout(self.relu(self.fc1(x)))
        x = self.fc2(x)
        # final shape: (batch_size, 3) — one logit per class, per image

        return x
        # returning raw logits (not probabilities) — CrossEntropyLoss expects
        # this during training; for actual predictions we'll apply softmax
        # ourselves later in the FastAPI code, where we need real percentages
