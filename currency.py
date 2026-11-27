RATE = 98.0

def inr_to_usd(inr):
    return inr / RATE

def usd_to_inr(usd):
    return usd * RATE

if __name__ == "__main__":
    print("1. INR to USD")
    print("2. USD to INR")
    choice = input("Choose option (1 or 2): ")

    if choice == "1":
        inr = float(input("Enter amount in INR: "))
        print("Amount in USD:", round(inr_to_usd(inr), 2))
    elif choice == "2":
        usd = float(input("Enter amount in USD: "))
        print("Amount in INR:", round(usd_to_inr(usd), 2))
    else:
        print("Invalid choice")

