# Smart Traffic Light Control using Reinforcement Learning

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org)
[![SUMO](https://img.shields.io/badge/SUMO-1.18+-green.svg)](https://sumo.dlr.de)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Điều khiển đèn giao thông thông minh sử dụng Deep Reinforcement Learning**

Dự án này sử dụng các thuật toán RL để huấn luyện agent điều khiển đèn giao thông, nhằm **giảm thiểu thời gian chờ** và **tối ưu hóa lưu lượng giao thông**.

---

## Mục lục

- [Tính năng](#-tính-năng)
- [Cấu trúc dự án](#-cấu-trúc-dự-án)
- [Cài đặt](#-cài-đặt)
- [Hướng dẫn sử dụng](#-hướng-dẫn-sử-dụng)
- [Kết quả](#-kết-quả)
- [Tác giả](#-tác-giả)

---

## Tính năng

- **3 thuật toán RL**: PPO, DQN, A2C để so sánh hiệu suất
- **Single Agent**: Một agent điều khiển tất cả đèn giao thông
- **Visualization**: Biểu đồ training và so sánh với Seaborn/Matplotlib
- **Baseline**: So sánh với fixed-timing để đánh giá hiệu quả

---

## Cấu trúc dự án

```
traffic-light-rl/
├── 📂 data/
│   ├── networks/          # SUMO network files (.net.xml)
│   ├── routes/            # Traffic routes (.rou.xml)
│   ├── models/            # Trained models (PPO, DQN, A2C)
│   └── results/           # Training logs & charts
│
├── 📂 src/                # Source code
│   ├── agents.py          # RL agent wrapper
│   ├── environment.py     # SUMO environment
│   ├── reward_functions.py # Reward functions
│   └── utils.py           # Helper functions
│
├── 📂 scripts/            # Training & evaluation scripts
│   ├── train_single.py    # Train single agent
│   ├── evaluate.py        # Evaluate trained models
│   ├── baseline_fixed.py  # Fixed-timing baseline
│   └── generate_report.py # Generate comparison charts
│
├── config.yaml            # Configuration file
├── requirements.txt       # Python dependencies
└── README.md
```

---

## Cài đặt

### 1. Cài đặt SUMO

**Windows:**
```bash
# Download từ: https://sumo.dlr.de/docs/Downloads.php
# Set environment variable:
set SUMO_HOME=C:\path\to\sumo
```

**Linux/Mac:**
```bash
sudo apt-get install sumo sumo-tools
export SUMO_HOME=/usr/share/sumo
```

### 2. Cài đặt Python dependencies

```bash
cd traffic-light-rl
pip install -r requirements.txt
```

### 3. Verify installation

```bash
python -c "import sumo_rl; print('OK!')"
```

---

## Hướng dẫn sử dụng

### Bước 1: Train model

```bash
# Train với PPO (khuyến nghị)
python scripts/train_single.py

# Hoặc train tất cả algorithms (PPO, DQN, A2C)
# Mở file và sửa: ALGORITHM = "ALL"
python scripts/train_single.py
```

### Bước 2: Chạy baseline

```bash
python scripts/baseline_fixed.py
```

### Bước 3: Evaluate model

```bash
python scripts/evaluate.py
```

### Bước 4: So sánh kết quả

```bash
python scripts/generate_report.py
```

---

## File Functions

| File | Chức năng |
|------|-----------|
| `train_single.py` | Train 1 agent điều khiển tất cả đèn (PPO/DQN/A2C) |
| `evaluate.py` | Đánh giá model đã train |
| `baseline_fixed.py` | Chạy baseline với fixed timing để so sánh |
| `generate_report.py` | Tạo biểu đồ so sánh RL vs Baseline |

---

## Thuật toán hỗ trợ

| Algorithm | Mô tả | Ưu điểm |
|-----------|-------|---------|
| **PPO** | Proximal Policy Optimization | Ổn định, hiệu quả cao |
| **DQN** | Deep Q-Network | Đơn giản, dễ hiểu |
| **A2C** | Advantage Actor-Critic | Nhanh, sample efficient |

**Khuyến nghị:** Sử dụng **PPO** với **queue-based reward** để đạt kết quả tốt nhất.

---

## Kết quả mong đợi

Sau khi train, model RL có thể:
- Giảm **20-40%** thời gian chờ so với fixed timing
- Tăng **throughput** (lượng xe qua ngã tư)
- Thích ứng với các điều kiện giao thông khác nhau

---

## Tác giả

**Duyen Nguyen**

---

## License

MIT License - Xem file [LICENSE](LICENSE) để biết thêm chi tiết.

---

## Tham khảo

- [SUMO Documentation](https://sumo.dlr.de/docs/)
- [sumo-rl Library](https://github.com/LucasAlegre/sumo-rl)
- [Stable-Baselines3](https://stable-baselines3.readthedocs.io/)
