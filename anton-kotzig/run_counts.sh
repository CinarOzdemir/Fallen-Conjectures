#!/bin/bash
# usage: gcc -O3 -march=native -o dfs2.exe dfs_starter.c && ./run_counts.sh
# writes counts.log: exact number of perfect starters in Z_m (m = 21..29), each m split over K processes
# exact number of perfect starters in Z_m (missing element 0), split over K processes
K=14
for m in 21 23 25 27 29; do
  start=$(date +%s)
  for i in $(seq 0 $((K-1))); do ./dfs2.exe $m full 1e18 $K $i > cnt_${m}_$i.txt & done
  wait
  tot=0; nodes=0
  for i in $(seq 0 $((K-1))); do
    s=$(grep -o "perfect_starters=[0-9]*" cnt_${m}_$i.txt | cut -d= -f2); n=$(grep -o "nodes=[0-9]*" cnt_${m}_$i.txt | cut -d= -f2)
    tot=$((tot+s)); nodes=$((nodes+n))
  done
  echo "m=$m perfect_starters=$tot dfs_nodes=$nodes wall=$(( $(date +%s)-start ))s" >> counts.log
done
