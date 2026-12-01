#!/usr/bin/env bash
# A watch on the machine's memory beside a long step of the Train batch (R-460: a step that fails must fail loudly).
# Round 1's second batch (46577496690) lost its machine in `prepare` after 58 minutes: a GitHub machine that runs out of memory stops answering, and
# its log is lost with it, so nothing said which part of the step ran out. This says the free memory every minute and, when under LOW_MB are left,
# names the largest processes, ends every python3 process and so fails the step with its log kept.
#   source tools/golden/memwatch.sh        at the top of a step's `run:` (the watch ends with the step)
LOW_MB=${LOW_MB:-700}
(
  n=0
  while sleep 15; do
    free_mb=$(awk '/MemAvailable/ {print int($2 / 1024)}' /proc/meminfo)
    n=$((n + 1)); [ $((n % 4)) = 0 ] && echo "[memory] $(date -u +%H:%M:%S) ${free_mb} MB free"
    if [ "$free_mb" -lt "$LOW_MB" ]; then
      echo "STOPPED (R-460): ${free_mb} MB of memory left on this machine. The largest processes (MB, seconds running, command):"
      ps -eo rss,etimes,args --sort=-rss | awk 'NR > 1 && NR < 10 {printf "  %6d %6d  %s\n", $1 / 1024, $2, substr($0, index($0, $3), 160)}'
      pkill -9 -f python
      exit 0
    fi
  done
) &
