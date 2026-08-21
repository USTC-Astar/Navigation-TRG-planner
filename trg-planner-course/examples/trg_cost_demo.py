"""TRG-Planner 教学用最小实验：观察安全因子 Gamma 如何改变路径偏好。

本例把一条候选边的代价简化为 d * (1 + Gamma * risk)，
真实论文还会从点云局部几何、可达性和 PCA 方向风险构建图。
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Edge:
    name: str
    distance_m: float
    risk: float

    def cost(self, gamma: float) -> float:
        # 风险在 [0, 1] 内时，Gamma 越大表示越愿意绕远路换安全性。
        return self.distance_m * (1.0 + gamma * self.risk)


def main() -> None:
    short_risky = Edge("A：短但有横坡", distance_m=4.0, risk=0.25)
    long_safe = Edge("B：绕行但平稳", distance_m=5.4, risk=0.04)

    print("单条边示例：d=4 m, w=0.25, Gamma=3")
    print(f"代价 = 4 * (1 + 3 * 0.25) = {short_risky.cost(3):.2f}")
    print("\nGamma  A代价  B代价  选择")
    print("-----  -----  -----  ----")
    for gamma in (0.0, 1.0, 2.0, 3.0, 5.0, 8.0):
        a = short_risky.cost(gamma)
        b = long_safe.cost(gamma)
        winner = short_risky.name if a < b else long_safe.name
        print(f"{gamma:>5.1f}  {a:>5.2f}  {b:>5.2f}  {winner}")


if __name__ == "__main__":
    main()
