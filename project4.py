data=[]

#factorial
def factorial(n):
    if n==0 or n==1:
        return 1 
    else:
        return n*factorial(n-1)

#return multiple values
def statistics(data):
    total=sum(data)
    maximum=max(data)
    minimum=min(data)
    average=total/len(data)
    return total,maximum,minimum,average

while True:
    print('welcome to the data analyzer and transformer program')

    print('---main menu---')
    print('1.input data')
    print('2.dispaly data summary')
    print('3.calculate factorial')
    print('4.filter data by threshold')
    print('5.sort data')
    print('6.display dataset statistics')
    print('7.exit program')

    choice=int(input('please eneter your choice:'))
    
    match choice:
        case 1:
            
            value=input('Enter data separated by space:')
            data=list(map(int,value.split()))
            print('data has been stored successfully')
        case 2:
            if len(data)==0:
                print('please enter data frist !')
            else:
                print('\nData summary:')
                print('total elements:',len(data))
                print('minimum value:',min(data))
                print('maximum value:',max(data))
                print('sum of all value:',sum(data))
                print('average value:',sum(data)/len(data))
        case 3:
            num=int(input('enter number to calculate its factorial:'))
            if num<0:
                print('factorial not possible')
            else:
                print(f'factorial of{num} is:',factorial(num))
        case 4:
            if len(data)==0:
                print('please enter data first!')
            else:
                threshold=int(input('enter threshold value:'))
                result=list(filter(lambda x:x> threshold,data))
                print('filtered data:',result)
        case 5:
            if len(data)==0:
                print('please enter data first!')
            else:
                print('choose sorting option:')
                print('1.ascending')
                print('2.descending')

                option=int(input('Enter your choice:'))
                if option ==1:
                    result=sorted(data)
                    print('sorted data in ascending order:')
                    print(result)
                elif option==2:
                    result=sorted(data,reverse=True)
                    print('sorted data in descending order:')
                    print(result)
                else:
                    print('invalid choice!')
        case 6:
            if len(data)==0:
                print('please enter data first!')
            else:
                mininum,maximum,total,average=statistics(data)
                print('\nData summary:')
                print('total elements:',len(data))
                print('minimum value:',mininum)
                print('maximum value:',maximum)
                print('sum of all value:',total)
                print('average value:',round(average,2))
        case 7:
            print('thank you for using the data and transformer program.GOODBYE!...')
            break
        case _:
            print('invalid choice...!!!')



        
  
