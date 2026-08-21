# ROS / RViz 复现入口

课程网页不复制 ROS 工作区和构建产物。在配套目录布局中，课程项目位于 ROS 工作区内部，因此可以从课程项目根目录这样运行：

```bash
cd ..
./scripts/build.sh
./scripts/run_demo.sh
```

若你把课程目录单独移动到了其他位置，请先进入包含 `scripts/` 与 `src/` 的 ROS 工作区根目录，再执行后两条命令。

网页只负责解释 RViz 中的点云、TRG Marker 与 Path；完整依赖、参数和限制请同时查看该工作区自己的 `README.md`。
