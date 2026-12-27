# Maç Tahmini

Süper Lig 2023-24 maçlarının sonucunu tahmin eden ve tahminleri gerçek sonuçlarla yan yana gösteren Django sitesi. Okul projesi olarak geliştirildi.

## Nasıl çalışıyor?

1. `predict.py`, maçları [football-data.org](https://www.football-data.org) üzerinden çeker.
2. İlk 10 haftayla bir rastgele orman (random forest) modeli eğitir. Girdi olarak iki takımın o maçta gördüğü kart sayılarını kullanır.
3. 11-38. haftaların tahminlerini `matches_data.json` dosyasına yazar. Site bu dosyayı gösterir.

Model 280 maçın 113'ünü doğru bildi (%40). Her maça "ev sahibi kazanır" demek %45 verirdi. Kart sayıları da ancak maç oynandıktan sonra belli olduğu için bu sürüm gerçek bir maç öncesi tahmin değil, bir denemedir.

## Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Site http://127.0.0.1:8000 adresinde açılır. Tahminler repoda hazır geldiği için API anahtarı gerekmez.

Tahminleri yeniden üretmek için football-data.org'dan aldığın anahtarla:

```bash
FOOTBALL_DATA_API_KEY=anahtarin python predict.py
```

## Klasörler

| Yol | İçerik |
| --- | --- |
| `predict.py` | Veri çekme, model ve tahmin |
| `pages/` | Ana sayfa ve iletişim |
| `user/` | Üyelik ve giriş |
| `templates/`, `static/` | Arayüz |

## Ekip

[Batuhan Bilgili](https://github.com/BatuhanBilgili), [mehmeteksii](https://github.com/mehmeteksii), [Korhan Ergün Tunçelli](https://github.com/korhnergun)
