s = float(input("Input your speed: "))
dis = 42.195

def time():
    global dis, s
    hr = dis / s
    return hr

def minutes():
    tt = time()
    mins = (tt - int(tt)) * 60
    return round(mins)

hours = int(time())
mins = minutes()

print("At", s, "km/h, it will take approximately", hours, "hours and", mins, "minutes to finish the marathon.")
