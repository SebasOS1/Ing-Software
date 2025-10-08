"""
Autor: sebastian orozco
Fecha: 9/27/2024
Nombre del archivo: Tortuga1.py
"""
import turtle
# Crear un objeto "tortuga"
t=turtle.Turtle()
#atributos
#t.shape("arrow")
t.shape("turtle")
#t.shape("circle")
#t.shape("square")
#t.shape("triangle")
#t.shape("classic")

t.speed(2)

#¿para que sirve esta instruccion?
t.forward(100)
t.right(90)
t.forward(100)
t.circle(50)


#mantener la ventan abierta
turtle.done()