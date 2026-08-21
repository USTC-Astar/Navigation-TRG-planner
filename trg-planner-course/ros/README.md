# ROS / RViz 复现入口

课程网页不复制 ROS 工作区和构建产物。在配套目录布局中，课程项目位于 ROS 工作区内部，因此可以从课程项目根目录这样运行：

```bash
cd ..
./scripts/build.sh
./scripts/run_demo.sh
```

若你把课程目录单独移动到了其他位置，请先进入包含 `scripts/` 与 `src/` 的 ROS 工作区根目录，再执行后两条命令。

## 地图文件

ROS/RViz 示例需要预构建点云地图，但课程仓库不直接提交 `.pcd`。示例配置里使用的路径是官方 TRG-Planner 包下的：

```text
prebuilt_maps/sim_mountain_0.1.pcd
prebuilt_maps/sim_indoor_0.1.pcd
```

可以从课程项目根目录下载到 ROS 包对应目录：

```bash
./scripts/download_maps.sh ../src/TRG-planner/prebuilt_maps
```

如果你的目录布局不同，把参数替换为自己的 `TRG-planner/prebuilt_maps` 绝对路径即可。

网页只负责解释 RViz 中的点云、TRG Marker 与 Path；完整依赖、参数和限制请同时查看该工作区自己的 `README.md`。
