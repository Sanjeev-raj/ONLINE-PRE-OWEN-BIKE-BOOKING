from inspect import AGEN_CLOSED

import pygame  # pyright: ignore[reportMissingImports]
import random as rm
import time as t
import datetime as dt
import pywhatkit  # pyright: ignore[reportMissingImports]
import pyautogui as pa # pyright: ignore[reportMissingModuleSource]
class bike:
    brand=None
    model=None
    manifacture_year=None
    color=None
    power=None
    cylinders=None
    milage=None
    odometer=None
    no_of_owners=None
    def buttion(self):
        print(self.brand,'display on,off')
pygame.init()
pygame.mixer.init()
sound = pygame.mixer.Sound('icon sound.mp3')
sound.play()
pygame.display.set_caption('MOTO SPORTS')
ps1 = pygame.display.set_mode((626,626))
ps = pygame.image.load(
    'logo.jpg')
ps1.blit(ps, (0, 0))
pygame.display.update()
t.sleep(5)
pygame.quit()
print()
print('BOOK YOUR PRE-OWEN SUPERBIKE')
print()
NAME = input('ENTER YOUR NAME :')
CITY = input('ENTER YOUR CITY :')
PHONE_NO = input('ENTER YOUR MOBILE NO:')
print()
print('CHECK YOUR AGE LIMIT')
print()


def vfc():
    age = int(input('AGE :'))
    if age >= 18:
        print('YOUR ELIGIBLE FOR DRIVING', '\U0001F600')
        VERIFICATION_CODE = str(rm.randint(1000, 5000))
        pywhatkit.sendwhatmsg_instantly(f'+91 {PHONE_NO}',VERIFICATION_CODE)
        t.sleep(3)
        pa.doubleClick()
        code = str(input('your vfc_code :'))
        if code == VERIFICATION_CODE:
            print('LOGIN SUCESSFULL')
        else:
            print('WRONG CODE!...TRY AGAIN')
            vfc()
    else:
        print('YOUR UNDER 18 SO PLZ LEAVE...')
        vfc()


vfc()
print()
print('WELCOM TO OUR SUPERBIKE SHOWROOM')
print()
print('CHOOSE YOUR BRAND')
print()
a = ['1.KAWASAKI', '2.YAMAHA', '3.BMW']
for i in a:
    print(i)
def booking():
    print()
    print('BOOKING PAYMENT')
    a = ('1.online payment', '2.visist to pay')
    for i in a:
        print(i)
    pay1 = int(input('SELECT YOUR PAYMENT :'))
    print()
    address = input('Enter your address with pin code :')
    if pay1 == 1:
        upiname = input('ENTER YOUR UPI NAME :')
        mob = int(input('YOUR MOB NO :'))
        upi = int(input('YOUR UPI ID :'))
        cash = int(input('ENTER THE ADV :'))
        day = dt.datetime.now()
        Date=day.date()
        bill_no = rm.randint(1999, 9999)
        if cash == money:
            print('adv sucessfull')
            booking_bill = '''
            Welcome To MOTO SPORTS
            ...super bikes world...
            -----------------------  
            billno :{}           
            NAME : {}         
            CITY :  {}     
            PHONE_N0 : {}    
            ADVANCE PAYED : {}
            ADDRESS : {}  
            DATE : {}
            -----------------------       
            Thankyou For Booking...
            Be Safe and Wear helmet 
            #BeARacer #MotoSport
            www.motosports.com
            '''
            bb = booking_bill.format(bill_no, NAME, CITY, PHONE_NO, cash, address, Date)
            pywhatkit.sendwhatmsg_instantly(f'+91 {PHONE_NO}', bb)
            t.sleep(3)
            pa.doubleClick()
        else:
            print('enter correct cash')
            booking()
    elif pay1 == 2:
        print('pls comming soon')
    else:
        print('INVALID DETAILS....PLZ TRY AGAIN')
        booking()
    print('THANKYOU FOR VISITING OUR SITE HAVE A SAFE JOURNY', '\U0001F917')
