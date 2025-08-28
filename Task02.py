from multiprocessing import Pool, cpu_count
import time
def square(x):
    return x * x
def main():
    n = 10_000_000              
    data = list(range(n))      
    workers = max(1, cpu_count() - 1) 
    chunk_size = 1000                 
    print(f"List size: {n}, workers: {workers}, chunk_size: {chunk_size}")
    start = time.perf_counter()
    with Pool(processes=workers) as p:
        result = p.map(square, data, chunksize=chunk_size)
    end = time.perf_counter()
    print(f"Pool.map time: {end - start:.3f} seconds")
    print("Sample results:", result[:5], result[-5:])
if __name__ == "__main__":
    main()