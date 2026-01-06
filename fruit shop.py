#vegitable market
#fruit shop
'''
fruits =[ 'apple','orange','mango']
total_quantity=[10kg,15kg,5kg,20kg]
fruit_price_for_1kg=[200,150,50,100]'''


fruits = ['Apple','Orange','Banana','Mango']
quantity = [10, 15, 5, 20]
price = [200, 150, 50, 100]

cart_fruits = []
cart_qty = []

while True:

    for i in range(len(fruits)):
        print(fruits[i],'-',quantity[i],'kg')
        
    print('1. Add')
    print('2. Remove')
    print('3. View')
    print('4. Exit')

    ch = int(input('Choose one option:'))

    if ch==1:
        fruit = input('enter fruit name:')
        if fruit in fruits:
            i = fruits.index(fruit)
            q = int(input('enter quantity(kg):'))

            if q<= quantity[i]:
                cart_fruits.append(fruit)
                cart_qty.append(q)
                quantity[i]=quantity[i]-q
                print(fruit,'added to cart')
            else:
                print('Not enough quantity')
        else:
             print(fruit,'is not available')

    elif ch==2:
        fruit=input('which fruit:')
        if fruit in cart_fruits:
           i = cart_fruits.index(fruit)
           
           quantity[fruits.index(fruit)]=quantity[fruits.index(fruit)]+cart_qty[i]
           cart_fruits.pop(i)
           cart_qty.pop(i)
           
           print(fruit,'removed from cart')
        else:
            print(fruit,'is not ther in cart')
            
    elif ch==3:
        print('*'*10,'CART','*'*10)
        total = 0
        for i in range(len(cart_fruits)):
            idx = fruits.index(cart_fruits[i])
            cost = cart_qty[i]*price[idx]
            total = total+cost
            print(cart_fruits[i],'-',cart_qty[i],'kg =', cost)

        print('Total Bill = ',total)
        print()
        print('*'*26)

    elif ch==4:
        print('Exiting')
        break
    else:
        print('Choose correct option')
        
        




        
        
