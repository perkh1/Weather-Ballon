import matplotlib.pyplot as plt
import csv

x = []
y = []
om = 100


ande = open("data_andesnes.csv","r")
space_port = open("DATA_THEODOR.csv","r")
bef_ballon = open("bef_data.csv","r")


a_r = csv.reader(ande)
s_r = csv.reader(space_port)
b_r = csv.reader(bef_ballon)

stim1 = 0.0
stim2 = 0.0
sstim1 = 0.0
sstim2 = 0.0
tim1 = 0.0
tim2 = 0.0
n = 0

pha_k = 0.15 # W/(m·K)
wod_k = 0.038 # W/(m·K)
pha_l = 0.2 /100 #m
wod_l = 2.2 /100 #m

pha_cap = 1.750 * 111.352 #J/(g·°C)
wod_cap = 2.100 * 32.044 #J/(g·°C)
int_cap = 47+7+14+19+15
print(pha_cap,wod_cap,int_cap)
wat1 = [[],[]]
wat2 = [[],[]]
wat3 = [[],[]]
wat_dif = [[],[]]
temp_temps1 = []
temp_temps2 = []

tims1 = []
tims2 = []

alts = []

temp1 = []
temp2 = []

b_pr = []
b_tm = []
nn = 0

wod_area = 49.5/100/100*2+31.102/100/100*4+19/100/100*4+6.9/100/100*4+18*2/100/100+11/100/100*2
pha_area = (9.048*8+33.929*4+20.735*4+49.5*2+5.5*2*2+9*2*2+3.77*2*4)/(100*100)
print(wod_area,pha_area)
max_sun = 13.8*10.3/100/100 * 1000
min_sun = pha_area * 1000 /4

print(max_sun,min_sun)

minn = [[],[]]
maxx = [[],[]]

for i in b_r:
    if nn == 0:
        nn += 1
    else:
        b_pr.append(float(i[3]))
        b_tm.append(float(i[2]))

atm_int1 = 0
atm_int2 = 0

temp_changes1 = [[],[],[],[],[]]
temp_changes2 = [[],[],[],[],[]]

energy_change1 = [[],[]]
energy_change2 = [[],[]]

prev1 = [[0,0,0],[0,0,0]]
prev2 = [[0,0,0],[0,0,0]]

nn1 = 0
nn2 = 0
smith = 11
tot_R = pha_l / pha_k + wod_l / wod_k

en_max = 0
en_tot = 0
pre_en_tot1 = 0
pre_en_tot2 = 0

