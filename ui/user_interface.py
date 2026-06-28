import os

def clear_screen():
    os.system('clear')

def show_header(version: str):
    print(f'Timer v{version}\n\n')

def show_timer(minutes: int, seconds: int):
    print(f'{minutes:02d}:{seconds:02d}')

def show_commands():
    print('\nCommands:\n * [Enter] - pause/continue\n * [r] - reset\n * [s] - statistics\n * [q] - exit')
    
def time_input() -> int:
    while True:
        try:
            minutes = int(input('Enter minutes: '))
            if minutes > 0:
                return minutes * 60
            print('Enter a number greater than zero')
        except ValueError:
            print('Enter a number')

def show_message(message: str):
    print(message)