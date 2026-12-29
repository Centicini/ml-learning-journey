# dataset.py

import os
import cv2
import torch
from torch.utils.data import Dataset
import numpy as np

CLASS_TO_IDX = {"control": 0, "onchocerciasis": 1, "lymphatic_filariasis": 2}
# fixed mapping from class name -> integer label
# CNNs output numbers, not strings, so every label needs to become an int

class NTDDataset(Dataset):
    # inheriting from torch's Dataset gives us compatibility with DataLoader,
    # which handles batching, shuffling, and parallel loading for us

    def __init__(self, root_dir):
        self.samples = []  # will hold (filepath, label) tuples

        for cls_name, idx in CLASS_TO_IDX.items():
            cls_dir = os.path.join(root_dir, cls_name)
            for fname in os.listdir(cls_dir):
                # os.listdir returns every filename inside that folder
                fpath = os.path.join(cls_dir, fname)
                self.samples.append((fpath, idx))
        # after this loop, self.samples is a flat list of every image path
        # paired with its numeric label, across all three classes

    def __len__(self):
        return len(self.samples)
        # PyTorch calls this to know how many samples exist total
        # (needed so DataLoader knows when an epoch is finished)

    def __getitem__(self, index):
        fpath, label = self.samples[index]

        img = cv2.imread(fpath)
        # reads image as BGR numpy array, shape (H, W, 3)

        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        # PyTorch/torchvision convention expects RGB, cv2 defaults to BGR — convert here

        img = img.astype(np.float32) / 255.0
        # cast to float32 and scale pixel values from [0,255] -> [0,1]
        # neural nets train far more stably on small, normalized numbers

        img = np.transpose(img, (2, 0, 1))
        # cv2 gives (Height, Width, Channels)
        # PyTorch conv layers expect (Channels, Height, Width) — so we swap axes

        img_tensor = torch.from_numpy(img)
        # converts the numpy array into a torch.Tensor, sharing the same memory

        label_tensor = torch.tensor(label, dtype=torch.long)
        # CrossEntropyLoss (used later) requires labels as long integers, not floats

        return img_tensor, label_tensor
        # __getitem__ MUST return exactly this (input, label) pair —
        # this is what DataLoader collects into a batch behind the scenes
