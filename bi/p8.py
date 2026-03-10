import pandas as pd
import matplotlib.pyplot as pt

data={
    'category':['electronics','clotthing','groceries','furniture'],
    'sales':[25000,20000,50000,40000]
    }


df=pd.DataFrame(data)


def show_rec():
    print("sales rec :",df)
    
def show_bar():
    pt.bar(df['category'],df['sales'])
    pt.title("sales graph")
    pt.xlabel("cata")
    pt.ylabel("sales")
    pt.show()


def show_pie():
    pt.pie(df['sales'],labels=df['category'])
    pt.title("sales")
    pt.show()

def show_line():
    pt.plot(df['sales'],df['category'])
    pt.title("sales")
    pt.show()


    
show_rec()
show_bar()
show_pie()
show_line()
