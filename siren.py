import numpy as np
import torch
import torch.nn as nn

class SineLayer(nn.Module):
    def __init__(self, in_f, out_f, is_first=False, omega_0=30.0):
        super().__init__()
        self.omega_0 = omega_0
        self.is_first = is_first
        self.linear = nn.Linear(in_f, out_f)
        self._init_weights(in_f)

    def _init_weights(self, in_f):
        with torch.no_grad():
            if self.is_first:
                bound = 1.0 / in_f
            else:
                bound = np.sqrt(6.0 / in_f) / self.omega_0
            self.linear.weight.uniform_(-bound, bound)
            self.linear.bias.uniform_(-bound, bound)
    
    def forward(self, x):
        return torch.sin(self.omega_0 * self.linear(x))

    def pre_activation(self, x):
        return self.omega_0 * self.linear(x)
    