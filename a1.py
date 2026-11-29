temperature=int(input("enter todays temperature"))
if temperature < 20:
    outfit="jacket"
    print ("it is cold today")
else:
    outfit="t-shirt"
    print("it is warm today")
is_raining=input ("is it raining today yes or no")
if is_raining =="yes":
    print("bring an umbrella")
wind_speed=int(input("enter the wind speed in kilometer per hour"))
if wind_speed >30:
    needs_windbreaker="yes"
    print("it is windy today")
else:
    needs_windbreaker="no"
    print("it is calm today")
has_puddles=input("are there puddles on the ground yes or no")
if has_puddles=="yes":
    shoes="boots"
    print("ground is wet")
else:
    shoes="sneakers"
    print("the ground is dry")
print("")
print("weather check complete")
print("===WEATHER OUTFIT PICKER===")
print("temperature",temperature)
print("outfit chosen",outfit)
print("raining",is_raining)
print("shoes chosen",shoes)
print("windbreaker needed",needs_windbreaker)
print("=====================================================================")