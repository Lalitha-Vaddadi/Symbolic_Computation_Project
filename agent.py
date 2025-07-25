import torch
import torch.nn as nn
import torch.optim as optim
import random

class PolicyNetwork(nn.Module):
    def __init__(self, input_dim, hidden_dim, outp, ut_dim):
        super(PolicyNetwork, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, output_dim),
            nn.Softmax(dim=-1)
        )

    def forward(self, x):
        return self.model(x)

class RLAgent:
    def __init__(self, action_space):
        self.actions = action_space
        self.policy = PolicyNetwork(input_dim=3, hidden_dim=16, output_dim=len(action_space))
        self.optimizer = optim.Adam(self.policy.parameters(), lr=0.01)

    def select_action(self, state_vector):
        state_tensor = torch.FloatTensor(state_vector)
        probs = self.policy(state_tensor)
        dist = torch.distributions.Categorical(probs)
        action_index = dist.sample()
        log_prob = dist.log_prob(action_index)
        return self.actions[action_index.item()], log_prob

    def update_policy(self, log_prob, reward):
        loss = -log_prob * reward
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
