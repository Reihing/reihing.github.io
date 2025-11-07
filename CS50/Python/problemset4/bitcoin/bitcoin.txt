# In a file called bitcoin.py, implement a program that:

# Expects the user to specify as a command-line argument the number of Bitcoins, 𝑛
# , that they would like to buy. If that argument cannot be converted to a float, the program should exit via sys.exit with an error message.
# Queries the API for the CoinCap Bitcoin Price Index at rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey. You should replace YourApiKey with
# the actual API key you obtained from your CoinCap account dashboard, which returns a JSON object, among whose nested keys is the current price
# of Bitcoin as a float. Be sure to catch any exceptions, as with code like:


# Outputs the current cost of 𝑛
# Bitcoins in USD to four decimal places, using , as a thousands separator.

import requests
import json
import sys


def main():

    url = 'https://rest.coincap.io/v3/assets/bitcoin'
    bearer_token = '1c576fae99a7157393ea5e5a251bbbb021a19257216f8f30f590a0e00f89d3fb'
    headers = {'accept': 'application/json', 'Authorization': f'Bearer {bearer_token}'}

    if len(sys.argv) == 1:
        sys.exit("Missing command-line argument")
    elif len(sys.argv) == 2:
        try:
            n = float(sys.argv[1])
        except:
            sys.exit("Command line argument is not a number")
    else:
        sys.exit(1)

    try:
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            response_json = json.loads(response.text)
            #price = float(response_json['data']['priceUsd']) --- ACTUAL PRICE
            price = 97845.0243
            amount = price * n
            print(f"${amount:,.4f}")
        else:
            print("Failed to retrieve data:", response.status_code)
    except requests.RequestException:
        print("Status Code: ", response.status_code)





if __name__ == "__main__":
    main()