temp_change1 = 0
temp_change2 = 0
temp_change3 = 0
conloss = []
maxis = 0;
pha_loss = 0;
int_temp = 0;
conlt = []
anawata = []
anawatb = []
mintemp = 10
mintempp = 10
f = open("sim\pha_loss_c.txt","w");
for i,j in zip(s_r,a_r):
    if(n <= 20):
        n += 1
    else:
        if(len(i) > 10):
            temp1 = i[3].split("T")
            temp1 = temp1[1].split(":")
            temp1[2] = temp1[2][:-1]
        
        if(len(j) > 10):
            temp2 = j[3].split("T")
            temp2 = temp2[1].split(":")
            temp2[2] = temp2[2][:-1]
        
        if(stim1 == 0.0):
            stim1 = 60*60*int(temp1[0]) + 60*int(temp1[1]) + float(temp1[2])
            stim2 = 60*60*int(temp2[0]) + 60*int(temp2[1]) + float(temp2[2])
            sstim1 = stim1
            sstim2 = stim2
            start_temps = [float(i[5]), float(i[6]), float(i[7]),float(i[8]),float(i[21])]
            print(start_temps)
            temp_temps1 = [float(i[5]), float(i[6]), float(i[7]),float(i[8]),float(i[21])]
            temp_temps2 = [float(j[5]), float(j[6]), float(j[7]),float(j[8]),float(j[21])]
            int_temp = (float(i[5]))*pha_cap
            print(float(i[5]), "nasd")
            nawata = (float(i[8]))*int_cap
            nawatb = (float(i[21]))*int_cap
        else:
            if(len(i) > 10):
                if(i[5] != "" and i[6] != "" and i[7] != "" and i[8] != "" and i[23] != "" and i[21] != ""):
                    if(smith > 0):
                        smith = 1
                        if(atm_int1 > 0):
                            if(float(i[23])/100 < b_pr[atm_int1]) and atm_int1 < len(b_pr)-1:
                                atm_int1 += 1
                            else:
                                if(float(i[23])/100 > b_pr[atm_int1-1]):
                                    atm_int1 -= 1
                        else:                           
                            if(float(i[23])/100 < b_pr[atm_int1]) and atm_int1 < len(b_pr)-1:
                                atm_int1 += 1
                        
                        
                        if(atm_int1 == 0):
                            c_temp = b_tm[atm_int1]
                        else:
                            c_temp = (b_tm[atm_int1-1]-b_tm[atm_int1])/(b_pr[atm_int1-1]-b_pr[atm_int1])*(float(i[23])/100-b_pr[atm_int1])+b_tm[atm_int1]
    
                        
                        num = 0
                        b_temp = 0
                        for cec in prev1[0]:
                            b_temp += cec
                            num +=1
                        b_temp = b_temp / num
                        num = 0
                        p_temp = 0
                        for cec in prev1[1]:
                            p_temp += cec
                            num +=1
                        p_temp = p_temp / num
                        
                        
                        
                        tem = 60*60*int(temp1[0]) + 60*int(temp1[1]) + float(temp1[2])

                        tim1 = tem - stim1
                        stim1 = tem
                        tims1.append((tem-sstim1)/60)
                        alts.append(float(i[23]))
                        #i[5] == outside
                        #i[6] == pha #prev1[1]
                        #i[7] == innside woodfiber
                        #i[8] == under circuite board #prev1[0]
                        #i[21] == battery
                        a = float(i[8])-float(i[6])
                        b = float(i[21])-float(i[6])

                        if(float(i[8]) < mintemp):
                            mintemp = float(i[8])   
                        if(float(i[5]) < mintempp and (tem-sstim1)/60 < 120):
                            mintempp = float(i[5])    
                            
                            
                        trans  = (float(i[6])-temp_temps1[1])*pha_cap+(float(i[7])-temp_temps1[2])*wod_cap+(float(i[8])-temp_temps1[3])*int_cap
                        trans_i = (float(i[8])-temp_temps1[3])*int_cap
                        trans_b = (float(i[21])-temp_temps1[4])*int_cap
                        pha_c = ((float(i[6])+float(i[5]))/2-(temp_temps1[1]+temp_temps1[0])/2)*pha_cap
                        pha_cc = (float(i[5])-temp_temps1[0])*pha_cap

                        
                        q = (trans*2.4)/(tim1 * a * pha_area)
                        
                        q = wod_l / wod_k
                        
                        ann = -wod_area*wod_k*(float(i[8])-float(i[6]))/wod_l+0.5
                        
                        
                        wata = -wod_area*a/q 
                        watb = -wod_area*b/q 
                        
                        naynk = (trans-(float(i[6])-temp_temps1[1])*pha_cap)/tim1
                        
                        kkk = 0
                        if((tem-sstim1)/60 > 60  and (tem-sstim1)/60 < 125):
                            kkk = 0
                        p_loss = (pha_c/tim1) / (((float(i[5])+float(6))/2-c_temp)*pha_area)
                        f.write(str(p_loss)+"L")
                        das = p_loss*pha_area*(int_temp/pha_cap-c_temp)
                        if( 1000 > abs(das)):
                            int_temp += (das+kkk)*tim1;
                        conlt.append(int_temp/pha_cap)
                        
                        a = nawata/int_cap-int_temp/pha_cap-10
                        b = nawatb/int_cap-int_temp/pha_cap-10
                        nawata += (-wod_area*a/q + 0.6)*tim1
                        nawatb += (-wod_area*b/q + 0.6)*tim1
                        anawata.append(nawata/int_cap)
                        anawatb.append(nawatb/int_cap)
                        if(abs(p_loss)<100):
                            conloss.append(p_loss)
                        else:
                            conloss.append(0)
                        
                        
                        if(pha_cc/tim1-wata > 0):
                            if(pha_cc/tim1-wata > maxis):
                                maxis = pha_cc/tim1-wata
                        
                        pha_loss = pha_loss + pha_cc/tim1+wata+kkk
                        
                        
                        wat1[0].append(wata)
                        wat3[0].append((watb))
                        minn[0].append(wata+min_sun)
                        maxx[0].append(trans_b/tim1)
                        if((tem-sstim1)/60 > 50 and (tem-sstim1)/60 < 140):
                            pre_en_tot1 += (wata+min_sun)
                            pre_en_tot2 += (watb+min_sun)
                        else:
                            pre_en_tot1 += (wata)
                            pre_en_tot2 += (watb)
                        
                        temp_change1 = wata
                        temp_change2 = watb
   
                        
                        wat1[1].append(0)
                        
                        temp_change3 = ann
                        
                        for k in range(len(temp_changes1)):
                            if(k == 4):
                                temp_changes1[k].append(float(i[21]))
                            else:
                                temp_changes1[k].append(float(i[5+k]))
                    
    
                        energy_change1[0].append(trans_i/tim1)
                        energy_change1[1].append(pha_c/tim1)
                        
                        timp =(float(i[6])-temp_temps1[1])*pha_cap - watb
                        
                        wat_dif[0].append(timp)
                        
                        
                        en_tot += trans_i
                        
                        if en_max < float(i[6])*pha_cap+float(i[7])*wod_cap+float(i[8])*int_cap:
                            en_max = float(i[6])*pha_cap+float(i[7])*wod_cap+float(i[8])*int_cap
    
                        temp_temps1 = [float(i[5]), float(i[6]), float(i[7]),float(i[8]),float(i[21])]
                        nn1+=1
                        end_temps = [float(i[5]), float(i[6]), float(i[7]),float(i[8]),float(i[21])]
                    else:
                        smith +=1
                
            if(len(j) > 10):
                if(j[5] != "" and j[6] != "" and j[7] != "" and j[8] != "" and j[23] != ""):  
                    if(atm_int2 > 0):
                        if(float(j[23])/100 < b_pr[atm_int2]) and atm_int2 < len(b_pr)-1:
                            atm_int2 += 1
                        else:
                            if(float(j[23])/100 > b_pr[atm_int2-1]):
                                atm_int2 -= 1
                    else:                           
                        if(float(j[23])/100 < b_pr[atm_int2]) and atm_int2 < len(b_pr)-1:
                            atm_int2 += 1
                    
                    if(atm_int1 == 0):
                        c_temp = b_tm[atm_int2]
                    else:
                        c_temp = (b_tm[atm_int2-1]-b_tm[atm_int2])/(b_pr[atm_int2-1]-b_pr[atm_int2])*(float(j[23])/100-b_pr[atm_int2])+b_tm[atm_int2]
                
                    
                    
                    tem = 60*60*int(temp2[0]) + 60*int(temp2[1]) + float(temp2[2])
                    tim2 = tem - stim2
                    stim2 = tem
                    tims2.append(float(j[23]))
                    
                    wata = -pha_area*pha_k*(float(j[6])-c_temp)*tim2/pha_l
                    watb = -pha_area*pha_k*(float(j[7])-float(j[5]))*tim2/pha_l
                    wat2[0].append(wata)
                    wat2[1].append(-wod_area*wod_k*((float(j[8])-float(j[6]))*tim2/wod_l))
                    wat3[1].append(watb)
                    
                    
                    for k in range(len(temp_changes2)):
                        if(k == 4):
                            temp_changes2[k].append(float(j[21]))
                        else:
                            temp_changes2[k].append(float(j[5+k]))
                    
                    energy_change2[0].append((float(j[6])-temp_temps2[1])*pha_cap)
                    energy_change2[1].append((float(j[8])-temp_temps2[3])*int_cap)
                    
                    timp = (float(j[6])-temp_temps2[1])*pha_cap - watb
                    
                    wat_dif[1].append(timp)
                    minn[1].append(watb+min_sun*tim2)
                    maxx[1].append(watb+max_sun*tim2)
                    temp_temps2 = [float(j[5]), float(j[6]), float(j[7]),float(j[8]),float(j[21])]
                    nn2+=1
                    

