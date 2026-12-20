from film import *
def join(a,b):
 return {k:np.concatenate([j[k] for j in (a,b) if k in j],0) for k in sorted(set(a)|set(b))}
def valley(d):
 q=d.q;R=random.Random(3972)
 def bend(x):return 24+3.1*sin(x*.154)+2.5*cos(x*.063)
 for i in range(-83,84):
  z=bend(i);v=-atan2(bend(i+.5)-bend(i-.5),1)
  q(i,.043,z,2.1,.119,6.53,'0766ad',.305,yaw=v)
  for j in [-1,1]:
   q(i,.086,z+j*3.116,1.673,.163,.417,'719671',yaw=v)
   for m in range(2):
    q(i+R.random()-.5,.112,z+j*R.random()*2.744,.158+.762*R.random(),.014,.039,'4bb5ea',.447,yaw=v)
  if i%7==0:
   for j in [-1,1]:tree(d,i,.05,z+4.9*j,R.uniform(4.1,8.2))
 for x in [-30,0,26]:
  z=bend(x)
  with d.pose(x,0,z):
   for j in range(-10,11):
    y=1.102-.0091*j*j
    q(0,y,.48*j,3.611,.328,.58,'8a8787')
    for sg in (-1,1):
     q(1.723*sg,y+.287,.48*j,.231,.581,.58,'6b5d58')
     if j%5==0:
      q(1.723*sg,y+1.146,.48*j,.123,1.06,.119,'31211e')
      q(1.723*sg,y+1.669,.48*j,.251,.39,.251,'ffb84a',1.705)
     if abs(j) in (5,9):q(1.421*sg,y*.55,.48*j,.654,y,.763,'655956')
 for i in range(88):
  x=R.uniform(-62,62);z=R.uniform(33,48)
  if abs(x)>2.5:tree(d,x,0,z,R.uniform(4.3,13.76))
 for i in range(130):
  tree(d,R.uniform(-90,90),0,R.uniform(-69,-46),R.uniform(5,15))
 for k in [-1,1]:
  for i in range(17):
   peak(d,k*R.uniform(62,81),R.uniform(4,13),R.uniform(-65,44),R.uniform(31,47),R.uniform(27,43),'142e7a')
 for i in range(13):
  peak(d,-60+10*i,8,68,39,28+9*cos(i*2.7),'19408a')
 for k in (-1,1):
  for i in range(6):
   tree(d,k*(7.91+.54*sin(i)),0,6.66+i*2.632,R.uniform(3.8,6.478))
def props(d,kind):
 q=d.q;b=d.b;cy=d.cyl
 # Wall-mounted shelf, books, clay planters, ceiling rafters and photographs.
 for sg in [-1,1]:
  with d.pose(4.901*sg,0,1.15,-sg*pi/2):
   b(0,2.402,0,2.441,.127,.626,'612b16',-1)
   for k,h in enumerate([.568,.696,.612,.652,.559]):
    book=['093b72','992022','186746','c95315','932746'][k]
    b(-.971+.145*k,2.466+h*.5,.136,.132,h,.241,book)
    q(-.971+.145*k,2.549,.258,.136,.04,.03,gold)
   cy(.738,2.646,.094,.381,.366,.35,'cc5321')
   for i in range(7):
    d.ball(.727+.16*cos(i*2.1),2.961+.081*sin(i*2.72),.114+.14*sin(i*2.1),.232,.357,.18,'2c9828',-2,az=i*.652)
   for v in (-1,1):
    b(2.212*v,3.21,.123,1.237,1.502,.155,'542622',-1)
    q(2.212*v,3.21,.217,1.094,1.369,.039,'ffe4c3')
    q(2.212*v,3.226,.249,.968,1.181,.039,'084e9f')
    d.ball(2.212*v-.19,3.454,.299,.274,.274,.027,'ffe097',.452)
    b(2.212*v,2.934,.318,.71,.568,.022,'185963',az=.327*v)
 if kind in ('glass','bed','day','rail','kitchen'):
  q(0,2.604,7.07,10.411,5.284,.181,'a56236',-1)
  for a in [-4.44,-2.56,2.56,4.44]:q(a,2.618,6.913,.178,5.285,.134,'4f250a',-1)
  b(0,1.743,6.867,2.381,3.494,.18,'3c1b0e')
  b(0,1.676,6.73,2.104,3.353,.122,'157074')
  for j in range(2):b(0,.94+j*1.497,6.625,1.815,1.304,.063,'154249')
  d.ball(-.776,1.576,6.453,.206,.206,.178,gold,.3)
  if kind=='rail':
   for k in [-1,1]:d.star(k*.34,2.023+.17*k,6.493,.521,.521,.065,'ffd446',1.063,az=k*.39)
 if kind=='kitchen':
  for j in [-1,1]:
   cy(.627*j,1.255,1.125,.116,.071,.109,'848e97')
   q(.627*j,1.23,1.527,.055,.06,.74,'999fba')
 if kind in ('bed','rail','day'):
  for a in [-1,1]:
   b(a*1.151,4.391,-2.673,2.339,.083,.145,brass)
   for i in range(6):
    x=a*(.122+i*.409)
    h=.163+.156*sin(i*.56)
    q(x,4.39-.5*h,-2.692,.018,h,.019,'392519')
    d.ball(x,4.39-h,-2.694,.084,.089,.093,'ffc466',1.735)
 if kind=='stairs':
  for j in range(-2,4):
   for sg in [-1,1]:
    with d.pose(sg*2.147,j*.913,j*1.963,-sg*pi/2):
     b(0,2.712,0,.88,1.117,.091,'3a1a0b')
     q(0,2.717,.063,.736,.98,.066,'eace93')
     q(0,2.714,.116,.612,.873,.051,'13467b')
     d.star(0,2.779,.145,.412,.41,.04,'ffb941',.375,az=.15)
     b(-.846,2.431,.044,.111,.56,.096,'6c340e')
     d.ball(-.846,2.554,.174,.185,.316,.171,'ffc55e',1.664)
@lru_cache(None)
def enriched(kind):
 d=Batch()
 if kind in ('town','home'):valley(d)
 if kind in ('bed','glass','kitchen','rail','day','stairs'):props(d,kind)
 return join(fixed(kind),d.freeze())
@lru_cache(None)
def extra():
 d=Batch();valley(d);return d.freeze()
