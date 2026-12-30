# ♻️ Geri Dönüşüm ve El İşi Discord Botu

Kullanıcılara geri dönüşüm, atık türleri, geri dönüşüm istisnaları ve el işi (ileri dönüşüm) fikirleri sunan basit bir Discord botu.

## ✨ Özellikler

- **`$elisi`**: Plastik ve geri dönüştürülebilir malzemelerle yapılabilecek rastgele bir el işi fikri önerir.
- **`$bilgi <tur>`**: Belirtilen malzeme türü hakkında bilgi verir. Desteklenen türler:
  - `plastik`
  - `cam`
  - `kagit` / `kağıt`
  - `metal`
  - `pil`
- **`$istisna`**: Geri dönüşümde dikkat edilmesi gereken istisnaları (plastik poşetler, kaplamalı kartonlar, boyalı camlar, elektronik atıklar) listeler.
- **`$yardim`**: Botun komutlarını ve kullanım şekillerini gösterir.

## 📋 Gereksinimler

- Python 3.8 veya üzeri
- `discord.py` kütüphanesi
- Bir Discord Bot Token'ı (Discord Developer Portal üzerinden alınabilir)

## 🚀 Kurulum

1. **Gerekli kütüphaneyi yükleyin:**
   ```bash
   pip install discord.py
   ```

2. **Bot izinlerini (Intents) ayarlayın:**
   - [Discord Developer Portal](https://discord.com/developers/applications) üzerinden botunuzu açın.
   - **Bot** sekmesine gidin ve **Message Content Intent** seçeneğini aktif edin.

3. **Token'ı ekleyin:**
   - `main.py` dosyasının en altındaki `'YOUR_BOT_TOKEN_HERE'` kısmını kendi bot token'ınızla değiştirin:
     ```python
     bot.run('SENIN_BOT_TOKENIN')
     ```

4. **Botu çalıştırın:**
   ```bash
   python main.py
   ```

## 💬 Kullanım Örnekleri

```text
$yardim
$elisi
$bilgi plastik
$bilgi kağıt
$istisna
```

> **Not:** Komut öneki varsayılan olarak `$` olarak ayarlanmıştır. Değiştirmek için `main.py` dosyasındaki `command_prefix='$'` kısmını düzenleyebilirsiniz.