# start_temps = [float(i[5]), float(i[6]), float(i[7]),float(i[8]),float(i[21])]
end_loss = (-start_temps[3]+end_temps[3])*int_cap
print(pre_en_tot1,pre_en_tot2)
print(en_tot, end_loss)
print("aa")
print(p_loss,(end_temps[1]-start_temps[1])*pha_cap)
print(mintemp, "mintemp", mintempp)
def smooth(listt,ran):
    temp = []
    for i in range(len(listt)-ran):
        tempp = 0
        for j in range(ran):
            tempp+= listt[j+i]
        tempp = tempp / ran
        temp.append(tempp)
    return temp

ran = 3
"""
n = 0
for i,j in zip(wat1,wat2):
    plt.plot(tims1[ran:], smooth(i,ran))
    plt.plot(tims2[ran:], smooth(j,ran))
    
    plt.xlabel('sec')
    plt.ylabel('J')
    
    plt.title('andenes predicted watt loss ' + str(n))
    plt.savefig("andesnes_pre_wat_" + str(n) +".png")
    plt.show()
    plt.close()
   
    n+=1

n = 0
for j in wat2:

    plt.plot(tims2[ran:], smooth(j,ran))
    plt.xlabel('sec')
    plt.ylabel('J')
    
    plt.title("space  predicted watt loss "+ str(n))
    plt.savefig("space_port_pre_wat_" + str(n) +".png")
    plt.show()
    plt.close()
    n+=1


plt.plot(tims1[ran:], smooth(temp_changes1[0],ran),label="External")
plt.plot(tims1[ran:], smooth(temp_changes1[1],ran),label="PHA")
plt.plot(tims1[ran:], smooth(temp_changes1[2],ran),label="Wood Fiber")
plt.plot(tims1[ran:], smooth(temp_changes1[3],ran),label = "Under Circuit Board ")
plt.plot(tims1[ran:], smooth(temp_changes1[4],ran),label ="On the Battery")
plt.xlabel('Flight time (Minutes)')
plt.ylabel('Temperature (C)')

plt.legend()
plt.title('Measured Temperatures')
plt.savefig("andesnes_temps_" + str(n) +".png")
plt.show()
plt.close()


n = 0
for j in temp_changes2:
    plt.plot(tims2[ran:], smooth(j,ran))
    plt.xlabel('Flight time (Minutes)')
    plt.ylabel('c')
    #plt.ylim(-100,100)
    
    plt.title("space messured temperatures "+ str(n))
    plt.savefig("space_port_temps_" + str(n) +".png")
    plt.show() 
    plt.close()
    n+=1
"""
n = 0
ran = 3
for i,j in zip(energy_change1,wat1):
    plt.plot(tims1[ran:], smooth(i,ran),label="Measured (under)")
    plt.plot(tims1[ran:], smooth(j,ran),label="Predicted (under)")
    if(n == 0):
        plt.plot(tims1[ran:], smooth(wat3[0],ran),label="Predicted (battery)")
        #plt.plot(tims2[ran:], smooth(wat3[1],ran))
        #plt.plot(tims1[ran:], smooth(minn[0],ran))
        plt.plot(tims1[ran:], smooth(maxx[0],ran),label="Measured (battery)")
        #plt.ylim(-20,10)
    plt.xlabel('Flight time (Minutes)')
    plt.ylabel('Energy Changes (watt)')
    plt.legend()
    plt.title('Wood Fiber Thermal Performance')
    plt.savefig("andesnes_actual_change_" + str(n) +".png")
    plt.close()
   
    n+=1
  