print()
def vehical1():
    global money
    print('1.NINJAZX10R', '2.NINJAH2')
    print()
    vehical1 = int(input('enter your vehical :'))
    if vehical1 == 1:
        print('KRT.NINJAZX10R')
        pygame.init()
        pygame.mixer.init()
        pygame.display.set_caption('MOTO SPORTS')
        ps1 = pygame.display.set_mode((735, 920))
        ps = pygame.image.load('kawasaki.jpg')
        ps1.blit(ps, (0, 0))
        pygame.display.update()
        t.sleep(5)
        pygame.quit()
        b1 = bike()
        b1.brand = "KAWASAKI"
        b1.model = "NINJA ZX10R"
        b1.manifacture_year = 2023
        b1.color = "KRT LIME GREEN"
        b1.power = "203 PS at 13,200rpm , 114.9NM at 11400rpm"
        b1.cylinders = "INLINE 4"
        b1.milage = "15 to 18 km/l"
        b1.odometer = "3490km"
        b1.no_of_owners = 'single owner'
        print("BRAND         :", b1.brand)
        print("MODEL         :", b1.model)
        print("MANIFACE YEAR :", b1.manifacture_year)
        print("CYLINDER      :", b1.cylinders)
        print("COLOR         :", b1.color)
        print("POWER         :", b1.power)
        print("CYLINDER      :", b1.cylinders)
        print("ODOMETER      :", b1.odometer)
        print("NO OF OWNS    :", b1.no_of_owners)
        p = rm.randrange(1200000, 1500000, 1000)
        print('BIKE COST     :', p)
        bike_cost = p
        adv = rm.randrange(400000, 500000, 100)
        money = adv + 0
        print('ADVANCE PAY   :', money)
        balance = p - money
        print('BALANCE AMOUNT:', balance)
        print()


        choice()
        print()
    elif vehical1 == 2:
        print('NINJAH2')
        pygame.init()
        pygame.display.set_caption('MOTO SPORTS')
        ps1 = pygame.display.set_mode((735, 1000))
        ps = pygame.image.load(
            'h2.jpg')
        ps1.blit(ps, (0, 0))
        pygame.display.update()
        t.sleep(5)
        pygame.quit()
        print()
        b2 = bike()
        b2.brand = "KAWASAKI"
        b2.model = "NINJA H2"
        b2.manifacture_year = 2023
        b2.color = "MIRROR COATED BLACK"
        b2.power = "326 PS at 13,200rpm , 165NM at 11400rpm"
        b2.cylinders = "INLINE 4 with SUPERCHARGED"
        b2.milage = "10 to 15 km/l"
        b2.odometer = "2342km"
        b2.no_of_owners = 'SINGLE OWN'
        print("BRAND         :", b2.brand)
        print("MODEL         :", b2.model)
        print("MANIFACE YEAR :", b2.manifacture_year)
        print("CYLINDER      :", b2.cylinders)
        print("COLOR         :", b2.color)
        print("POWER         :", b2.power)
        print("CYLINDER      :", b2.cylinders)
        print("ODOMETER      :", b2.odometer)
        print("NO OF OWNS    :", b2.no_of_owners)
        p = rm.randrange(3500000, 4000000, 1000)
        print('BIKE COST     :', p)
        adv = rm.randrange(500000, 600000, 100)
        money = adv + 0
        print('ADVANCE PAY   :', money)
        balance = p - money

        choice()
print()
def vehical2():
    global money
    print('1.YAMAHA R1', '2.YAMAHA MT09')
    vehical2 = int(input('ENTER YOUR VEHICAL :'))
    if vehical2 == 1:
        print('YAMAHA R1')
        pygame.init()
        pygame.display.set_caption('MOTO SPORTS')
        ps1 = pygame.display.set_mode((720, 825))
        ps = pygame.image.load(
            'yamaha2.jpg')
        ps1.blit(ps, (0, 0))
        pygame.display.update()
        t.sleep(3)
        pygame.quit()
        b3 = bike()
        b3.brand = "YAMAHA"
        b3.model = " YZF R1"
        b3.manifacture_year = 2022
        b3.color = "GREY"
        b3.power = "200 PS at 13,500rpm , 112.4NM at 11500rpm"
        b3.cylinders = "998CC INLINE 4"
        b3.milage = "12 to 16 km/l"
        b3.odometer = "3214km"
        b3.no_of_owners = 'single owner'
        print("BRAND         :", b3.brand)
        print("MODEL         :", b3.model)
        print("MANIFACE YEAR :", b3.manifacture_year)
        print("CYLINDER      :", b3.cylinders)
        print("COLOR         :", b3.color)
        print("POWER         :", b3.power)
        print("CYLINDER      :", b3.cylinders)
        print("ODOMETER      :", b3.odometer)
        print("NO OF OWNS    :", b3.no_of_owners)
        p = rm.randint(1800000, 2000000)
        print('BIKE COST     :', p)
        adv = rm.randint(700000, 900000)
        money = adv + 0
        print('ADVANCE PAY   :', money)
        balance = p - money
        print('BALANCE AMOUNT:', balance)
        print()
        choice()
    elif vehical2 == 2:
        print('YAMAHA MT09')
        pygame.init()
        pygame.display.set_caption('MOTO SPORTS')
        ps1 = pygame.display.set_mode((739, 919))
        ps = pygame.image.load(
            'MT-10.jpg')
        ps1.blit(ps, (0, 0))
        pygame.display.update()
        t.sleep(6)
        pygame.quit()
        b4 = bike()
        b4.brand = "YAMAHA"
        b4.model = "MT-10"
        b4.manifacture_year = 2024
        b4.color = "BLACK"
        b4.power = "165 PS at 13,000rpm , 102NM at 11000rpm"
        b4.cylinders = "998 INLINE 3"
        b4.milage = "17 to 20 km/l"
        b4.odometer = "2590km"
        b4.no_of_owners = 'single owner'
        print("BRAND         :", b4.brand)
        print("MODEL         :", b4.model)
        print("MANIFACE YEAR :", b4.manifacture_year)
        print("CYLINDER      :", b4.cylinders)
        print("COLOR         :", b4.color)
        print("POWER         :", b4.power)
        print("CYLINDER      :", b4.cylinders)
        print("ODOMETER      :", b4.odometer)
        print("NO OF OWNS    :", b4.no_of_owners)
        p = rm.randrange(1500000, 1700000,1000)
        print('BIKE COST :', p)
        adv = rm.randrange(400000, 600000,100)
        money = adv + 0
        print('ADVANCE PAY   :', money)
        balance = p - money
        print('BALANCE AMOUNT:', balance)
        print()
        print('\nNAME : YAMAHA MT09 \nCC :890cc \nCYLINDER : 3 \nMILAGE :12 to 15Prl \nODO :3241km')
        choice()
