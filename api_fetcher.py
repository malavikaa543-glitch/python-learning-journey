import requests

user_id = input("Enter user ID (1-10): ")

if not user_id.isdigit():
    print("Invalid input! Please enter a number.")

elif int(user_id) < 1 or int(user_id) > 10:
    print("User ID must be between 1 and 10.")

else:
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        user = response.json()

        print("\nUSER DETAILS")
        print(f"Name: {user['name']}")
        print(f"Username: {user['username']}")
        print(f"Email: {user['email']}")
        print(f"City: {user['address']['city']}")

    except requests.exceptions.RequestException as error:
        print("Something went wrong while fetching data.")
        print(error)