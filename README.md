# TRG-Planner ROS1 / RViz 复现

本工作区复现论文 **TRG-Planner: Traversal Risk Graph-Based Path Planning in
Unstructured Environments for Safe and Efficient Navigation** 的公开实现，并为
Ubuntu 20.04、ROS 1 Noetic 和 RViz 提供一键演示入口。

当前版本复用作者公开的 C++ 核心算法、ROS1 管线和预构建山地/室内点云地图。
RViz 中可以查看：

- 2.5D 高程点云地图；
- TRG 节点与边；
- 从白色到红色表示风险逐渐升高的边；
- 起点、目标点和风险感知规划路径；
- 通过 RViz 的 `2D Pose Estimate` 和 `2D Nav Goal` 重新指定起终点。

## 环境

- Ubuntu 20.04
- ROS 1 Noetic
- CMake 3.16+
- PCL、Eigen3、OpenCV、yaml-cpp、grid_map

本机上述依赖已经安装。若换到其他机器，需要先安装对应的 ROS Noetic 软件包。

## 构建

在工作区根目录运行：

```bash
cd /home/zzs/trg_planner_rviz_ws
./scripts/build.sh
```

脚本会把 TRG 核心库安装到工作区自己的 `local/` 目录，不会写入 `/usr/local`
或修改其他 ROS 工作区。

正常结果应以 `Built target trg_ros1_node` 和 catkin 构建成功结束。

## 启动 RViz 演示

```bash
cd /home/zzs/trg_planner_rviz_ws
./scripts/run_demo.sh
```

默认加载论文作者提供的山地地图，并自动发布一组起点和目标点。图构建完成后，
RViz 会显示风险着色的 TRG 和规划路径。

切换到室内地图：

```bash
./scripts/run_demo.sh indoor
```

只启动交互模式、不自动发送目标点：

```bash
./scripts/run_demo.sh mountain false
```

然后在 RViz 中依次点击：

1. `2D Pose Estimate` 设置机器人当前位置；
2. `2D Nav Goal` 设置目标位置。

## 主要话题

| 话题 | 类型 | 内容 |
| --- | --- | --- |
| `/trg/output/default_preMap` | `sensor_msgs/PointCloud2` | 预构建高程地图 |
| `/trg/debug/default_globalTRG` | `visualization_msgs/MarkerArray` | 全局 TRG 节点与风险边 |
| `/trg/output/default_path` | `nav_msgs/Path` | 最终规划路径 |
| `/trg/output/default_goal` | `sensor_msgs/PointCloud2` | 当前目标点 |
| `/trg/debug/default_pathInfo` | `std_msgs/Float32MultiArray` | 距离、耗时和平均风险 |

## 论文参数对应

山地演示默认采用论文/官方配置中的主要参数：机器人半径 `0.3 m`、节点扩张距离
`0.6 m`、高度阈值 `0.16 m`、安全因子 `3.0`。

## 当前边界

当前阶段复现的是公开代码对应的预构建地图全局规划与 RViz 可视化。论文中的
Unitree Go1 真机闭环、FAST-LIO2、在线 elevation mapping、DreamWaQ 控制器和
完全一致的统计实验尚未集成；这些模块需要额外传感器数据、仿真或机器人平台。

## 来源与许可证

- 论文：<https://arxiv.org/abs/2501.01806>
- 项目页：<https://trg-planner.github.io/>
- 官方源码：<https://github.com/url-kaist/TRG-planner>

导入的 TRG-Planner 源码保留作者原始版权和许可证。其许可证为
**Apache-2.0 with Commons Clause**，限制将该软件作为主要价值来源进行销售；
研究和非营利用途不受该附加条款影响。详见
`src/TRG-planner/LICENSE`。

