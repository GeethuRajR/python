cost=int(input("enter the cost of the bike:"))
if cost>=100000:
    roadtax=cost*0.15
    print("Roadtax is",roadtax)
elif cost>50000 and cost<=100000:
    roadtax=cost*0.10
    print("Roadtax is",roadtax)
elif cost<=50000:
    roadtax=cost*0.05
    print("Roadtax is",roadtax)


