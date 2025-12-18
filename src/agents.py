"""
@author: Duyen Nguyen
"""

from pathlib import Path
from stable_baselines3 import PPO, DQN


class TrafficAgent:
    
    def __init__(self, agent_id, algorithm="PPO"):
        self.agent_id = agent_id
        self.algorithm = algorithm
        self.model = None
    
    def create_model(self, env, **kwargs):
        if self.algorithm == "PPO":
            self.model = PPO("MlpPolicy", env, **kwargs)
        elif self.algorithm == "DQN":
            self.model = DQN("MlpPolicy", env, **kwargs)
        return self.model
    
    def predict(self, observation, deterministic=True):
        if self.model is None:
            raise RuntimeError("Model not created yet!")
        return self.model.predict(observation, deterministic=deterministic)
    
    def save(self, path):
        if self.model:
            self.model.save(str(path))
    
    def load(self, path):
        if self.algorithm == "PPO":
            self.model = PPO.load(str(path))
        elif self.algorithm == "DQN":
            self.model = DQN.load(str(path))
