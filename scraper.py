import requests
from bs4 import BeautifulSoup
from datetime import datetime

def get_trabzon_menu():
    url = "https://kykyemek.com/Menu/TodayMenu"
    
    cookies = {
        'SelectedCity': 'Trabzon'
    }
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    # Format today's date to match site format
    bugun = datetime.now()
    aylar = {
        1: "Ocak", 2: "Şubat", 3: "Mart", 4: "Nisan", 5: "Mayıs", 6: "Haziran",
        7: "Temmuz", 8: "Ağustos", 9: "Eylül", 10: "Ekim", 11: "Kasım", 12: "Aralık"
    }
    beklenen_tarih_metni = f"{bugun.day} {aylar[bugun.month]} {bugun.year}"

    try:
        print("⏳ Trabzon KYK menüsü çekiliyor...\n")
        # Fetch page and verify status
        response = requests.get(url, cookies=cookies, headers=headers)
        response.raise_for_status()
        
        # Extract meal cards from HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        yemek_kartlari = soup.find_all('div', class_='cardStyle')
        
        # Check if meal data exists
        if not yemek_kartlari:
            print("❌ Sayfada yemek verisi bulunamadı.")
            return

        for idx, kart in enumerate(yemek_kartlari):
            ogun_adi = "Kahvaltı" if idx == 0 else "Akşam Yemeği"
            
            tarih_etiketi = kart.find('p', class_='date')
            tarih = tarih_etiketi.text.strip() if tarih_etiketi else "Tarih Yok"
            
            # Verify date matches today
            if beklenen_tarih_metni not in tarih:
                print(f"⚠️ DİKKAT: Sitedeki menü tarihi ({tarih}), bugünün tarihi ({beklenen_tarih_metni}) ile eşleşmiyor!")
                print("Eski günün menüsü gösteriliyor, işlem atlanıyor...\n")
                continue

            card_body = kart.find('div', class_='card-body')
            if card_body:
                divler = card_body.find_all('div', recursive=False)
                
                yemekler = []
                if len(divler) > 0:
                    yemekler = [p.text.strip() for p in divler[0].find_all('p') if p.text.strip()]
                
                kalori = "Bilgi yok"
                if len(divler) > 1:
                    kalori_etiketi = divler[1].find('p')
                    if kalori_etiketi:
                        kalori = kalori_etiketi.text.strip()
            
            print(f"✅ 📅 {tarih} - {ogun_adi}")
            print("-" * 35)
            for yemek in yemekler:
                print(f"🍲 {yemek}")
            print("-" * 35)
            print(f"🔥 Toplam: {kalori}\n")
            
    except Exception as e:
        print(f"Hata oluştu: {e}")

if __name__ == "__main__":
    get_trabzon_menu()