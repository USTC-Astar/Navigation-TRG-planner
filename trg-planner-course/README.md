# TRG-Planner Visual Course / TRG-Planner 可视化课程

中文：这是一个面向机器人导航学习者的中文可视化课程项目，用图解、可读公式、交互组件和最小 Python 实验讲解论文 **TRG-Planner: Traversal Risk Graph-Based Path Planning in Unstructured Environments for Safe and Efficient Navigation**。

English: This repository is a visual course for robotics navigation learners. It explains **TRG-Planner: Traversal Risk Graph-Based Path Planning in Unstructured Environments for Safe and Efficient Navigation** with diagrams, readable formulas, interactive components, and a minimal Python experiment.

## What It Contains / 项目内容

中文：课程重点解释通行风险图（Traversal Risk Graph, TRG）如何从先验点云地图和在线感知中构建，如何计算方向风险权重 `w`，以及风险感知 A* 如何在“短路径”和“低风险路径”之间取舍。

English: The course focuses on how the Traversal Risk Graph (TRG) is built from a prior point-cloud map and online perception, how the directional risk weight `w` is computed, and how risk-aware A* trades off short paths against safer paths.

- 中文：`web/` 保存 VitePress 课程网页源码。
- English: `web/` contains the VitePress course website source.
- 中文：`examples/` 保存不依赖第三方库的教学实验。
- English: `examples/` contains standalone teaching experiments without third-party Python dependencies.
- 中文：`ros/` 保存 ROS/RViz 复现入口说明，真正的 ROS 工作区不复制进本仓库。
- English: `ros/` contains ROS/RViz reproduction notes. The full ROS workspace is not vendored into this repository.

## Directory Layout / 目录结构

```text
trg-planner-course/
├── README.md                         # Bilingual project guide / 中英双语项目说明
├── .gitignore                        # Generated files and local state / 生成产物与本地状态忽略规则
├── examples/
│   └── trg_cost_demo.py              # Minimal risk-cost demo / 最小风险代价实验
├── ros/
│   └── README.md                     # ROS/RViz reproduction notes / ROS/RViz 复现说明
├── scripts/
│   └── download_maps.sh              # Map download helper / 地图下载脚本
└── web/
    ├── package.json                  # VitePress scripts and dependencies / 网页脚本与依赖
    ├── package-lock.json             # Locked npm dependency graph / npm 锁定文件
    └── docs/
        ├── index.md                  # Main course page / 课程正文
        ├── public/                   # Static assets / 静态资源
        └── .vitepress/
            ├── config.mts            # Site config / 站点配置
            └── theme/                # Vue components and styles / Vue 组件与样式
```

## Requirements / 环境要求

中文：网页部分需要 Node.js 18+ 和 npm 9+；当前验证环境为 Node.js 20。Python 示例只使用标准库，建议 Python 3.9+。

English: The website requires Node.js 18+ and npm 9+. The current verification environment uses Node.js 20. The Python example only uses the standard library; Python 3.9+ is recommended.

## Install / 安装依赖

中文：在项目根目录执行：

English: Run from the repository root:

```bash
cd /path/to/trg-planner-course
cd web
npm install
```

## Run The Course Website / 启动课程网页

中文：在 `web/` 目录执行：

English: Run inside `web/`:

```bash
npm run dev
```

中文：然后打开终端打印的本地地址，通常是 `http://localhost:5173`。开发服务器默认只用于本机预览。

English: Open the local URL printed by the terminal, usually `http://localhost:5173`. The development server is intended for local preview.

## Build And Preview / 构建与预览

中文：在 `web/` 目录执行：

English: Run inside `web/`:

```bash
npm run build
npm run preview
```

中文：正常情况下，`npm run build` 会生成 `web/docs/.vitepress/dist/`。该目录是构建产物，已被 `.gitignore` 排除，不需要提交到 GitHub。

English: A successful `npm run build` generates `web/docs/.vitepress/dist/`. This directory is a build artifact, ignored by `.gitignore`, and should not be committed.

## Security Notes / 安全说明

中文：静态课程页本身不需要服务端密钥或环境变量。`npm audit --omit=dev` 当前为 0 项漏洞；完整 `npm audit` 仍会报告 VitePress 1.6.4 依赖链中的 Vite/esbuild 开发服务器公告。该公告主要影响本地开发服务器，因此不要把 `npm run dev` 暴露到不可信网络。

English: The static course site does not require server-side secrets or environment variables. `npm audit --omit=dev` currently reports 0 vulnerabilities. A full `npm audit` still reports Vite/esbuild development-server advisories through the VitePress 1.6.4 dependency chain. These advisories mainly affect the local development server, so do not expose `npm run dev` to untrusted networks.

## Run The Minimal Experiment / 运行最小实验

中文：在项目根目录执行：

English: Run from the repository root:

```bash
python3 examples/trg_cost_demo.py
```

中文：脚本会打印不同安全因子 `Gamma` 下两条候选路径的总代价，展示风险权重如何改变路径偏好。它是教学用二维简化模型，不等价于论文完整的点云、PCA 和 ROS 实现。

