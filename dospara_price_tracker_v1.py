import requests
from bs4 import BeautifulSoup
import time

# 価格を追いたいURLを入力
input_url = 'https://www.dospara.co.jp/TC143/MC11764-SN3236.html'


# 入力したURLをトラッキングする
def price_tracking():
    target_page = requests.get(input_url)
    soup = BeautifulSoup(target_page.content, 'html.parser')
    # print(soup)

    # classを指定して商品名を取得
    title = soup.find('h3', attrs={'class': 'p-product-show-detail__h3'}).get_text()
    print(title)

    # classを指定して価格を取得
    price = soup.find('p', attrs={'class': 'product_price'}).get_text()
    converted_price = int(price.replace(',', '').replace('円', ''))
    print(converted_price)

    if (converted_price < 110000):
        send_line_notify(converted_price)


# LINE Notify API を用いてLINEへ通知する
def send_line_notify(price):
    print('lineに通知しました')
    line_notify_token = 'LINE_TOKEN'
    line_notify_api = 'https://notify-api.line.me/api/notify'
    headers = {"Authorization": f"Bearer {line_notify_token}"}
    data = {"message": f"価格チェック {price}, {input_url}"}
    requests.post(line_notify_api, headers=headers, data=data)


# プログラム停止まで実行する
while (True):
    price_tracking()

    # 1日1回通知する
    time.sleep(60*60*24)
