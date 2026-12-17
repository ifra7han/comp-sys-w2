#!/bin/bash

set -eu

NUM_THREADS="${1:-1}"

case "$NUM_THREADS" in 
	1|4) ;;
	*) echo "Usage: $0 [1|4]" >&2; exit 1 ;;
esac

echo "Starting matrix multiplication experiment with ${NUM_THREADS} thread(s)."

gcc -O3 -fopenmp q3.c -o q3

RESULTS_FILE="q3_threads_${NUM_THREADS}.csv"
printf "N, Threads, Repetitions, AverageTimeSeconds, FLOPPerSecond,Checksum \n" > "$RESULTS_FILE"

for N in 128 256 512 1024 1536 2048; do
	./q3 "$N" "$NUM_THREADS" | tee -a "$RESULTS_FILE"
done
echo "Finished matrix multiplication experiement. Results saved in  ${RESULTS_FILE}."
