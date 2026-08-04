import discord
import pyttsx3
from discord.ext import commands
from voz import vocaloid
import requests
import random
from bs4 import BeautifulSoup
import requests


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

engine = pyttsx3.init()

#==========================================
# Diccionario de preguntas
#==========================================

preguntas = {
    1: {
        "pregunta": "¿Sabe qué es la contaminación ambiental?",
        "opciones": {
            "A": "Recoger la basura",
            "B": "Deterioro del ambiente",
            "C": "Tirar basura",
            "D": "Limpiar"
        },
        "correcta": "B"
    },
    2: {
        "pregunta": "¿Para usted qué es el medio ambiente?",
        "opciones": {
            "A": "La naturaleza",
            "B": "La capa de ozono",
            "C": "La atmósfera",
            "D": "El universo"
        },
        "correcta": "A"
    },
    3: {
        "pregunta": "¿Sabe qué es reciclar?",
        "opciones": {
            "A": "Separar los desechos",
            "B": "Volver a utilizar",
            "C": "Guardar",
            "D": "Botar lo que no sirve"
        },
        "correcta": "B"
    },
    4: {
        "pregunta": "Si ve basura en la calle, ¿sería capaz de recogerla y depositarla en un cesto?",
        "opciones": {
            "A": "Sí",
            "B": "No",
            "C": "Tal vez",
            "D": "Me da pena"
        },
        "correcta": "A"
    },
    5: {
        "pregunta": "¿Cuál cree que es el problema que genera el mal tratamiento de basura?",
        "opciones": {
            "A": "El empleo de métodos incorrectos",
            "B": "El cartoneo y vandalismo",
            "C": "La mala organización y disposición relacionada al tratamiento de basura",
            "D": "Falta de educación"
        },
        "correcta": "C"
    },
    6: {
        "pregunta": "¿Considera a la contaminación auditiva como un problema?",
        "opciones": {
            "A": "Grave",
            "B": "No me afecta",
            "C": "Normal",
            "D": "Demasiado grave"
        },
        "correcta": "D"
    },
    7: {
        "pregunta": "¿Qué problema ambiental considera que es el más dañino?",
        "opciones": {
            "A": "El agotamiento del agua",
            "B": "La contaminación del aire",
            "C": "La deforestación",
            "D": "El deterioro de la capa de ozono"
        },
        "correcta": "B"
    },
    8: {
        "pregunta": "¿Qué cree usted que contamina más al ambiente?",
        "opciones": {
            "A": "Las industrias",
            "B": "Los automóviles",
            "C": "Derrames de petróleo",
            "D": "La caza indiscriminada"
        },
        "correcta": "A"
    },
    9: {
        "pregunta": "¿Cuál es la mejor manera de prevenir el calentamiento global?",
        "opciones": {
            "A": "Conservando el agua",
            "B": "Evitando el uso de aerosoles",
            "C": "Ahorro de combustible",
            "D": "Todas las anteriores"
        },
        "correcta": "D"
    }
}

#==========================================
#Función para anunciar el texto en voz alta
#==========================================

def speak(text):
    vocaloid(text)

def get_weather(city: str) -> str:
    base_url = f"https://wttr.in/{city}?format=%C+%t+&lang=es"
    response = requests.get(base_url)
    if response.status_code == 200:
        return response.text.strip()
    else:
        return "No se pudo obtener el pronóstico del tiempo. Por favor, verifica la ciudad e inténtalo de nuevo."

@bot.command()
async def start(ctx):
    await ctx.send("Hola! Soy un bot que anuncia el pronóstico del tiempo y te hará pegruntas sobre maneras para cuidar el medio ambiente.")

@bot.command()
async def weather(ctx, *, city: str):
    weather_info = f"Pronóstico del tiempo para {city} es: {get_weather(city)}"
    await ctx.send(weather_info)
    speak(weather_info)


@bot.command()
async def pregunta(ctx):
    #===========================================
    # Elegir pregunta aleatoria
    #===========================================

    p = random.choice(list(preguntas.values()))

    mensaje = f"**{p['pregunta']}**\n\n"
    # Agregar las opciones de respuesta al mensaje
    for letra, opcion in p["opciones"].items():
        mensaje += f"**{letra}.** {opcion}\n"

    mensaje += "\nEscribe **A**, **B**, **C** o **D**."

    await ctx.send(mensaje)
    #============================================
    # Función para verificar la respuesta del usuario
    #============================================

    def check(m):
        return (
            m.author == ctx.author
            and m.channel == ctx.channel
            and m.content.upper() in ["A", "B", "C", "D"]
        )

    try:
        respuesta = await bot.wait_for("message", timeout=30.0, check=check)
        #============================================
        # Verificar la respuesta
        #============================================
        if respuesta.content.upper() == p["correcta"]:
            await ctx.send("🎉 ¡Ganaste! Respuesta correcta.")
        else:
            #============================================
            # Respuesta incorrecta
            #============================================
            await ctx.send(
                f"❌ Te equivocaste.\nLa respuesta correcta era **{p['correcta']}**."
            )

    except:
        #=========================================
        # Timeout
        #=========================================
        await ctx.send("⏰ Se acabó el tiempo.")


bot.run("token here")