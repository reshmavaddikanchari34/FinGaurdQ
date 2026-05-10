import torch
import torch.nn as nn
import pennylane as qml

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