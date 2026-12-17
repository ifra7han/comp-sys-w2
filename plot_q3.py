import csv
import matplotlib.pyplot as plt

#Read the results from both experiments
def read_results(filename):
        results = {}
        with open(filename, "r") as file:
                reader = csv.DictReader(file, skipinitialspace=True)
                for row in reader:
                        n = int(row["N"])
                        results[n] = {
                                "time": float(row["AverageTimeSeconds"]),
                                "flops": float(row["FLOPPerSecond"])
                        }
                return results

one_thread = read_results("q3_threads_1.csv")
four_threads = read_results("q3_threads_4.csv")

sizes= sorted(one_thread.keys())
#Graph 1: Execution time
plt.figure(figsize=(9, 5))
plt.plot(sizes, [four_threads[n]["time"] for n in sizes],
    marker="o", label="4 Threads")
plt.plot(sizes, [four_threads[n]["time"] for n in sizes],
    marker="o", label="4 Threads")

plt.xlabel("Matrix Size (N)")
plt.ylabel("Average Excecution Time (seconds)")
plt.title("Matrix Multiplication: Execution Time")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("q3_execution_time.png", dpi=300)
plt.close()

# Graph 2: FLOP/s
plt.figure(figsize=(9, 5))
plt.plot(sizes, [one_thread[n]["flops"] for n in sizes],
        marker="o", label="1 Thread")

plt.xlabel("Matrix Size (N)")
plt.ylabel("Performance (FLOP/s)")
plt.title("Matrix Multiplication: Floating-Point Performance")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("q3_flops_per_second.png", dpi=300)
plt.close()

print("Both graphs created successfully!")
