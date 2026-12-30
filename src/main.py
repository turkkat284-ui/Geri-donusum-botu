import random
import discord
from discord.ext import commands


# =====================================
# ===== DEGISKENLER & FONKSIONLAR =====
# =====================================

# Varsayılan intent (olay izni) nesnesini oluşturur
intents = discord.Intents.default()
# Mesaj içeriklerini okuyabilmek için ayrıcalıklı intent'i açar
intents.message_content = True

# '$' öneki ve tanımlanan izinlerle bot örneğini oluşturur
bot = commands.Bot(command_prefix='$', intents=intents)

el_isi_fikirleri = [
    "🥤 Plastik şişelerden saksı yapabilirsin!",
    "🖍️ Plastik kapaklarla renkli mozaik tablolar oluşturabilirsin!",
    "🌸 Plastik şişelerden dekoratif çiçekler yapabilirsin!",
    "🐦 Plastik şişelerden kuş yemliği tasarlayabilirsin!",
    "✏️ Plastik şişelerin alt kısımlarından kalemlik yapabilirsin!",
    "💡 Plastik ambalajları kullanarak dekoratif süsler hazırlayabilirsin!"
]


# =====================================
# ============== KOMUTLAR =============
# =====================================


@bot.event()
async def on_ready():
    print(f'Bot {bot.user} olarak giriş yaptı!')
    

@bot.command()
async def elisi(ctx):
    await ctx.send("rastgele el işi fikri:", random.choice(el_isi_fikirleri))


@bot.command()
async def bilgi(ctx, tur: str):
    tur = tur.lower()

    if tur == "plastik":
        await ctx.send("Plastik, sentetik veya yarı sentetik organik polimerlerden oluşan bir malzemedir. Genellikle hafif, dayanıklı ve ucuzdur. Plastik, çeşitli şekillerde üretilebilir ve birçok farklı kullanım alanına sahiptir, ama çevre üzerinde olumsuz etkileri de vardır çünkü doğada (neredeyse) çözünmez.")
    elif tur == "cam":
        await ctx.send("Cam, genellikle kumdan üretilen sert ve kırılgan bir malzemedir. Geri dönüştürüldüğünde kalitesini kaybetmez ve sonsuz kez tekrar kullanılabilir.")
    elif tur == "kagit" or tur == "kağıt":
        await ctx.send("Kâğıt, ağaç liflerinden (selüloz) yapılır. Kuru ve temiz olduğu sürece kolayca geri dönüştürülür, böylece ağaçların kesilmesi azalır.")
    elif tur == "metal":
        await ctx.send("Metal kutular (örneğin alüminyum veya teneke) geri dönüştürüldüğünde yeni maden çıkarmaya göre çok daha az enerji harcanır.")
    elif tur == "pil":
        await ctx.send("Piller normal çöpe atılmamalıdır. İçindeki zararlı kimyasallar toprağa ve suya karışabilir; bu yüzden atık pil kutularına bırakılmalıdır.")
    else:
        await ctx.send("Bu türü henüz bilmiyorum. Şunları deneyebilirsin: plastik, cam, kağıt, metal, pil.")
        
@bot.command()
async def istisna(ctx):
    await ctx.send("Simdi istisnalara bakalim...")
    
    await ctx.send("1. Plastik poşetler: Plastik poşetler geri dönüştürülebilir, ancak çoğu zaman geri dönüşüm tesislerinde işlenmezler. Bu nedenle, plastik poşetleri tekrar kullanmak veya biyolojik olarak parçalanabilen alternatifleri tercih etmek daha iyidir.")
    await ctx.send("2. Karton kutular: Karton kutular genellikle geri dönüştürülebilir, ancak bazı karton kutuların iç yüzeyinde plastik kaplama veya mumlu kaplama bulunabilir. Bu tür kutular geri dönüştürülemez ve atık olarak değerlendirilmelidir.")
    await ctx.send("3. Cam şişeler: Cam şişeler genellikle geri dönüştürülebilir, ancak bazı cam şişelerin iç yüzeyinde boya veya etiket bulunabilir. Bu tür şişeler geri dönüştürülemez ve atık olarak değerlendirilmelidir.")
    await ctx.send("4. Elektronik atıklar: Elektronik cihazlar (telefonlar, bilgisayarlar, televizyonlar vb.) geri dönüştürülebilir, ancak bu cihazların içindeki bazı bileşenler tehlikeli olabilir. Bu nedenle, elektronik atıkları özel geri dönüşüm merkezlerine götürmek önemlidir.")
    
    
@bot.command()
async def yardim(ctx):
    await ctx.send("Merhaba! Ben geri dönüşüm ve el işi fikirleri konusunda sana yardımcı olabilirim. İşte bazı komutlarım:")
    await ctx.send("1. `$elisi`: Rastgele bir el işi fikri verir.")
    await ctx.send("2. `$bilgi <tur>`: Belirli bir malzeme türü hakkında bilgi verir. Örnek: `$bilgi plastik`")
    await ctx.send("3. `$istisna`: Geri dönüşümde dikkat edilmesi gereken istisnaları listeler.")
    

    
bot.run('YOUR_BOT_TOKEN_HERE')  # Bot token