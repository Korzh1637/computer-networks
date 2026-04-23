import subprocess
import re

import pandas as pd


def ping(domain, count=4):
    cmd = ['ping', '-n', str(count), domain]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    print(result.stdout)
    
    rtt = re.findall(r'Minimum = (\d+)ms, Maximum = (\d+)ms, Average = (\d+)ms',
                     result.stdout)
    mn, mx, average = map(int, rtt[0])

    packages = re.findall(r'Packets: Sent = (\d+), Received = (\d+), Lost = (\d+)',
                          result.stdout)
    sent, received, lost = map(int, packages[0])

    return {'min time (msec)':mn, 'max time (msec)':mx,
            'average time (msec)':average, 'sent packages':sent, 
            'received packages':received, 'percent of losses':lost}


def main():
    domains = ['google.com', 'ya.ru', 'vk.com', 'bbc.com', 
               'x.com', 'wikipedia.org', 'grouple.com', 'nsu.ru', 
               'github.com', 'gmail.com']
        
    results = []
    for domain in domains:
        result = ping(domain)
        result = {'Name': domain, **result}
        results.append(result)

    df = pd.DataFrame(results)
    df.to_csv('111.csv', index=False)

if __name__ == '__main__':
    main()