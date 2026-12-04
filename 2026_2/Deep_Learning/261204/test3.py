import torch
from sklearn.datasets import load_digits
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from dlbasic import set_seed

set_seed(42)d

set_seed(42)
# 1) 데이터셋 구성: 8x8 손글씨 숫자 이미지 1797장. 내려받지 않아도 scikit-learn에 들어 있다.X는 이미지를 한 줄로 편 픽셀 64개(값 0~16), y는 그 이미지가 나타내는 숫자(0~9)다.data, target = load_digits(return_X_y=True)  # numpy 배열 두 개
X = torch.tensor(data, dtype=torch.float32)  # shape (1797, 64)
y = torch.tensor(target, dtype=torch.long)  # shape (1797,). 분류의 정답은 정수다.
# 실제 데이터는 순서에 규칙이 있을 수 있으므로, 섞은 뒤에 나눈다. 학습 1500, 테스트 297.order = torch.randperm(len(X))
X, y = X[order], y[order]
X_train, X_test, y_train, y_test = X[:1500], X[1500:], y[:1500], y[1500:]


data = torch.randperm(5)
print(data)
print(data[torch.randperm(5)])