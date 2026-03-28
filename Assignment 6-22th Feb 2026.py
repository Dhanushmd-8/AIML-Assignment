import time
import numpy as np


size = 1_000_000


py_list = list(range(size))


np_array = np.arange(size)


start = time.time()

py_result = [x * 2 for x in py_list]

end = time.time()
list_time = end - start

print("Python List Time:", list_time)

start = time.time()

np_result = np_array * 2

end = time.time()
numpy_time = end - start

print("NumPy Array Time:", numpy_time)

print("\nSpeed Difference:", list_time - numpy_time)