import discord
import bot
import os

@bot.command()
async def mostrar(ctx):
    """Lista los nombres de los archivos en la carpeta 'perros'."""
    imagenes = os.listdir('perros')
    if imagenes:
        await ctx.send("Las imágenes disponibles son:\n" + "\n".join(imagenes))
    else:
        await ctx.send("No hay imágenes disponibles en la carpeta 'imagenes'.")
@bot.command()
async def enviar(ctx, nombre_imagen: str):
    """Envía la imagen especificada por el usuario."""
    imagenes = os.listdir('perros')
    if nombre_imagen in imagenes:
        with open(f'perros/{nombre_imagen}', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)
    else:
        await ctx.send(f"No se encontró la imagen '{nombre_imagen}'. Asegúrate de que el nombre sea correcto.")@bot.command()
async def mostrar(ctx):
    """Lista los nombres de los archivos en la carpeta 'perros'."""
    imagenes = os.listdir('perros')
    if imagenes:
        await ctx.send("Las imágenes disponibles son:\n" + "\n".join(imagenes))
    else:
        await ctx.send("No hay imágenes disponibles en la carpeta 'imagenes'.")
@bot.command()
async def enviar(ctx, nombre_imagen: str):
    """Envía la imagen especificada por el usuario."""
    imagenes = os.listdir('perros')
    if nombre_imagen in imagenes:
        with open(f'perros/{nombre_imagen}', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)
    else:
        await ctx.send(f"No se encontró la imagen '{nombre_imagen}'. Asegúrate de que el nombre sea correcto.")
@bot.command()
async def mostrar(ctx):
    """Lista los nombres de los archivos en la carpeta 'perros'."""
    imagenes = os.listdir('perros')
    if imagenes:
        await ctx.send("Las imágenes disponibles son:\n" + "\n".join(imagenes))
    else:
        await ctx.send("No hay imágenes disponibles en la carpeta 'imagenes'.")
@bot.command()
async def enviar(ctx, nombre_imagen: str):
    """Envía la imagen especificada por el usuario."""
    imagenes = os.listdir('perros')
    if nombre_imagen in imagenes:
        with open(f'perros/{nombre_imagen}', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)
    else:
        await ctx.send(f"No se encontró la imagen '{nombre_imagen}'. Asegúrate de que el nombre sea correcto.")
      client.run("")
