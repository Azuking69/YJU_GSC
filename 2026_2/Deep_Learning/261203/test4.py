import torch                                       # 1) torch 라이브러리 임포트
from torch.utils.data import Dataset, DataLoader   # 2) Dataset, DataLoader (.utils.data)
from torch.nn import Linear, MSELoss               # 3) Linear, MSELoss (.nn)
from torch.optim import SGD                        # 4) SGD (.optim)
from dlbasic import set_seed

set_seed(42)
# 1) 데이터셋 구성: 특징 5개, 샘플 1000개. 
# 정답 w, b를 정해 두고 y = Xw + b + 노이즈로 만든다.
TRUE_W, TRUE_B = torch.tensor([0.05, 0.30, 0.02, -0.03, -0.04]), 1.0
X = torch.rand(1000, 5) * torch.tensor([150.0, 5.0, 25.0, 40.0, 30.0])  # 특징마다 스케일이 다르다
y = (X @ TRUE_W + TRUE_B + 0.2 * torch.randn(1000)).unsqueeze(1)  # shape (1000, 1)
X_train, X_test, y_train, y_test = X[:800], X[800:], y[:800], y[800:]  # 학습 800, 테스트 200


# 2) TensorDataset으로 묶기
dataset = TensorDataset(X_train, y_train)  
dataloarder = DataLoader(dataset, batch_size=32, shuffle=False)  # 배치사이즈 32

for cnt, (x, y) in enumerate(dataloarder, 1):
    print(x, y)

    if cnt ==1:
        break