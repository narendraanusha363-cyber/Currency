RATE = 98.0

def inr_to_usd(inr):
    return inr / RATE

if __name__ == "__main__":
    amount = float(input("Enter amount in INR: "))
    print("Amount in USD:", round(inr_to_usd(amount), 2))
