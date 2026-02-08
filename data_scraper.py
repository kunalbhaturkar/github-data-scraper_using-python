import requests

def scrape_github_user(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            print("GitHub User Data Scraped Successfully\n")
            print("Username       :", data.get("login"))
            print("Name           :", data.get("name"))
            print("Public Repos   :", data.get("public_repos"))
            print("Followers      :", data.get("followers"))
            print("Following      :", data.get("following"))
            print("Profile URL    :", data.get("html_url"))

        else:
            print("Error: User not found or API issue")

    except Exception as e:
        print("Error occurred:", e)


# -------- Main --------
if __name__ == "__main__":
    user = input("Enter GitHub username: ")
    scrape_github_user(user)