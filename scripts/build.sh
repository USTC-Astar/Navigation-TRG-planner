#!/usr/bin/env bash

set -euo pipefail

TASK_WS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TASK_CORE_SOURCE="${TASK_WS_DIR}/src/TRG-planner/cpp/trg_planner"
TASK_CORE_BUILD="${TASK_WS_DIR}/build/trg_planner_core"
TASK_LOCAL_PREFIX="${TASK_WS_DIR}/local"

source /opt/ros/noetic/setup.bash

# 官方 ROS 管线通过 find_package(trg_planner) 查找核心库。这里安装到工作区内的
# local/，避免需要 sudo，也避免污染系统级 /usr/local。
cmake \
  -S "${TASK_CORE_SOURCE}" \
  -B "${TASK_CORE_BUILD}" \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX="${TASK_LOCAL_PREFIX}"
cmake --build "${TASK_CORE_BUILD}" --parallel "$(nproc)"
cmake --install "${TASK_CORE_BUILD}"

cd "${TASK_WS_DIR}"
catkin_make \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_PREFIX_PATH="${TASK_LOCAL_PREFIX};/opt/ros/noetic"

printf '\n构建完成。运行 RViz 演示：\n  cd %s && ./scripts/run_demo.sh\n' "${TASK_WS_DIR}"

