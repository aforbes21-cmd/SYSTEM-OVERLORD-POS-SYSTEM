store_name = 'BEST BUY LTD.'
discount_rate = 0.05
discount_minimum = 5000
gct = 0.15
purchase = 0

'''
The above assignments make up part of my global variables that -
are used across the different functions necessary for the POS to work.
Going forward, all comments will be directed at the code above the comments.
'''

store_items = {
    '1. Valley Rain Soda': {'price': 250, 'stock': 10},
    '2. BlueCow Energy Drink': {'price': 450, 'stock': 10},
    '3. Water': {'price': 100, 'stock': 100},
    '4. CAM chocolate': {'price': 100, 'stock': 20},
    '5. Soap': {'price': 200, 'stock': 20},
    '6. Sponges': {'price': 400, 'stock': 20},
    '7. Comb': {'price': 300, 'stock': 30},
    '8. Ironing board': {'price': 5000, 'stock': 10},
    '9. Extension cords': {'price': 500, 'stock': 20},
    '10. Mixing Bowls': {'price': 2000, 'stock': 20}
}
shopping_cart = {}

'''
Here I used the functionality of a dictionary to store the multiple data -
forms I need my variables to store. The Shopping cart is empty to start
but progressively gets updated depending on what was selected from the list.
'''

def show_store_items():
    print('***Best Buy LTD. Item List***')
    for item in store_items.keys():
        print('Item', item)
    print('*****************************')

'''
This was one of the easier ones, using the key-value functionality of dictionaries
displaying the menu of the store is possible, assigning each key to the 'item' variable
and printing it once.
'''

def select_items():
    choice = int(input('Select product number: '))

    match choice:
        case 1:
            return '1. Valley Rain Soda'
        case 2:
            return '2. BlueCow Energy Drink'
        case 3:
            return '3. Water'
        case 4:
            return '4. CAM chocolate'
        case 5:
            return '5. Soap'
        case 6:
            return '6. Sponges'
        case 7:
            return '7. Comb'
        case 8:
            return '8. Ironing board'
        case 9:
            return '9. Extension cords'
        case 10:
            return '10. Mixing Bowls'
        case _:
            print('No item is associated with that number.')
            return None

'''
This function was created using the CASE statement to assign the choice associated with
the number that is entered by a user, to the variable 'choice'.
If you marked my other submissions, by now you would have seen the trend of match-case
usage. It is simple to use and very versatile on finite scales.
'''

def add_to_checkout():
    show_store_items()
    item_name = select_items()

    if item_name is None:
        return

    amount = int(input('Enter amount: '))

    if amount > store_items[item_name]['stock']:
        print('Not enough stock available for: ', {item_name})
        return

    if item_name in shopping_cart:
        amount = amount + shopping_cart[item_name]['amount']
    else:
        shopping_cart[item_name] = {
            'price': store_items[item_name]['price'],
            'amount': amount
        }

    store_items[item_name]['stock'] -= amount
    print(item_name.title(), ' added to shopping cart.')

'''
This function was a bit more challenging to maneuver. An IF statement was used to account for
a few conditions that needed to be met for the POS to properly work. It asks for a choice from
the list provided, it checks the value associated with the key 'stock' to ensure the requested
amount doesn't exceed current stock, it accounts for the possibility of adding more of a pre chosen
item by checking the shopping cart for the item name, then modifying the amount value, then updates
the dictionary that was created for the shopping cart.
'''

def remove_from_shopping_cart():
    item_name = select_items()
    if item_name not in shopping_cart:
        print('Item not in cart')
        return

    store_items[item_name]["stock"] = store_items[item_name]["stock"] + shopping_cart[item_name]["amount"]

    del shopping_cart[item_name]
    print(item_name.title(), 'removed from cart.')

'''
This function was surprisingly easier to follow through with. Using an IF statement, I can direct how the code
treats a request to remove an item from the shopping cart. It also handles the exception: item not
in the cart. Additionally, the amount that was previously subtracted from the stock is returned.
'''


