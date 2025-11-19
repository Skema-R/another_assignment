import time

# Login System



user_name = 'Promise'
pass_word = '12345'

attempt = 0
lock = 10

while True:
    if attempt >= 3:
        print(f'You have been locked, wait for 10 seconds')
        time.sleep(lock)
        attempt= 0
        print('\n you can try again now')
            

    username = input(f"what is your Username: ")
    password = input(f'What is your password: ')


    if username == user_name and password == pass_word:
        print('welcome')
        break
    else:
        attempt +=1
        remaining = 3 - attempt
        print(f"❌ Incorrect. {remaining} attempt(s) left.\n")