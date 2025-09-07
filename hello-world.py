#Pantas Week 1 Activity
from time import sleep
import colorama
from colorama import Fore

print()
def print_slow(txt):
    for x in txt:
        print(x, end='', flush=True)
        sleep(0.05)
    print()

print()
print_slow(' L O A D I N G . . . . . . .')
print()
print_slow(' . . . . . . . . . . . . . . ')
print()
print_slow(' . . . . . . . . . . . . . . ')
print()
print_slow(' . . . . . . . . . . . . . . ')
print()
print('L O A D I N G  C O M P L E T E')
print()
print(f'{Fore.GREEN}Hello World!{Fore.RESET}')
print()