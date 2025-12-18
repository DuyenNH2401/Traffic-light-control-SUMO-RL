"""
@author: Duyen Nguyen
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import numpy as np
import pandas as pd
import sumo_rl
from stable_baselines3 import PPO

NET_FILE = "data/networks/RL2.net.xml"
ROUTE_FILE = "data/routes/RL2.rou.xml"
MODEL_PATH = "data/models/ppo_single.zip"
RESULTS_DIR = "data/results"

NUM_EPISODES = 10
NUM_SECONDS = 3600
USE_GUI = True


def main():
    project_root = Path(__file__).parent.parent
    net_path = project_root / NET_FILE
    route_path = project_root / ROUTE_FILE
    model_path = project_root / MODEL_PATH
    
    model = PPO.load(str(model_path))
    
    results = []
    
    for episode in range(1, NUM_EPISODES + 1):
        env = sumo_rl.SumoEnvironment(
            net_file=str(net_path),
            route_file=str(route_path),
            num_seconds=NUM_SECONDS,
            use_gui=USE_GUI,
            single_agent=True,
        )
        
        obs, info = env.reset()
        episode_reward = 0
        steps = 0
        
        done = False
        while not done:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = env.step(action)
            episode_reward += reward
            steps += 1
            done = terminated or truncated
        
        env.close()
        
        results.append({
            'episode': episode,
            'reward': episode_reward,
            'steps': steps
        })
        
        print(f"Episode {episode:3d} | Reward: {episode_reward:8.1f} | Steps: {steps}")
    
    df = pd.DataFrame(results)
    
    print("\n" + "=" * 50)
    print("EVALUATION RESULTS")
    print("=" * 50)
    print(f"Mean reward: {df['reward'].mean():.1f} ± {df['reward'].std():.1f}")
    print(f"Best: {df['reward'].max():.1f}")
    print(f"Worst: {df['reward'].min():.1f}")
    
    results_path = project_root / RESULTS_DIR / "eval_results.csv"
    results_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(results_path, index=False)
    print(f"\nResults saved: {results_path}")


if __name__ == "__main__":
    main()
