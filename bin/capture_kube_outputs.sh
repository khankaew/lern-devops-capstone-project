#!/usr/bin/env bash
# Run in Cloud IDE / OpenShift lab after build and deploy (Tasks 30-32).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "Writing kube-images from: docker images"
docker images > kube-images

echo "Writing kube-deploy-accounts"
{
  echo "=== oc get deployment accounts ==="
  oc get deployment accounts
  echo
  echo "=== oc get pods -l app=accounts ==="
  oc get pods -l app=accounts
  echo
  echo "=== oc get replicaset -l app=accounts ==="
  oc get replicaset -l app=accounts
  echo
  echo "=== oc get service accounts ==="
  oc get service accounts
} > kube-deploy-accounts

echo "After tkn pipeline start ... --showlog, save full log to pipelinerun.txt"
echo "After Actions success, copy log to ci-workflow-done"
echo "Open http://localhost:8080/ in browser; save JSON to kube-app-output"