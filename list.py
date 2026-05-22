

carss = ["ford", "toyota", "bmw", "ferari", "ford", "avanza"]
carss[2] = "mercedez"
carss.append("honda")

print(carss)

carss.remove("ford")
carss.pop(2)

print(carss)

carss.clear()
print(carss)

carss.insert(3, "pajero")
print("after insert", carss)