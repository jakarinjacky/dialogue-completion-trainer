def adjust(acc,time):
    if acc>80 and time<10:
        return "Hard"
    elif acc<50:
        return "Easy"
    return "Medium"
