time = '1h 45m,360s,25m,30m 120s,2h 60s'
result_time = 0

time_list = time.split(',')

for group in time_list:
    parts = group.split()

    for part in parts:
        for i in range(len(part)):
            if 'h' in part[i]:
                result_time += int(part.replace('h', '')) * 60

            elif 'm' in part[i]:
                result_time += int(part.replace('m', ''))

            elif 's' in part[i]:
                result_time += int(part.replace('s', '')) // 60

print(result_time)
