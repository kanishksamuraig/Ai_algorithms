import gymnasium as gym
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
import random
import numpy as np
from collections import deque
import time

# --- Hyperparameters ---
ENV_NAME = "CartPole-v1"
GAMMA = 0.99
LR = 0.001
MEMORY_SIZE = 10000
BATCH_SIZE = 64
EPSILON_START = 1.0
EPSILON_END = 0.01
EPSILON_DECAY = 0.995
TARGET_UPDATE = 10
NUM_EPISODES = 200

# --- Q-Network Definition ---
class QNetwork(nn.Module):
    """Neural Network for approximating the Q-function."""
    def __init__(self, state_size, action_size):
        super(QNetwork, self).__init__()
        self.fc1 = nn.Linear(state_size, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, action_size)

    def forward(self, x):
        """Forward pass through the network."""
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        return self.fc3(x)

# --- Replay Memory ---
class ReplayMemory:
    """A deque to store experiences for training."""
    def __init__(self, capacity):
        self.memory = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, done):
        """Save an experience."""
        self.memory.append((state, action, reward, next_state, done))

    def sample(self, batch_size):
        """Randomly sample a batch of experiences from memory."""
        return random.sample(self.memory, batch_size)

    def __len__(self):
        """Return the current size of internal memory."""
        return len(self.memory)

# --- DQN Agent ---
class DQNAgent:
    """Interacts with and learns from the environment."""
    def __init__(self, state_size, action_size):
        self.state_size = state_size
        self.action_size = action_size

        # Q-Network
        self.model = QNetwork(state_size, action_size)
        self.target_model = QNetwork(state_size, action_size)
        self.target_model.load_state_dict(self.model.state_dict())
        self.target_model.eval() # Target network is only for evaluation

        self.optimizer = optim.Adam(self.model.parameters(), lr=LR)
        self.memory = ReplayMemory(MEMORY_SIZE)
        self.epsilon = EPSILON_START

    def act(self, state):
        """Choose an action based on the epsilon-greedy policy."""
        if random.random() < self.epsilon:
            return random.randint(0, self.action_size - 1)
        
        state = torch.FloatTensor(state).unsqueeze(0)
        with torch.no_grad():
            q_values = self.model(state)
        return q_values.argmax().item()

    def train(self):
        """Train the model on a batch of experiences from memory."""
        if len(self.memory) < BATCH_SIZE:
            return

        batch = self.memory.sample(BATCH_SIZE)
        states, actions, rewards, next_states, dones = zip(*batch)

        states = torch.FloatTensor(np.array(states))
        actions = torch.LongTensor(actions).unsqueeze(1)
        rewards = torch.FloatTensor(rewards).unsqueeze(1)
        next_states = torch.FloatTensor(np.array(next_states))
        dones = torch.FloatTensor(dones).unsqueeze(1)
        
        # Get Q-values for current states
        q_values = self.model(states).gather(1, actions)

        # Get Q-values for next states from target model
        with torch.no_grad():
            q_next = self.target_model(next_states).max(1)[0].unsqueeze(1)
            # Compute the target Q-value
            q_target = rewards + (1 - dones) * GAMMA * q_next

        # Compute loss
        loss = F.mse_loss(q_values, q_target)

        # Optimize the model
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

# --- Main Training Loop ---
if __name__ == "__main__":
    env = gym.make(ENV_NAME, render_mode="human") # "human" mode shows game window
    state_size = env.observation_space.shape[0]
    action_size = env.action_space.n
    agent = DQNAgent(state_size, action_size)

    for episode in range(NUM_EPISODES):
        state, _ = env.reset()
        total_reward = 0
        done = False

        while not done:
            env.render()
            action = agent.act(state)
            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated

            agent.memory.push(state, action, reward, next_state, done)
            state = next_state
            total_reward += reward
            agent.train()
            time.sleep(0.01) # Slow down rendering

        # Decay epsilon
        if agent.epsilon > EPSILON_END:
            agent.epsilon *= EPSILON_DECAY

        # Update the target network
        if episode % TARGET_UPDATE == 0:
            agent.target_model.load_state_dict(agent.model.state_dict())

        print(f"Episode {episode+1}, Reward: {total_reward}, Epsilon: {agent.epsilon:.2f}")

    env.close()
