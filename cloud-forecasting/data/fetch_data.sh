#!/usr/bin/env bash
# Download the two Azure LLM inference traces (2024) and check they are the exact files we analysed.
# Usage: bash cloud-forecasting/data/fetch_data.sh   (files go to cloud-forecasting/data/raw/, which git ignores)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p raw
BASE=https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024
declare -A SHA=(
  [AzureLLMInferenceTrace_conv_1week.csv]=a0cc9b969a9bbf0fd811802cbf4323edd3a209ace791e3799ad4f9207f213941
  [AzureLLMInferenceTrace_code_1week.csv]=71de5c55cbc35f8f1ed0b6b7806b4cd1e9764b0058469725a6aac98023a1448f
)
for f in "${!SHA[@]}"; do
  [ -f "raw/$f" ] || curl -L --fail -o "raw/$f" "$BASE/$f"
  echo "${SHA[$f]}  raw/$f" | sha256sum -c -
done
