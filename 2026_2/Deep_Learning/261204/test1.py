import torch
from torch import Tensor
from torch.utils.data import TensorDataset, DataLoader  # データを「ペアにする箱」と「束で配る係」
from torch.nn import Linear, MSELoss   # 次のステップで使う（モデルの層／損失）※今はまだ使わない
from torch.optim import SGD            # 次のステップで使う（更新係）  ※今はまだ使わない
from dlbasic import set_seed           # 授業プロジェクトの部品。乱数を固定する関数

set_seed(42)  # 乱数の種を42に固定 → 何回実行しても同じデータができる（再現性）

TRUE_W, TRUE_B = torch.tensor([0.05, 0.30, 0.02, -0.03, -0.04]), 1.0
X = torch.rand(1000, 5) * torch.tensor([150.0, 5.0, 25.0, 40.0, 30.0])
y = (X @ TRUE_W + TRUE_B + 0.2 * torch.randn(1000)).unsqueeze(1)
X_train, X_test, y_train, y_test = X[:800], X[800:], y[:800], y[800:]



train_mean, train_std = X_train.mean(dim=0), X_train.std(dim=0)  # 平均と標準偏差を計算
X_train, X_test = (X_train - train_mean) / train_std, (X_test - train_mean) / train_std  # 標準化

dataset = TensorDataset(X_train, y_train)
data_loader = DataLoader(dataset, batch_size=5, shuffle=False)

model = torch.nn.Linear(5, 1, bias=True)  

loss_fn = MSELoss()  # 平均二乗誤差の損失関数を使う

# for parametor in model.parameters():
#     print(parametor)  # モデルのパラメータを表示する
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)  # 確率的勾配降下法で学習する

epochs = 50

for epoch in range(1, epochs + 1): # epoch
    for input, target in data_loader:       # step
        # 예측값 -> 로스 계산
        loss = loss_fn(model(input), target) 

        # 모델 -> 파라미터 -> 기울기 값을 0으로 설정
        optimizer.zero_grad()  # 기울기 초기화

        # 역전파
        loss.backward()  # 역전파

        # 파라미터 업데이트
        optimizer.step()  # 파라미터 업데이트


    with torch.no_grad():
        loss_test: Tensor = loss_fn(model(X_test), y_test)
        print(f"{epoch}th Train loss: {loss:.4f}, Test loss: {loss_test:.4f}")