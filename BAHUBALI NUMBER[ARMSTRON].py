GTR = int(input("Enter a number: "))
SKYLINE = 0
Z370 = GTR
while Z370 > 0:
    PULSAR_GTI_R = Z370 % 10
    SKYLINE += PULSAR_GTI_R ** 3
    Z370 //= 10
if GTR == SKYLINE:
    print(GTR,"IS AN BAHUBALI/ARMSTRONG NUMBER!!!!!!!")
else:
    print(GTR,"IS NOTTT AN BAHUBALI/ARMSTRONG NUMBER!!!!!!!")