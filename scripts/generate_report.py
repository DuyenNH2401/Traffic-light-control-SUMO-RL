"""
Generate comparison report with charts.
@author: Duyen Nguyen
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

RESULTS_DIR = "data/results"
BASELINE_FILE = "baseline_fixed.csv"
RL_FILE = "eval_results.csv"

def main():
    print("=" * 50)
    print("GENERATING COMPARISON REPORT")
    print("=" * 50)
    
    project_root = Path(__file__).parent.parent
    results_dir = project_root / RESULTS_DIR
    
    # Load data
    baseline_path = results_dir / BASELINE_FILE
    rl_path = results_dir / RL_FILE
    
    if not baseline_path.exists():
        print(f"Error: Run baseline_fixed.py first!")
        return
    if not rl_path.exists():
        print(f"Error: Run evaluate.py first!")
        return
    
    baseline_df = pd.read_csv(baseline_path)
    rl_df = pd.read_csv(rl_path)
    
    baseline_df['method'] = 'Fixed Timing'
    rl_df['method'] = 'RL Agent'
    
    combined = pd.concat([baseline_df, rl_df], ignore_index=True)
    
    # Create chart
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Boxplot
    ax = axes[0]
    sns.boxplot(data=combined, x='method', y='reward', ax=ax, palette='Set2')
    ax.set_title('Reward Distribution', fontweight='bold')
    ax.set_xlabel('')
    ax.set_ylabel('Total Reward')
    
    # Bar comparison
    ax = axes[1]
    means = [baseline_df['reward'].mean(), rl_df['reward'].mean()]
    bars = ax.bar(['Fixed Timing', 'RL Agent'], means, color=['#E74C3C', '#2ECC71'])
    ax.set_title('Mean Reward Comparison', fontweight='bold')
    ax.set_ylabel('Mean Reward')
    
    # Add values on bars
    for bar, val in zip(bars, means):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                f'{val:.1f}', ha='center', fontsize=12)
    
    plt.tight_layout()
    
    # Save chart
    chart_path = results_dir / 'comparison_chart.png'
    plt.savefig(chart_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    # Print summary
    baseline_mean = baseline_df['reward'].mean()
    rl_mean = rl_df['reward'].mean()
    improvement = (rl_mean - baseline_mean) / abs(baseline_mean) * 100 if baseline_mean != 0 else 0
    
    print("\n" + "=" * 50)
    print("COMPARISON SUMMARY")
    print("=" * 50)
    print(f"Fixed Timing: {baseline_mean:.1f}")
    print(f"RL Agent: {rl_mean:.1f}")
    print(f"Improvement: {improvement:+.1f}%")
    print(f"\nChart saved: {chart_path}")
    
    if improvement > 0:
        print("\nRL agent performs better!")
    else:
        print("\nNeed more training")


if __name__ == "__main__":
    main()
