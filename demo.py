import numpy as np

array = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
ndarray = np.array(array)

print(f"list ban dau la: {array}")

# tao mang co cac phan tu toan 0
print(f"Mang co cac phan tu toan 0 {np.zeros((3, 3))}")

# tao mang co cac phan tu toan 1
print(f"Mang co cac phan tu toan 1 {np.ones((3, 3))}")

# so chieu cua mang
print(f"so chieu: {np.ndim(ndarray)}")

# kich thuoc tung chieu
print(f"kich thuoc cua chieu: {np.shape(ndarray)}")

# dem so luong phan tu
print(f"so luong phan tu: {np.size(ndarray)}")

# chuyen doi kieu du lieu
convertType = ndarray.astype(float)
print(f"mang sau khi chuyen doi: {convertType}")

# kieu du lieu
print(f"kieu du lieu: {ndarray.dtype}")
