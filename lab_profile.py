
import time, math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ns = [1, 10, 100, 1000, 10000, 100000, 1000000]
TIMEOUT = 10.0

def exercise1_run(n):
    counter = 0
    i_start = n // 2
    start = time.perf_counter()
    for i in range(i_start, n+1):
        j = 1
        while j + n//2 <= n:
            k = 1
            while k <= n:
                counter += 1
                k *= 2
            j += 1
        if time.perf_counter() - start > TIMEOUT:
            raise TimeoutError("timeout")
    elapsed = time.perf_counter() - start
    return elapsed, counter

def exercise2_run(n):
    if n <= 1:
        return 0.0, 0
    start = time.perf_counter()
    counter = 0
    for i in range(1, n+1):
        for j in range(1, n+1):
            counter += 1
            break
        if time.perf_counter() - start > TIMEOUT:
            raise TimeoutError("timeout")
    elapsed = time.perf_counter() - start
    return elapsed, counter

def exercise3_run(n):
    start = time.perf_counter()
    counter = 0
    for i in range(1, (n//3) + 1):
        j = 1
        while j <= n:
            counter += 1
            j += 4
        if time.perf_counter() - start > TIMEOUT:
            raise TimeoutError("timeout")
    elapsed = time.perf_counter() - start
    return elapsed, counter

def profile_and_estimate(run_func, ns, label):
    results = []
    measured_ns = []
    measured_times = []
    for n in ns:
        try:
            t, cnt = run_func(n)
            results.append({"n": n, "time_s": t, "counter": cnt, "measured": True})
            measured_ns.append(n)
            measured_times.append(t if t>0 else 1e-12)
        except TimeoutError:
            results.append({"n": n, "time_s": None, "counter": None, "measured": False})
        except Exception as e:
            results.append({"n": n, "time_s": None, "counter": None, "measured": False, "error": str(e)})
    if len(measured_ns) >= 2:
        log_n = np.log10(np.array(measured_ns))
        log_t = np.log10(np.array(measured_times))
        b, log_a = np.polyfit(log_n, log_t, 1)
        a = 10**log_a
        for row in results:
            if row["time_s"] is None:
                n = row["n"]
                est = a * (n ** b)
                row["time_s"] = float(est)
                row["counter"] = None
                row["measured"] = False
    df = pd.DataFrame(results)
    df['time_ms'] = df['time_s'] * 1000.0
    df['note'] = df['measured'].apply(lambda x: 'measured' if x else 'estimated')
    plt.figure(figsize=(7,4))
    plt.title(f"Tamaño input vs Tiempo - {label}")
    plt.xlabel("n (input size)")
    plt.ylabel("Tiempo (s)")
    plt.xscale('log')
    plt.yscale('log')
    plt.plot(df['n'], df['time_s'], marker='o')
    plt.grid(True, which="both", ls="--", linewidth=0.5)
    plot_filename = f"{label.replace(' ', '_')}_time_plot.png"
    plt.savefig(plot_filename, bbox_inches='tight')
    plt.close()
    return df, plot_filename

df1, plot1 = profile_and_estimate(exercise1_run, ns, "Ejercicio 1 (O(n^2 log n))")
df2, plot2 = profile_and_estimate(exercise2_run, ns, "Ejercicio 2 (O(n))")
df3, plot3 = profile_and_estimate(exercise3_run, ns, "Ejercicio 3 (O(n^2))")
df1.to_csv("ejercicio1_results.csv", index=False)
df2.to_csv("ejercicio2_results.csv", index=False)
df3.to_csv("ejercicio3_results.csv", index=False)

