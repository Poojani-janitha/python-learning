def hello(**kwargs):
    for key,value in kwargs.items():
        print(key," : ",value)

hello(name='pooja',age=20,city='delhi')