print()
def vehical3():
    global money
    print('1.BMW.M1000RR', '2.BMW.M1000R')
    vehical3 = int(input('enter your vehical :'))
    if vehical3 == 1:
        print('BMW.M1000RR')
        pygame.init()
        pygame.display.set_caption('MOTO SPORTS')
        ps1 = pygame.display.set_mode((736, 920))
        ps = pygame.image.load(
            'BMW M1000RR.jpg')
        ps1.blit(ps, (0, 0))
        pygame.display.update()
        t.sleep(3)
        pygame.quit()
        b5 = bike()
        b5.brand = "BMW"
        b5.model = "M1000RR"
        b5.manifacture_year = 2024
        b5.color = "PERMIUM WHITE"
        b5.power = "165 PS at 13,000rpm , 102NM at 11000rpm"
        b5.cylinders = "999CC INLINE 4"
        b5.milage = "15 to 28 km/l"
        b5.odometer = "2760km"
        b5.no_of_owners = 'single owner'
        print("BRAND         :", b5.brand)
        print("MODEL         :", b5.model)
        print("MANIFACE YEAR :", b5.manifacture_year)
        print("CYLINDER      :", b5.cylinders)
        print("COLOR         :", b5.color)
        print("POWER         :", b5.power)
        print("CYLINDER      :", b5.cylinders)
        print("ODOMETER      :", b5.odometer)
        print("NO OF OWNS    :", b5.no_of_owners)
        p = rm.randint(2200000, 2500000)
        print('BIKE COST     :', p)
        adv = rm.randint(1000000, 1100000)
        money = adv + 0
        print('ADVANCE PAY   :', money)
        balance = p - money
        print('BALANCE AMOUNT:', balance)
        print()

        choice()
    elif vehical3 == 2:
        print('BMW.M1000R')
        pygame.init()
        pygame.display.set_caption('MOTO SPORTS')
        ps1 = pygame.display.set_mode((720, 722))
        ps = pygame.image.load(
            'BMW M1000R.jpg')
        ps1.blit(ps, (0, 0))
        pygame.display.update()
        t.sleep(3)
        pygame.quit()
        b6 = bike()
        b6.brand = "BMW"
        b6.model = "M1000R"
        b6.manifacture_year = 2024
        b6.color = "PERMIUM WHITE"
        b6.power = "165 PS at 13,000rpm , 102NM at 11000rpm"
        b6.cylinders = "999CC INLINE 4"
        b6.milage = "17 to 20 km/l"
        b6.odometer = "2220km"
        b6.no_of_owners = 'single owner'
        print("BRAND         :", b6.brand)
        print("MODEL         :", b6.model)
        print("MANIFACE YEAR :", b6.manifacture_year)
        print("CYLINDER      :", b6.cylinders)
        print("COLOR         :", b6.color)
        print("POWER         :", b6.power)
        print("CYLINDER      :", b6.cylinders)
        print("ODOMETER      :", b6.odometer)
        print("NO OF OWNS    :", b6.no_of_owners)
        p = rm.randint(2200000, 2500000)
        print('BIKE COST     :', p)
        adv = rm.randint(1000000, 1100000)
        money = adv + 0
        print('ADVANCE PAY   :', money)
        balance = p - money
        print('BALANCE AMOUNT:', balance)
        print()

        choice()
print()
def choice():
    print('YOU CONFORM THIS BIKE ...?')
    a=('yes','no')
    for i in a:
        print(i)
    CONFORMATION=input('YOUR CHOICE :')
    print()
    if CONFORMATION == 'yes':
        print('THANKYOU FOR CONFORM THIS BIKE')
        booking()
    elif CONFORMATION == 'no':
        print('SEE ANOTHER BRANDS')
        company()
        print()
def company():
    company = int(input('SELECT YOUR BRAND :'))
    if company == 1:
        print('KAWASAKI')
        pygame.mixer.init()
        sound = pygame.mixer.Sound(
            'kawasaki audio.mp3')
        sound.play()
        t.sleep(5)
        pygame.quit()
        vehical1()
    elif company == 2:
        print('YAMAHA')
        pygame.mixer.init()
        sound = pygame.mixer.Sound(
            'yamaha audio.mp3')
        sound.play()
        t.sleep(6)
        pygame.quit()
        vehical2()
    elif company == 3:
        print('BMW')
        pygame.mixer.init()
        sound = pygame.mixer.Sound(
            'bmw audio.mp3')
        sound.play()
        t.sleep(3)
        pygame.quit()
        vehical3()
    else:
        print('invalid brand')
        company()
company()

