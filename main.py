print("answer me") #one question#
answers = str(input("okay?"))
if answers == "okay" or answers == "yes" :
    print("It is good!")
elif answers == "no" or answers == "not okay":
    print("well goodbay")
send = int(input("Do you love chocolate? (from 1 to 10)")) #two question
if send <= 5 and send >= 1 :
    print('maybe you love dark chocolate? here best brends!')
    for dark_brands in ['apriori', 'lindt', 'Babaevsky'] : #dark chocolate
        print(dark_brands)
elif send >= 6 and send <= 10 :
    print("very good!!")
    result = str(input("all flavors, you want to see it?")) #three question#
    if result == "yes" or result == "yep" :
        print("Here")
        for chocolate in ['milk', 'vanila', 'strawberry'] :
            print(chocolate)
        flavors = str(input("Choose one")) #four question#
        if flavors == "milk" or flavors == "one" :
            print("best brands")
            for brands_milk in ['alpen gold', 'milka', 'ritter sport'] : #milk chocolate
                print (brands_milk)
        elif flavors == "vanila" or flavors == "two" :
            print('best brands')
            for brands_vanila in ['milka', 'lindt', 'alpen gold'] : #vanila chocolate
                print(brands_vanila)
        elif flavors == "strawberry" or flavors == "three" :
            print("best brands")
            for brands_strawberry in ['callebaut', 'varhona', 'milka'] : #strawberry chocolate
                print("brands_strawberry")


