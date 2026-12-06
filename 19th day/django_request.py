import requests


def main():
    url = 'https://api.github.com/users/ayush'
    try:
        response = requests.get(url, timeout=10)
        print(response.status_code)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        print(f'Request failed: {exc}')
        return

    print(data)
    print(type(data))


if __name__ == '__main__':
    main()
