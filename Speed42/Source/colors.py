import csv,json,re
groups=[]
for pattern,c in [('GMP16_motor|Planetary_.*','#497694'),('GMP16_64_planetary|Keyed_motor_plate','#516170'),('Miter_.*|Cross_spindle_16T|.*M05.*','#D99942'),('Cartridge_.*|Bulkhead|Base_flange|Bearing_.*|RX_shield|TX_crown_R2','#39797B'),('Bellows|Installed_.*|Dome','#323F49'),('Collar_.*','#BBC8CD'),('.*M2_.*|.*MR[56].*','#88949E')]:
 names=[n for n,v in csv.reader(open('Speed42/CAD/Volumes.csv')) if re.fullmatch(pattern,n)]
 groups.append(dict(command='appearance.assign',params=dict(bodies=names,color=c)))
print(json.dumps(groups))
