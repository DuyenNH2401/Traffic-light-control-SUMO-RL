"""
@author: Duyen Nguyen

"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import sumo_rl
from stable_baselines3 import PPO, DQN, A2C
from stable_baselines3.common.callbacks import CheckpointCallback

NET_FILE = "data/networks/RL2.net.xml"
ROUTE_FILE = "data/routes/RL2.rou.xml"
MODEL_DIR = "data/models"
LOG_DIR = "data/results/training_logs"

# Training settings
TOTAL_TIMESTEPS = 50000
LEARNING_RATE = 3e-4
GAMMA = 0.99

# Chọn thuật toán: "PPO", "DQN", "A2C", hoặc "ALL"
ALGORITHM = "PPO"

# Environment settings
NUM_SECONDS = 3600      
DELTA_TIME = 5          
USE_GUI = False


def create_env(net_path, route_path):
    """Create SUMO environment."""
    return sumo_rl.SumoEnvironment(
        net_file=str(net_path),
        route_file=str(route_path),
        num_seconds=NUM_SECONDS,
        delta_time=DELTA_TIME,
        use_gui=USE_GUI,
        single_agent=True,
    )


def train_ppo(env, log_dir, timesteps):
    """Train PPO."""
    print("\nTraining PPO...")
    model = PPO(
        "MlpPolicy", env,
        learning_rate=LEARNING_RATE,
        gamma=GAMMA,
        verbose=1,
        tensorboard_log=str(log_dir),
    )
    model.learn(total_timesteps=timesteps, progress_bar=True)
    return model


def train_dqn(env, log_dir, timesteps):
    """Train DQN."""
    print("\nTraining DQN...")
    model = DQN(
        "MlpPolicy", env,
        learning_rate=1e-3,
        buffer_size=50000,
        learning_starts=1000,
        gamma=GAMMA,
        verbose=1,
        tensorboard_log=str(log_dir),
    )
    model.learn(total_timesteps=timesteps, progress_bar=True)
    return model


def train_a2c(env, log_dir, timesteps):
    """Train A2C."""
    print("\nTraining A2C...")
    model = A2C(
        "MlpPolicy", env,
        learning_rate=7e-4,
        gamma=GAMMA,
        verbose=1,
        tensorboard_log=str(log_dir),
    )
    model.learn(total_timesteps=timesteps, progress_bar=True)
    return model


def main():
    project_root = Path(__file__).parent.parent
    (project_root / MODEL_DIR).mkdir(parents=True, exist_ok=True)
    (project_root / LOG_DIR).mkdir(parents=True, exist_ok=True)
    
    net_path = project_root / NET_FILE
    route_path = project_root / ROUTE_FILE
    
    # Algorithms to train
    algorithms = ["PPO", "DQN", "A2C"] if ALGORITHM == "ALL" else [ALGORITHM]
    trained_models = {}
    
    for algo in algorithms:
        env = create_env(net_path, route_path)
        print(f"\nTraffic lights: {env.ts_ids}")
        
        try:
            if algo == "PPO":
                model = train_ppo(env, project_root / LOG_DIR, TOTAL_TIMESTEPS)
            elif algo == "DQN":
                model = train_dqn(env, project_root / LOG_DIR, TOTAL_TIMESTEPS)
            elif algo == "A2C":
                model = train_a2c(env, project_root / LOG_DIR, TOTAL_TIMESTEPS)
            
            model_path = project_root / MODEL_DIR / f"{algo.lower()}_single"
            model.save(str(model_path))
            trained_models[algo] = str(model_path)
            print(f"{algo} saved: {model_path}")
            
        except KeyboardInterrupt:
            print(f"\n{algo} interrupted!")
        finally:
            env.close()
    
    print("\nDone! Models saved:")
    for algo, path in trained_models.items():
        print(f"  {algo}: {path}")


if __name__ == "__main__":
    main()