"""
n = 0
ran = 1
for i,j in zip(energy_change1,wat1):
    plt.plot(alts[ran:], smooth(i,ran),label="Measured")
    plt.plot(alts[ran:], smooth(j,ran),label="Predicted")
    if(n == 0):
        plt.plot(alts[ran:], smooth(wat3[0],ran))
        #plt.plot(alts[ran:], smooth(wat3[1],ran))
        #plt.plot(alts[ran:], smooth(minn[0],ran))
        #plt.plot(alts[ran:], smooth(maxx[0],ran))
    plt.xlabel('Altitude paskall')
    plt.ylabel('Energy Changes (watt)')
    plt.ylim(-20,10)
    plt.xscale("log")
    plt.legend()
    plt.title('Wood Fiber Thermal Performance')
    plt.savefig("andesnes_actual_change_alts_" + str(n) +".png")
    plt.show()
    plt.close()
   
    n+=1
n = 0
for j in energy_change2:
    plt.plot(tims2[ran:], smooth(j,ran))
    plt.xlabel('sec')
    plt.ylabel('J')
    #plt.ylim(-100,100)
    
    plt.title("space actual thermal change "+ str(n))
    plt.savefig("space_port_actual_change_" + str(n) +".png")
    plt.show() 
    plt.close()
    n+=1    

plt.plot(tims1[ran:], smooth(wat_dif[0],ran))
plt.plot(tims2[ran:], smooth(wat_dif[1],ran))

plt.xlabel('sec')
plt.ylabel('J')
#plt.ylim(-100,100)

plt.title(" "+ str(n))
plt.savefig("space_port_actual_change_" + str(n) +".png")
plt.show() 
plt.close()
"""
ran = 1;
#plt.plot(tims1[ran:], smooth(conloss,ran),label="energyloss")
plt.plot(tims1[ran:], smooth(temp_changes1[0],ran),label="acutal temp (exterbal sensor)")
plt.plot(tims1[ran:], smooth(conlt,ran),label="Simulated temp")

plt.xlabel('Flight time (Minutes)')
plt.ylabel('Temperature (C)')

plt.legend()
plt.title('Simulation of PHA')
plt.savefig("presssss.png")
plt.close()

