while true; do
  if rg -q '"K": 52' uv32_45_55.jsonl; then pkill -u box -f "run_uv2.py 1 3,2 45" ; echo "killed after K52 at $(date)"; break; fi
  if ! pgrep -u box -f "run_uv2.py 1 3,2 45" >/dev/null; then echo "run ended at $(date)"; break; fi
  sleep 5
done
