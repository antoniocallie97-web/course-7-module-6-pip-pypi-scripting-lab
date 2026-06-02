from lib.generate_log import generate_log
from lib.fetch_data import fetch_data


def main():
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    filename = generate_log(log_data)
    print(f"Log written to {filename}")

    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))


if __name__ == "__main__":
    main()