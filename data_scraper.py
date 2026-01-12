import csv
import requests
from bs4 import BeautifulSoup

res = requests.get("https://guardian.ng/category/news/")

csv_data = []

if res.status_code == 200:
    soup = BeautifulSoup(res.content, "html.parser" )
    top_headlines = soup.find_all("h1", class_="post-title")

    for item in top_headlines:

        headline = item.find("a")

        # append the headline title and link to csv_data
        csv_data.append([headline.text, headline['href']])

    with open('web_data.csv', 'w', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Link"])
        writer.writerows(csv_data)

    print("Data has been extracted")