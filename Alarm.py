from datetime import datetime

alarm_get = int(input('set an alarm: '))
alarm = alarm_get * 60

ring_time = datetime.timestamp(datetime.now()) + alarm

while True:
    now = datetime.timestamp(datetime.now())

    if now >= ring_time:
        print('ring ring ring ring ring...')
        break