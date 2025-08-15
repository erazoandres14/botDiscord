import discord
from discord.ext import commands
import random 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

deberes = {
    "Lunes": [
        "Revisar apuntes de la clase anterior",
        "Resolver 3 ejercicios de funciones",
        "Actualizar repositorio en Git",
        "Leer 2 páginas de la guía de teoría",
        "Preparar dudas para la próxima clase"
    ],
    "Martes": [
        "Practicar estructuras condicionales",
        "Corregir errores del código del bot",
        "Subir una nueva versión del proyecto",
        "Participar en el foro del curso",
        "Hacer una pausa activa de 10 minutos"
    ],
    "Miercoles": [
        "Revisar commits en el historial de Git",
        "Probar el bot de un compañero",
        "Analizar código de ejemplo de funciones",
        "Tomar apuntes de buenas prácticas",
        "Resolver 2 bugs encontrados"
    ],
    "Jueves": [
        "Diseñar una función nueva para el proyecto",
        "Escribir pseudocódigo antes de programar",
        "Grabar explicación breve del código",
        "Hacer revisión cruzada con un compañero",
        "Guardar cambios y hacer push al repositorio"
    ],
    "Viernes": [
        "Hacer un mini quiz de repaso",
        "Leer documentación oficial de Python",
        "Optimizar una función que esté muy larga",
        "Refactorizar código innecesario",
        "Enviar avances al profe"
    ],
    "Sabado": [
        "Descansar activamente (caminar, dibujar, etc.)",
        "Ver un video corto de programación",
        "Revisar el README del repositorio",
        "Limpiar comentarios innecesarios del código",
        "Organizar carpetas del proyecto"
    ],
    "Domingo": [
        "Planear la semana de estudio",
        "Revisar feedback recibido",
        "Actualizar lista de tareas pendientes",
        "Reflexionar: ¿qué aprendí esta semana?",
        "Escribir una meta para la próxima clase"
    ]
}


@bot.command('saludo')
async def hola(ctx):
    await ctx.send('Hola, soy un bot de Discord 🤖!')



@bot.command('multiplicar')
async def multiplicar(ctx ,numero1 : int , numero2 : int ):
    await ctx.send(f"El resultado es {numero1*numero2}")



@bot.command("dado")
async def dado(ctx):
    numero = random.randint(1, 6)
    await ctx.send(f'🎲 Sacaste un {numero} 🎲')


@bot.command(name="mostrar")
async def mostrar(ctx, dia: str):
    if dia not in deberes:
        await ctx.send("No hay deberes para ese día.")
        return

    for tarea in deberes[dia]:
        await ctx.send(tarea)



@bot.command("saludo2")
async def saludo2(ctx, nombre="Miguel"):
    await ctx.send(f'¡Hola, {nombre}! 👋')



@bot.command(name="primeros")
async def primeros(ctx):
    for dia, tareas in deberes.items():
        if tareas:  # Si hay tareas
            await ctx.send(f"{dia.capitalize()}: {tareas[0]}")
        else:
            await ctx.send(f"{dia.capitalize()}: No hay compromisos")

#TOKEN
bot.run('MTM4MjUzNjAyNTIzMzk0ODcxMg.Gv_4_m.jtfsUFatwTPTCm3gZlp_8-Nf6jYPGesQkHwbss')