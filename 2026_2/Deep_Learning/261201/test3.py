import torch
from torch import Tensor

obj1 = torch.arange(10, 130, 10).reshape(3, -1)


# Accessing scheme for each element
print(obj1)
print(obj1[:, [0, 2]].unsqueeze(1))  # Accessing the second row