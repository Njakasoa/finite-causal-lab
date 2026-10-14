#!/bin/bash
# Offline build of the v0.2 sources with the pinned Tectonic 0.17.0 and the cached bundle used for the v0.1 recompilation check.
set -u
REPO=/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab
OUT=$REPO/experiments/lab_review_v0_2_20261014/build
CACHE=$REPO/experiments/independent_review_opus_20261014/integrity/recompile
export XDG_CACHE_HOME=$CACHE/tex_cache XDG_CONFIG_HOME=$CACHE/config TECTONIC_CACHE_DIR=$CACHE/tex_cache/tectonic
for k in main supplement; do
  cp $REPO/manuscripts/lab_review/${k}_v0_2.tex $OUT/$k/
  start=$(date +%s)
  ( cd $OUT/$k && timeout 540 /tmp/finite-causal-tex-wsl/tectonic --untrusted --only-cached --keep-logs --outdir $OUT/$k $OUT/$k/${k}_v0_2.tex > $OUT/$k/console.log 2>&1 )
  echo "$k rc=$? seconds=$(($(date +%s)-start))" | tee -a $OUT/status.txt
done
