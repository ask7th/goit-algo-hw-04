import random

def generate_data(n):
    return {
        "random": [random.randint(0, 10000) for _ in range(n)], # random data
        "sorted": list(range(n)),   # sorted data
        "reversed": list(range(n, 0, -1)),  # reverse sort data
        "almost_sorted": list(range(n))[:-10] + list(range(10)) # almost sorted data
    }