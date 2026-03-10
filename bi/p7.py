import pandas as pd
import matplotlib.pyplot as pt
file=pd.read_csv("p8.csv")

print("data")
print("total sal: ",file["salary"].sum())
print("max sal : " ,file["salary"].max())
print("min sal :",file["salary"].min())
print("avg sal :",file["salary"].mean())

min_age_indx=file["age"].idxmin()
n=file.loc[min_age_indx,"name"]
print("min age person",n)


pt.bar(file["name"],file["salary"])
pt.xlabel("name")
pt.ylabel("salary")
pt.title("age to sal")
pt.show()

