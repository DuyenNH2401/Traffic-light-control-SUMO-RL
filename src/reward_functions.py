"""
Reward functions for Traffic Light RL.
@author: Duyen Nguyen

Queue-based reward is recommended (best performance per research).
"""


def queue_reward(traffic_signal):
    """
    Queue-based reward: minimize queue length.
    
    Args:
        traffic_signal: TrafficSignal object from sumo_rl
        
    Returns:
        Negative queue length (lower queue = higher reward)
    """
    return -traffic_signal.get_total_queued()


def waiting_time_reward(traffic_signal):
    """
    Waiting time reward: minimize waiting time.
    """
    wait_times = traffic_signal.get_accumulated_waiting_time_per_lane()
    return -sum(wait_times)


def combined_reward(traffic_signal):
    """
    Combined reward: balance queue and waiting time.
    """
    queue = traffic_signal.get_total_queued()
    wait = sum(traffic_signal.get_accumulated_waiting_time_per_lane())
    return -0.5 * queue - 0.3 * wait


# Default reward function
DEFAULT_REWARD = queue_reward
