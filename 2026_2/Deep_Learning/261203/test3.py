import torch
from torch import Tensor

x = torch.tensor(2, dtype=torch.float32, requires_grad=True)
y = x**2
z = y**3

print(z) #64

z.backward()
print(x.grad)  


x.grad.zero_()  # 기울기 초기화
y = x**2
z = y**3

print(z) #64


z.backward()
print(x.grad)


y = x**2
z = y**3

print(z) #64

z.backward()
print(x.grad)