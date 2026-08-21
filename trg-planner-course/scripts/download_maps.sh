#!/usr/bin/env bash
set -euo pipefail

# 用显式输出目录，避免像某些上游脚本那样依赖“从哪个目录执行”。
# 默认下载到本课程仓库的 data/prebuilt_maps/，也可以传入 ROS 包的 prebuilt_maps 目录。
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
OUT_DIR="${1:-${REPO_ROOT}/data/prebuilt_maps}"
ZIP_PATH="${OUT_DIR}/prebuilt_map_data.zip"
MAP_URL="https://urserver.kaist.ac.kr/publicdata/TRG-planner/prebuilt_map_data.zip"

mkdir -p "${OUT_DIR}"

if command -v curl >/dev/null 2>&1; then
  curl -L --fail --continue-at - "${MAP_URL}" --output "${ZIP_PATH}"
elif command -v wget >/dev/null 2>&1; then
  wget -c "${MAP_URL}" -O "${ZIP_PATH}"
else
  echo "Error: curl or wget is required." >&2
  exit 1
fi

unzip -o "${ZIP_PATH}" -d "${OUT_DIR}"
rm "${ZIP_PATH}"

echo "Maps are ready in: ${OUT_DIR}"
