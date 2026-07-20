from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

def fetch_rates():
    url = "https://ye-rial.com"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            tables = soup.find_all('table')
            
            data = {"sanaa": {}, "aden": {}}
            
            # قراءة جدول صنعاء (الجدول الأول)
            if len(tables) >= 1:
                rows = tables[0].find_all('tr')
                for row in rows[1:]:
                    cols = [ele.text.strip() for ele in row.find_all('td')]
                    if len(cols) >= 3:
                        currency = "USD" if "أمريكي" in cols[0] else "SAR"
                        data["sanaa"][currency] = {"buy": cols[1], "sell": cols[2]}
                        
            # قراءة جدول عدن (الجدول الثاني)
            if len(tables) >= 2:
                rows = tables[1].find_all('tr')
                for row in rows[1:]:
                    cols = [ele.text.strip() for ele in row.find_all('td')]
                    if len(cols) >= 3:
                        currency = "USD" if "أمريكي" in cols[0] else "SAR"
                        data["aden"][currency] = {"buy": cols[1], "sell": cols[2]}
                        
            return data
    except Exception as e:
        return {"error": str(e)}
    
    return {"error": "Failed to fetch data"}

@app.route('/rates', methods=['GET'])
def get_rates():
    rates = fetch_rates()
    return jsonify(rates)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)