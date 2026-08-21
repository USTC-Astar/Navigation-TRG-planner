#!/usr/bin/env bash

set -euo pipefail

TASK_WS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TASK_MAP="${1:-mountain}"
TASK_AUTO_DEMO="${2:-true}"

if [[ ! -f "${TASK_WS_DIR}/devel/setup.bash" ]]; then
  printf '尚未构建工作区，请先运行：%s/scripts/build.sh\n' "${TASK_WS_DIR}" >&2
  exit 1
fi

source /opt/ros/noetic/setup.bash
source "${TASK_WS_DIR}/devel/setup.bash"

exec roslaunch trg_planner_ros trg_planner_demo.launch \
  map:="${TASK_MAP}" \
  auto_demo:="${TASK_AUTO_DEMO}" \
  rviz:=true

