import torch
from torch import Tensor


obj1 = torch.arange(1, 11)

print(obj1)
print(f"shape: {obj1.shape}")
print(f"dtype: {obj1.dtype}")
print(f"dimen: {obj1.ndim}\n\n")


# 분석 포인트
obj2 = obj1.clone().reshape(2, 5)

obj2[0, 0] = 900
print(obj2)
print(f"shape: {obj2.shape}")
print(f"dtype: {obj2.dtype}")
print(f"dimen: {obj2.ndim}\n\n")

      
# Key point -> 결과 확인 포인트
print(obj1)
print(f"shape: {obj1.shape}")
print(f"dtype: {obj1.dtype}")
print(f"dimen: {obj1.ndim}")