ran = 1;
plt.plot(tims1[ran:], smooth(conloss,ran),label="Air energyloss coefficient")

plt.xlabel('Flight time (Minutes)')
plt.ylabel('W/m^2K')

plt.legend()
plt.title('Simulation of PHA')
plt.savefig("presssssa.png")
plt.close()

ran = 1

plt.plot(tims1[ran:], smooth(temp_changes1[3],ran),label="Measured (under)")
plt.plot(tims1[ran:], smooth(anawata,ran),label="Predicted (under)")
plt.plot(tims1[ran:], smooth(anawatb,ran),label="Predicted (battery)")
    #plt.plot(tims2[ran:], smooth(wat3[1],ran))
    #plt.plot(tims1[ran:], smooth(minn[0],ran))
plt.plot(tims1[ran:], smooth(temp_changes1[4],ran),label="Measured (battery)")
    #plt.ylim(-20,10)
plt.xlabel('Flight time (Minutes)')
plt.ylabel('Simulated Temperature (°C)')
plt.legend()
plt.title('Wood Fiber Thermal Performance')
plt.savefig("well_well_well.png")
plt.close()

from pathlib import Path

dir_path = Path("sim\outs")
minimuma = 10
maxmin =-10

for file_path in dir_path.iterdir():
    if file_path.is_file():
        content = open(file_path,"r")
        inter = []
        exter = []
        tm = 20
        for i in content.readlines():
            temp = i
            temp = temp.split("L")
            inter.append(float(temp[0]))
            exter.append(float(temp[1]))
        plt.plot(tims1[ran:], smooth(inter,ran))#,label=f"Internal Simulation: {file_path.name} ")
        #plt.plot(tims1[ran:], smooth(exter,ran),label=f"PHA: {file_path.name} ")
#plt.plot(tims1[ran:], smooth(temp_changes1[3],ran),label="Measured from Hotpants (internal sensor)")
#plt.plot(tims1[ran:], smooth(temp_changes1[0],ran),label="Measured from Hotpants (external sensor)")
#plt.plot(tims1[ran:], smooth(temp_changes1[1],ran),label="Measured from Hotpants (PHA sensor)")
plt.ylim(-40,27)
plt.xlabel('Flight time (Minutes)')
plt.ylabel('Simulated Temperature (°C)')
plt.legend()
plt.title('Simulated Insulation Layer Temperature')
plt.savefig("1al_no.png")
plt.close()
for file_path in dir_path.iterdir():
    if file_path.is_file():
        content = open(file_path,"r")
        inter = []
        exter = []
        tm = 20
        for i in content.readlines():
            temp = i
            temp = temp.split("L")
            inter.append(float(temp[0]))
            exter.append(float(temp[1]))
        #plt.plot(tims1[ran:], smooth(inter,ran),label=f"Internal: {file_path.name} ")
        plt.plot(tims1[ran:], smooth(exter,ran))#,label=f"PHA Simulation: {file_path.name} ")
#plt.plot(tims1[ran:], smooth(temp_changes1[3],ran),label="Measured from Hotpants (internal sensor)")
#plt.plot(tims1[ran:], smooth(temp_changes1[0],ran),label="Measured from Hotpants (external sensor)")
#plt.plot(tims1[ran:], smooth(temp_changes1[1],ran),label="Measured from Hotpants (PHA sensor)")
plt.ylim(-40,27)
plt.xlabel('Flight time (Minutes)')
plt.ylabel('Simulated Temperature (°C)')
plt.legend()
plt.title('Simulated Outer Layer Temperature')
plt.savefig("2all_no.png")
plt.close()

scatx = []
scaty = []
scatc = []
hotpannts = 0

o = open("sim/minoutputs.txt","r")
       
for i in o.readlines():
    data = i.split("L")
    scatx.append(float(data[2]))
    scaty.append(float(data[1]))
    scatc.append(float(data[0]))
    if(float(data[1]) - 2.2 < 0.001 and float(data[2])-9.5<0.001):
        hotpannts = float(data[0])
o.close()
scat = plt.scatter(scatx, scaty, c= scatc, cmap='bwr')
plt.colorbar(scat,label='Temperature (°C)')
plt.scatter(9.5,2.2,label="Hotpants datapoint " + str(hotpannts)[:4] + "°C")
plt.ylabel('Wood Fiber Thickness (cm)')
plt.xlabel('Longest side (cm)')
plt.title('Minimum simulated temperature before balloon burst')
plt.legend()
plt.savefig("nyaasdasdn.png")
plt.close()