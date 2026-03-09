time_string = '1h 45m,360s,25m 120s,2h 60s'
total_min = 0

time_values = time_string.split(',')

for values in time_values:
    total_minutes = 0
    parts = values.split()
    
    for part in parts:
       
        if 'h' in part:
            hours= int(part.replace('h', ''))
            total_minutes += hours * 60

        if 'm' in part:
            mins = int(part.replace('m', ''))
            total_minutes += mins

        if 's' in part:
            sec = int(part.replace('s', ''))
            total_minutes += sec // 60
    
    total_min += total_minutes

print(total_min)
