from cast import *
def peak(d,x,y,z,w,h,c):
 d.put('peak',x,y,z,w,h,w,c,-3)
def tree(d,x,y,z,h,night=True):
 c='138563' if night else '5bbd19'
 d.q(x,y+h*.33,z,h*.074,h*.69,h*.079,'56301d',-1)
 d.ball(x,y+h*.76,z,h*.649,.674*h,.634*h,c,-2)
 d.ball(x-h*.166,y+h*.697,z+h*.095,h*.427,.464*h,.43*h,'207143' if night else '40a819',-2)
def garden(d,x,y,z):
 for i in range(7):
  d.q(x+.33*i,y+.304,z,.139,.604,.078,white)
 for j in [.164,.423]:d.q(x+.99,y+j,z,2.07,.077,.097,white)
def house(d,x,y,z,s,c,roof,night=True,full=False):
 from world import digits
 if full:roof='084ad3';c='ffeed5'
 with d.pose(x,y,z,scale=s):
  q=d.q;b=d.b
  frame='492314';tile='93091e' if roof[0] in 'cde' else '06347d'
  q(0,1.79,0,4,3.58,3.5,c)
  for k in range(11):
   q(0,3.6+.145*k,0,3.98-.36*k,.157,3.488,c)
  q(0,3.649,1.767,.143,2.919,.13,frame,-1)
  for sg in [-1,1]:
   q(1.093*sg,4.41,0,2.813,.173,4.111,roof,az=-sg*.68)
   q(1.093*sg,4.39,2.068,2.814,.148,.058,frame,az=-sg*.68)
   q(sg*1.947,1.776,1.778,.134,3.607,.124,frame,-1)
   q(sg*2.012,1.794,-1.632,.095,3.603,.168,frame,-1)
   q(sg*2.012,1.77,0,.094,.14,3.53,frame,-1)
   q(sg*.595,2.36,1.796,.097,1.427,.118,frame,-1,az=-sg*.765)
   for j in range(1,5):
    u=.434*j;q(sg*u,5.424-u*.806,0,.026,.034,4.124,tile)
   if full:
    for j in range(1,6):q(1.093*sg,4.495,-2.12+j*.708,2.821,.033,.02,tile,az=-sg*.68)
  q(1.41,4.584,-.465,.431,1.54,.529,'a03621');q(1.41,5.362,-.465,.535,.191,.643,frame)
  for h in [.125,1.817,3.526]:
   q(0,h,1.80,4.156,.139,.174,frame,-1)
  q(0,.824,1.814,.847,1.619,.129,frame,-1)
  q(0,.821,1.905,.721,1.505,.109,'7a4025',-1)
  for j in [-1,1]:
   for h in [.956,2.69]:
    col='ffae44' if night else '2982c9';u=j*1.211
    q(u,h,1.82,.826,.984,.089,frame)
    q(u,h,1.874,.727,.872,.05,col,1.39 if night else .13)
    q(u,h,1.914,.046,.903,.034,frame);q(u,h,1.915,.735,.042,.036,frame)
    q(j*2.017,h,0,.061,.843,.817,col,1.332 if night else .174)
    q(j*2.046,h,0,.079,.884,.077,frame)
    for k in [-1,1]:q(u+.509*k,h,1.884,.196,.976,.079,'d4111a')
    if full or s>1.20:
     q(u,h-.542,1.976,1.009,.171,.312,frame,-1)
     for l in range(6):
      d.ball(u-.414+l*.169,h-.409,2.045,.213,.211,.218,'289215',-2)
      d.ball(u-.41+l*.169,h-.378+.06*sin(8*l),2.119,.135,.138,.122,('ff111c' if l%2 else 'ffb816'),.24)
  if full:
   q(0,.136,2.123,1.317,.239,.681,'ddc2aa')
   d.ball(.214,.821,1.979,.107,.103,.103,gold)
   b(0,1.93,1.918,.995,.536,.112,gold,.26);q(0,1.93,1.985,.949,.488,.03,'4c2111')
   digits(d,0,1.93,2.022,'14',.339,'ffcc62',1.29)
   for j in [-1,1]:
    b(j*.574,1.401,1.959,.125,.363,.192,'ffb329',2.13)
    garden(d,j*2.123-1.,0,2.69)
   q(0,2.196,2.057,3.12,.086,.552,frame)
   for j in range(16):q(-1.43+j*.19,2.435,2.314,.045,.42,.046,frame)
   q(0,2.642,2.319,3.119,.055,.097,frame)
def tower(d,x,z):
 q=d.q
 with d.pose(x,0,z,scale=1.2):
  q(0,5,0,3.02,10,3.02,'fff4cf')
  for k in [1.2,6.44,9.89]:q(0,k,0,3.41,.3,3.433,'4c2214')
  for i in range(14):q(0,10+.31*i,0,3.815-.267*i,.355,3.815-.267*i,'bd061b')
  q(0,14.405,0,.087,1.36,.087,gold)
  for i in range(4):
   with d.pose(yaw=i*pi/2):
    for sg in [-1,1]:q(1.411*sg,4.919,1.519,.153,9.867,.137,'481e0d')
    q(0,4.22,1.519,.74,1.575,.11,'ffb739',1.26)
    d.cyl(0,8.195,1.53,2.416,.13,2.413,ink,ax=pi/2)
    d.cyl(0,8.195,1.629,2.16,.097,2.16,'fff0cb',.77,ax=pi/2)
    q(0,8.542,1.712,.079,.772,.04,ink)
    q(-.218,8.271,1.727,.494,.098,.053,ink,az=-.373)
def town(d,night=True):
 R=random.Random(13);q=d.q
 q(0,-.37,-12,282,.721,190,'479419' if night else '69c414',-2)
 for j in range(28):
  x=R.uniform(-109,97);z=R.uniform(-96,-68);h=R.uniform(22,52)
  peak(d,x,h*.5-2,z,48,h,'15338c' if night else '5873ab')
 for i in range(-5,6):
  q(i*10,.021,-17,2.56,.05,82,'7c8191')
  for j in range(-5,3):
   z=j*9
   if i==-5:q(0,.043,z+4,116,.05,2.148,'838088')
   if j>0 and abs(i)<2:continue
   x=i*10+5;s=R.uniform(.904,1.295)
   if i==-2 and j==-2:tower(d,x,z);continue
   if j<-2 and i%2==1:
    for b in range(7):tree(d,x+R.uniform(-3.88,3.88),0,z+R.uniform(-3,3),R.uniform(4,11),night)
    continue
   house(d,x,0,z,s,R.choice(['ffe4a6','fff4db','fff8ed','ffe797','ffd57c']),R.choice(['d0101a','1a61d6','ca1234','1145b6']),night)
   for k in [-1,1]:
    X=x+3.237*k;Z=z+R.uniform(-2.46,2.229)
    tree(d,X,0,Z,R.uniform(2.66,6.484),night)
    if j>=-2:garden(d,x+k*2.432-1,0,z+2.707)
   q(x-3.4,1.18,z+2.67,.106,2.36,.106,ink);q(x-3.4,2.39,z+2.67,.378,.528,.378,'ffc04e',1.916)
