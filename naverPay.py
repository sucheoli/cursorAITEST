import requests
import json

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7',
    'origin': 'https://m.stock.naver.com',
    'priority': 'u=1, i',
    'referer': 'https://m.stock.naver.com/domestic/stock/000660/total',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
}

params = {
    'periodType': 'dayCandle',
}

response = requests.get('https://api.stock.naver.com/chart/domestic/item/000660', params=params, headers=headers)

# 응답 데이터를 JSON으로 변환
data = response.json()

# JSON 파일로 저장
with open('naverPay_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('데이터가 naverPay_data.json 파일로 저장되었습니다.')