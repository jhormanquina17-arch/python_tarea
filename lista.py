

persona1 = {
"nombre": "Arnulfo",
"edad": 5,
"es_estudiante": True
}
persona2 = {
"nombre": "Rosiwar",
"edad": 59,
"es_estudiante": False
}
persona3 = {
"nombre": "Yuyeimi",
"edad": 110,
"es_estudiante": True
}
persona4 = {
"nombre": "Agnelio",
"edad": 15,
"es_estudiante": True
}

personas = [persona1, persona2, persona3, persona4]
cantidad_estudiantes = sum(1 for persona in personas if persona["es_estudiante"])
print(cantidad_estudiantes)
personas[1]["edad"] = 60  
personas[3]["edad"] = 16  
personas[0]["altura"] = 1.10
personas[2]["altura"] = 1.65
print(personas) 