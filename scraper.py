import requests
from bs4 import BeautifulSoup


def get_headlines(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        headlines = soup.find_all('span', class_='titleline')

        results = []
        for h in headlines:
            text = h.get_text(strip=True)
            if text:
                results.append(text)

        return results

    except Exception as e:
        return [f"Ошибка при парсинге: {e}"]


# --- ЗАПУСК ---
target_url = "https://news.ycombinator.com/"  # Пример сайта
print(f"Собираю заголовки с {target_url}...\n")

headlines_list = get_headlines(target_url)

def save_to_file(data, filename="results.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for i, item in enumerate(data, 1):
            f.write(f"{i}. {item}\n")
    print(f"\nДанные успешно сохранены в файл: {filename}")

save_to_file(headlines_list)

for i, title in enumerate(headlines_list, 1):
    print(f"{i}. {title}")
