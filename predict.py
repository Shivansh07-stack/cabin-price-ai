from model import predict_price

# example input
cabin = [74, 5, 10, 2, 100]

price = predict_price(cabin)

print("Predicted price: €%.2f" % price)