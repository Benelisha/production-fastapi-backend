

def get_dictionary(first_name, last_name, age):
    return {
        'first_name': first_name,
        'last_name': last_name,
        'age': age
    }

new_user = get_dictionary(first_name='John', last_name='Doe', age=25)
print(new_user['first_name'])