import numpy as np

# weights (trained)
w0 = np.array([[11.9627687, 0.26016328],
               [0.44883251, 0.40066612],
               [-0.27576844, 0.34372417],
               [22.9138536, 0.39178303],
               [-0.01223977, -1.030298]])

w1 = np.array([[11.5631751, 11.87043684],
               [-0.85735419, 0.27114237]])

w2 = np.array([[1.04122165],
               [10.44637262]])

b0 = np.array([-4.21310294, -0.52664488])
b1 = np.array([-4.84067881, -4.53335139])
b2 = np.array([-7.52942418])

def relu(x):
    return np.maximum(0, x)

def predict_price(x):
    x = np.array(x)

    h1 = relu(np.dot(x, w0) + b0)
    h2 = relu(np.dot(h1, w1) + b1)
    out = np.dot(h2, w2) + b2

    return float(out)