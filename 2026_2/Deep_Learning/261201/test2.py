import torch
from torch import Tensor


obj1 = torch.tensor([1, 2])
obj2 = torch.tensor([1, 2])
obj3 = obj2.view

obj2[0] = 100
print(obj1, obj2)