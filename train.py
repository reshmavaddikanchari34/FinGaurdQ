import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
import pennylane as qml
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# Load
data = pd.read_csv("fraud_dataset_10875.csv")
data = pd.get_dummies(data, columns=['platform'], drop_first=True)

X = data[['amount','hour','is_night','platform_risk']]
y = data['label']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, _, y_train, _ = train_test_split(
    X_scaled, y.values, test_size=0.2, stratify=y, random_state=42
)

X_train = torch.tensor(X_train, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32).view(-1,1)

# Quantum
n_qubits = 4
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch")
def qlayer(inputs, weights):
    qml.templates.AngleEmbedding(inputs, wires=range(n_qubits))
    qml.templates.StronglyEntanglingLayers(weights, wires=range(n_qubits))
    return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]

weight_shapes = {"weights": (2, n_qubits, 3)}

class QRNN(nn.Module):
    def __init__(self,input_size):
        super().__init__()
        self.fc1 = nn.Linear(input_size,n_qubits)
        self.q = qml.qnn.TorchLayer(qlayer, weight_shapes)
        self.fc2 = nn.Linear(n_qubits,16)
        self.fc3 = nn.Linear(16,1)

    def forward(self,x):
        x = torch.tanh(self.fc1(x))
        x = torch.tanh(self.q(x))
        x = torch.relu(self.fc2(x))
        return torch.sigmoid(self.fc3(x))

model = QRNN(X_train.shape[1])

opt = optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.BCELoss()

for epoch in range(10):
    out = model(X_train)
    loss = loss_fn(out, y_train)

    opt.zero_grad()
    loss.backward()
    opt.step()

    print(f"Epoch {epoch+1} Loss: {loss.item():.4f}")

# Save
torch.save(model.state_dict(), "model.pth")
joblib.dump(scaler, "scaler.pkl")

print("Model + Scaler saved ✅")