English: The script prints the total costs of two candidate paths under different safety factors `Gamma`, showing how risk weighting changes path preference. It is a two-dimensional teaching model and is not a full replacement for the paper's point-cloud, PCA, and ROS implementation.

## ROS/RViz Reproduction / ROS/RViz 复现

中文：课程网页只解释 RViz 中的点云、TRG Marker 和 Path，不复制完整 ROS 工作区。如果本项目位于此前创建的 ROS 工作区内部，可从项目根目录运行：

English: This course explains point clouds, TRG markers, and paths shown in RViz, but it does not vendor the full ROS workspace. If this project is located inside the previously created ROS workspace, run from this project root:

```bash
cd ..
./scripts/build.sh
./scripts/run_demo.sh
```

中文：如果你把课程目录单独移动到了其他位置，请先进入包含 `scripts/` 与 `src/` 的 ROS 工作区根目录，再执行构建和演示命令。更多说明见 `ros/README.md`。

English: If the course folder is moved elsewhere, first enter the ROS workspace root that contains `scripts/` and `src/`, then run the build and demo commands. See `ros/README.md` for details.

## Map Data / 地图数据

中文：GitHub 仓库不直接提交 `.pcd` 地图文件。当前 TRG-Planner 示例地图包括 `sim_indoor_0.1.pcd` 和 `sim_mountain_0.1.pcd`；本机检查到它们大约为 53 MB 和 7.6 MB。地图属于可下载数据，不适合放进普通 Git 历史，尤其是后续更新会让仓库体积持续膨胀。

English: This GitHub repository does not commit `.pcd` map files directly. The current TRG-Planner sample maps are `sim_indoor_0.1.pcd` and `sim_mountain_0.1.pcd`; locally they are about 53 MB and 7.6 MB. They are downloadable data assets and are not suitable for normal Git history, especially because future updates would keep increasing repository size.

中文：只想查看课程网页时，不需要地图文件。需要跑 ROS/RViz 示例时，可以把地图下载到 TRG-Planner ROS 包的 `prebuilt_maps/` 目录：

English: Map files are not needed for the course website. They are needed only for the ROS/RViz demo. Download them into the TRG-Planner ROS package's `prebuilt_maps/` directory:

```bash
cd /path/to/trg-planner-course
./scripts/download_maps.sh /path/to/TRG-planner/prebuilt_maps
```

中文：在本文档使用的工作区布局中，等价命令是：

English: With the workspace layout used by this document, the equivalent command is:

```bash
cd /home/zzs/trg_planner_ws/trg-planner-course
./scripts/download_maps.sh ../src/TRG-planner/prebuilt_maps
```

中文：下载完成后，应能看到：

English: After downloading, you should see:

```text
sim_indoor_0.1.pcd
sim_mountain_0.1.pcd
```

中文：如果你确实想把地图随仓库一起发布，推荐使用 Git Large File Storage（Git LFS），而不是普通 Git 提交。只有在地图很小、许可证明确、并且希望 clone 后离线可运行时，才考虑直接提交 `.pcd`。

English: If you really want to publish the maps together with the repository, use Git Large File Storage (Git LFS) instead of normal Git commits. Directly committing `.pcd` files only makes sense when the maps are small, the license is clear, and offline reproducibility after clone is required.

## Paper And Sources / 论文与来源

- Paper / 论文：IEEE Robotics and Automation Letters, 10(2):1736-1743, 2025
- DOI：<https://doi.org/10.1109/LRA.2024.3524912>
- IEEE Xplore：<https://ieeexplore.ieee.org/document/10819646>
- Official implementation / 官方实现：<https://github.com/url-kaist/TRG-planner>

中文：网页中的算法解释基于论文与官方开源仓库整理；图解中的节点、权重和地形数字用于建立直觉，不代表原论文实验数据。

English: The algorithm explanation is based on the paper and the official open-source repository. The nodes, weights, and terrain numbers in the diagrams are teaching examples and do not represent the original experimental data.

## Known Limits / 已知限制

中文：本仓库是课程讲解与教学复现入口，不是 TRG-Planner 官方 ROS 包，也没有包含论文作者的完整实验数据集。

English: This repository is a course and teaching reproduction entry point. It is not the official TRG-Planner ROS package and does not include the authors' full experimental datasets.

中文：最后一次网页与 Python 实验已可在本地验证；ROS/RViz 演示需要外层 ROS 工作区、系统依赖和传感器/点云数据配套，上传 GitHub 前应在目标机器上再次确认。

English: The website and Python experiment can be verified locally. The ROS/RViz demo depends on the outer ROS workspace, system dependencies, and matching sensor or point-cloud data, so it should be rechecked on the target machine before publishing.

## License / 许可证

中文：本仓库当前未声明开源许可证。上传 GitHub 前建议根据你的发布目的选择许可证；未声明许可证时，默认不授予他人复制、修改和再分发权利。

English: This repository does not currently declare an open-source license. Before publishing to GitHub, choose a license based on your release intent. Without a license, others are not granted default rights to copy, modify, or redistribute the work.
