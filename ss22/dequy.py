arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def binary_search(arr, value):
    start = 0
    end = len(arr) - 1
    
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == value:
            return mid
        elif value > arr[mid]:
            start = mid + 1
        else:
            end = mid - 1
            
    return -1

print(binary_search(arr, 7))  




def find_first_critical_recursive(logs: list[str], left: int = 0, right: int | None = None) -> int:
    if right is None:
        right = len(logs) - 1

    if left > right:
        return -1

    mid = left + (right - left) // 2

    if "[CRITICAL]" in logs[mid]:
        earlier_index = find_first_critical_recursive(logs, left, mid - 1)
        return earlier_index if earlier_index != -1 else mid
    else:
        return find_first_critical_recursive(logs, mid + 1, right)

# Chạy thử với mảng log ví dụ
sample_logs = [
    "10:00:01 [INFO] Server started",
    "10:00:05 [INFO] User login successful",
    "10:00:12 [WARN] High memory usage detected (85%)",
    "10:00:18 [INFO] Health check passed",
    "10:00:25 [CRITICAL] Database connection lost",        # Index 4
    "10:00:26 [CRITICAL] Retry database connection failed",
    "10:00:27 [CRITICAL] Service unavailable"
]

index = find_first_critical_recursive(sample_logs)
print(f"Index của log [CRITICAL] đầu tiên: {index}")  # Kết quả: 4


def binary_search(log, start=0, end=None):
    if end is None:
        end = len(log) - 1
    if start > end:
        return -1

    mid = start + (end - start) // 2

    if "[CRITICAL]" in log[mid]:
        index = binary_search(log, start, mid - 1)
        return index if index != -1 else mid
    else:
        return binary_search(log, mid + 1, end)