def see_checkout():
    if not shopping_cart:
        print('No items in shopping cart available.')
        return

    print('Check your shopping cart.')
    total_price = 0
    for name, item in shopping_cart.items():
        item_total = item['price'] * item['amount']
        total_price = item_total + total_price
        print({name}, ': $', {item_total}, '$', {item['price']}, ' amount ', {item['amount']})

    print('The Shopping cart is worth $\n ', total_price)

'''
This function's core consists of a FOR loop which assigns the calculated subtotals to the variable I use when
showing the current value of each of the items in shopping cart (item_total), as well as the value of the entire
cart (total_price). It starts with an IF statement that checks if there are items in the shopping cart dictionary,
then uses simple print statements to show intended values. Not a fan of complex f strings, as tidy as they might look.
'''


def checkout():
    if not shopping_cart:
        print('No items in shopping cart.')
        return

    subtotal = sum(item_name['price'] * item_name['amount'] for item_name in shopping_cart.values())

    discount = 0
    if subtotal > discount_minimum:
        discount = discount_rate * subtotal

    taxable_amount = subtotal - discount
    tax = gct * taxable_amount
    total = taxable_amount + tax

    print('Subtotal: $', {subtotal})
    print(' Discount: $', {discount})
    print(' Taxable: $', {tax})
    print(' Total Cost: $', {total})

    while True:
        purchase = float(input('Enter amount paid: '))
        if purchase < total:
            print('Not enough money, enter amount again.')
        else:
            break
    print_receipt(subtotal, discount, tax, total, purchase)

'''
The checkout function starts off by checking the content of the shopping_cart dictionary.
It then returns the sum of the totals each item in the dictionary and returns that value to the variable subtotal.
It then uses the global variables from the beginning to calculate if the subtotal qualifies for the discount.
After that, the next block of code calculates and assigns the values necessary for the receipt details. The
rest of the code deals with displaying checkout costs as well as handling insufficient input from the user by
trapping them in a while loop until they enter a sufficient amount. Finally it ends with printing the receipt by
calling my receipt function at the end of the transaction.
'''

def print_receipt(subtotal, discount, tax, total, purchase):
    print(store_name, ' Receipt')

    for name, item in shopping_cart.items():
        item_total = item['price'] * item['amount']
        print(f"{name.title()}: ${item_total} = ${item['price']} * {item['amount']}")

        customer_change = purchase - total

    print('Subtotal: $', {subtotal})
    print(' Discount: $', {discount})
    print(' Tax: $', {tax})
    print(' Total Cost: $', {total})
    print(' Amount Tendered: $', {purchase})
    print(' Change: $', {customer_change})
    print(' Thanks for coming')

    shopping_cart.clear()

'''
This function takes and formats the values for the receipt to be displayed. It starts by printing the name of
the company and the word receipt, then it moves into calculating the individual totals for each item in the
shopping cart dictionary, then it calculates and assigns the change the customer is supposed to receive to use it
back in the final printing of the receipt when the receipt function is called. It finishes by clearing the
dictionary for the next transaction.
'''

while True:
    print('*** Best Buy LTD POS Menu ***\n', '1. See store items\n', '2. Add items to shopping cart\n',
          '3. Remove items from shopping cart\n', '4. View shopping cart items\n', '5. Go to checkout\n',
          '6. Exit\n', '****************************\n', 'Please select using the matching number\n',
          '****************************\n')

    button = int(input('Please select an option ^_^: '))

    match button:
        case 1:
            show_store_items()
        case 2:
            add_to_checkout()
        case 3:
            remove_from_shopping_cart()
        case 4:
            see_checkout()
        case 5:
            checkout()
        case 6:
            print('Shutting Down in...3\n', '...2\n', '...1\n', 'Sayonara ^_^\n')
            break
        case _:
            print('Lets try that again shall we. :-()')

'''
Back to my favourite portion of the code, the MATCH-CASE statement. This performs the function of user
choice/input control. It accepts the integer of user input, routes correct input to the created functions
and for the invalid input, it loops around to the option menu asking the user to try again.
'''