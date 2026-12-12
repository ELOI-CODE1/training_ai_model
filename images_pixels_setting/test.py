from sklearn.datasets import load_digits

digits = load_digits()

x = digits.data.astype("float32") / 16.0
y = digits.target.astype("int64")

print("X shape: ",x.shape)
print("Y shape: ",y.shape)
print("Input range: ",x.min(),x.max())
print("Classes: ",sorted(set(y)))

print("First image")
print(x[0].reshape(8,8))
print("Correct label: ", y[0])