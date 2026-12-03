import torch
from torch import Tensor

with torch.no_grad():
    x = torch.tensor(2, dtype=torch.float32, requires_grad=True)
    y = x**2
    z = y**3

    print(z) #64

    z.backward()
    print(x.grad)  