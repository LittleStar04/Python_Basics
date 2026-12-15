#know if you'll be able to play (look for the wisdest option)
horas_estudio_python = 30.0
cancion_sky_practicada = True 
estres_acumulado = 4
if estres_acumulado >=  8:
    print("You must turn off all screen right now and go to spleep, like this avoid bad dreams")
elif horas_estudio_python >= 30 and cancion_sky_practicada:
    print("let's play sky! I'm exciting, we already finished!")
elif  horas_estudio_python < 30 :
    print(f"You need to go to practice python, remember never break the chain because you just study: {horas_estudio_python} min!")
elif not cancion_sky_practicada and  horas_estudio_python >= 30:
    print("Go and keep the memory alive")