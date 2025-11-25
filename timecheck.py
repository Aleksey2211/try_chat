import datetime



def time_show() -> str:
    timesee = datetime.datetime.now()
    see = str(timesee.hour) + ":" + str(timesee.minute) + ":" + str(timesee.second)
    return see


watch = time_show()

