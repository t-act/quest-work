import os
import numpy as np
import matplotlib.pyplot as plt

class DataLoader:
    def __init__(self, data_dir="data"):
        import os
        self.data_dir = os.path.join(os.getcwd(), data_dir)

    def load(self, filename):
        import numpy as np
        file_path = f"{self.data_dir}/{filename}"
        with open(file_path, encoding='utf-8') as f:
            data = np.loadtxt(f, delimiter=",", skiprows=1, usecols=[0, 1, 2, 3, 4, 5, 6])
        return data

    def auto_trim(self, x, y):
        n = min(len(x[:, 0]), len(y[:, 0]))
        return x[:n], y[:n]

    def load_pair(self, file_a, file_b):
        data1 = self.load(file_a)
        data2 = self.load(file_b)
        return self.auto_trim(data1, data2)