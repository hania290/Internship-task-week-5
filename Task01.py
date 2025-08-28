import threading
import requests
import time
urls = [
    "https://www.example.com",
    "https://httpbin.org/html",
    "https://httpbin.org/uuid",
    "https://httpbin.org/ip",
    "https://httpbin.org/user-agent"
]
def download_file(url, index):
    """Download a single URL and save to file"""
    response = requests.get(url)
    filename = f"file_{index}.html"
    with open(filename, "wb") as f:
        f.write(response.content)
    print(f"Downloaded {url} -> {filename}")
def main():
    threads = []
    start_time = time.time()
    for i, url in enumerate(urls):
        t = threading.Thread(target=download_file, args=(url, i))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    end_time = time.time()
    print(f"\nTotal time taken: {end_time - start_time:.2f} seconds")
if __name__ == "__main__":
    main()
