import torch
from torch import Tensor

x = torch.tensor(2, dtype=torch.float32, requires_grad=True)

y = x**2

z = y**3
z.backward()

print(x.grad)  