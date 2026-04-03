import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def canciones(ctx, *, cancion: str):
    lista_canciones = {
        "cumpleaños feliz, te deseamos a ti": "🎂 ¡La canción es **Cumpleaños Feliz**!",
        "despacito, quiero respirar tu cuello despacito": "🎵 ¡La canción es **Despacito** de Luis Fonsi!",
        "la bamba, la bamba": "🎸 ¡La canción es **La Bamba**!",
        "no basta ser el tierno detallista": "la cancion es el embustero",
        "llorar por que quien se murio": "la cancion es se acabo",
        "ay biene de frente la pantera mambo": "la cancion es la pantera mambo",
        "su mini mini a mi me ibnotiso": "la cancion el la villa",
        "y pa que les duela yo sigo cantando": "la cancion es **MLP** de Yeison Jimenez",
        "jagger": "la cancion es moves like jagger",
        "esa nena cuando baila me vuelve loco": "la cancion es hola",
        "quiero que me digas q me quieres y que me vas a extraniar": "la cancion es acurrucar",
        "curame transormame en un loco poco a poco": "la cancion es AMARRAME",
        "como fue que me dejaste de amar,yo aun podia soportar tu tanta falata de querer": "la cancion es TU FALTA DE QUERER",
        
    }
    cancion_lower = cancion.lower().strip()
    for letra, respuesta in lista_canciones.items():
        if cancion_lower in letra.lower():
            await ctx.send(respuesta)
            return
    await ctx.send("❌ No reconozco esa canción, ¡intenta con otro fragmento!")

bot.run("")
