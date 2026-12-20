from sets import *
T,G=json.load(open('timeline.json',encoding='utf8'))
words=sum(G,[]);wts=[t for w,t,e in words]
# Shot starts in seconds, aligned to the final performance.
edit=[
 (0,'air'),(2.06,'nose'),(4.18,'wheels'),(5.36,'sky'),(6.54,'cars'),(8.45,'roofs'),(10.42,'clock'),(12.1,'float'),
 (13.56,'twins'),(15.02,'sister'),(16.24,'count'),(17.54,'twice'),(19.2,'reply'),(21.39,'us'),
 (23.24,'cake'),(25.71,'brake'),(27.45,'freeze'),(29.18,'rush'),(30.89,'lost'),(33.04,'nobed'),(35.98,'mum'),(37.45,'plate'),(39.34,'stare'),
 (42.14,'years'),(43.55,'vigil'),(45.05,'speed'),(46.87,'watch'),(49.14,'endcar'),(50.67,'thirteen'),(52.01,'pane'),(53.65,'shade'),(56.02,'turn'),(57.19,'return'),
 (59.86,'open'),(61.64,'gap'),(63.1,'torch'),(64.32,'leap'),(65.64,'hall'),(68.8,'brass'),(71.68,'walk'),(73.77,'find'),(75.34,'stars'),(77.16,'know'),(78.66,'stick'),
 (80.64,'reveal'),(82.68,'cap'),(85.31,'unaged'),(87.53,'confess'),(90.46,'listen'),(92.01,'speak'),(94.62,'static'),(97.04,'pa'),(99.11,'alarm'),
 (101.08,'home'),(103.34,'look'),(104.87,'bake'),(107.98,'nine'),(109.75,'run'),(111.66,'slices'),(113.67,'grab'),(115.9,'warn'),(118.2,'dont'),
 (119.92,'boy'),(121.34,'eyes'),(123.04,'tap'),(125.26,'hold'),(127.22,'still'),(129.42,'behind'),(131.62,'shadow'),(134.81,'black')]
starts=[a for a,n in edit]+[T]
towns='air nose wheels sky cars roofs float brake rush years speed endcar thirteen home'.split()
bunks='clock twins sister count twice reply us freeze lost vigil watch turn return stick boy eyes tap'.split()
rail='reveal cap unaged confess listen speak alarm look grab warn dont hold still behind shadow'.split()
hallway='hall brass walk find stars know'.split()
def which(n):
 if n in ['twice','reply','return']:return 'glass'
 if n in ['boy','eyes','tap','watch','turn','sister','us']:return 'clear'
 if n in ('float','years'):return 'bed' if n=='float' else 'day'
 if n in towns:return n if n in ('home','years') else 'town'
 if n in bunks:return 'bed'
 if n in rail:return 'rail'
 if n in hallway:return 'hall'
 if n in ('brake','shade','pane','open','gap','torch','leap'):return 'balcony'
 if n in ('cake','mum','plate','stare','bake','nine'):return 'kitchen'
 if n in ('run','slices'):return 'stairs'
 if n in ('static','pa'):return 'speaker'
 if n=='nobed':return 'day'
 return 'black'
@lru_cache(None)
def fixed(k):
 d=Batch()
 if k in ('town','home','years'):
  town(d,k!='years')
  if k=='home':house(d,0,0,8,2.04,'ffcc93','c42f4f',True,True)
 if k in ['day','kitchen','bed','rail']:room(d,k)
 if k in ['glass','clear']:
  room(d,'glass')
  if k=='glass':
   for ty in d.data:d.data[ty]=[r for r in d.data[ty] if abs(r[0])<2.24 or r[2]<-2.73 or r[2]>-1.19]
 if k in ['balcony','hall','stairs','speaker']:{'balcony':balcony,'hall':corridor,'stairs':stairs,'speaker':speaker}[k](d)
 return d.freeze()
def caption(t):
 i=bisect.bisect_right(wts,t)-1
 w,a,e=words[max(0,i)]
 if i<0 or t>e+.298:return '',0
 u=(t-a)*60
 k=float(np.interp(u,[0,1,2,3,4,5,6,7],[.18,1.17,1.27,.96,.89,.98,1.028,1.]))
 return w,k
def pulse(t,marks,w=.075):return sum(exp(-((t-m)/w)**2) for m in marks)
def make(t):
 idx=bisect.bisect_right(starts,t)-1
 a,n=edit[idx];k=which(n);dt=t-a
 u=lim(dt/(starts[idx+1]-a));f=.52*u+.48*smooth(u)
 d=Batch();q=d.q;ba=d.ball;b=d.b;cy=d.cyl
 fade=1;flash=0
 day=n in ['nobed','mum','plate','stare','years','stick']
 style=dict(day=float(day),amb=(.43,.55,.84),key=(.41,.56,.76),sun=(-.55,.84,.365),fog=(.055,.16,.463),mist=.006,rad=18)
 if day:style.update(amb=(.765,.766,.784),key=(.73,.581,.445),fog=(.76,.862,1.0))
 def light(j,pos,c):style['L'+str(j)]=pos;style['C'+str(j)]=c
 camera=None
 def cam(e,p,fov=55,e2=None,p2=None,zoom=0):
  nonlocal camera
  camera=(mix(e,e2,f) if e2 is not None else V(*e),mix(p,p2,f) if p2 is not None else V(*p),fov+zoom*f)
 cam((0,2,6),(0,1.3,0))
 def person1(x,y,z,who='max',**kw):person(d,x,y,z,who,t,**kw)
 def close(x,y,z,dist,angle=.0,drop=.18,push=.22,v=55):
  cam((x+angle,y+.126,z+dist),(x,y-drop,z),v,(x+angle*.47,y-.033,z+dist-push))
 if k in ('kitchen','day','bed','rail','stairs','glass','clear'):
  style.update(rad=6,mist=.005,amb=(.62,.626,.76) if day else (.39,.393,.58))
  light(0,(-2.39,3.31,2.34),(1.74,1.096,.61) if not day else (1.41,1.063,.76))
  light(1,(2.61,2.96,-1.844),(.45,.85,1.79) if not day else (1.36,1.07,.78))
  light(2,(.109,2.582,3.824),(.76,.706,.65))
  if k in ('bed','rail','day'):spark(d,t,31,4,.31,-1)
 if k in ['town','years','home']:
  style.update(rad=36,mist=.0072,amb=(.457,.524,.822) if not day else (.82,.78,.73))
  light(0,(1,12,3),(3.72,1.20,.84))
  if n=='air':
   x=-4+5.02*dt
   stream(d,x,17.356,0,8);spark(d,t,120,17,2,3)
   cam((18,16.16,22),(-2,13.41,0),61,(20.8,14.93,13.2),(5.78,15.372,0),-1)
  if n=='nose':
   x=6.37+7.63*dt
   stream(d,x,17.356,0,6)
   cam((x+13.9,16.91,8.35),(x+3.99,19.72,0),53,(x+12.36,19.21,1.85),(x+4.25,19.284,0))
   light(1,(x+8.44,19.9,3.77),(2.7,1.8,1.45))
  if n=='wheels':
   stream(d,3+8*dt,15,0,3);cam((3,11,4),(1,14.4,1),67,(-.9,10.53,4.4))
  if n=='sky':
   stream(d,13+9*dt,14,-4,6);cam((-.78,2.41,9.18),(2.44,12.084,-4.45),65,(.048,3.65,8.72),(-2.1,13.56,-4));spark(d,t,90,9,2,2)
  if n=='cars':
   x=6+11*dt;stream(d,x,13.28,0,7);cam((18,18.12,9),(4,11,0),62,(22,14.4,7),(11,12.8,0))
  if n=='roofs':
   stream(d,4+11*dt,10,-2,7);cam((-7,20,14),(1,9.5,-2),60,(-12,15,11),(-1,9.5,-2))
  if n=='float':
   stream(d,13+6*dt,15,-1,7);cam((-10,3,10),(-5,13,-1),70,(-7,6,11),(-5,14,-1))
  if n=='brake':
   x=8.27-7.56*(1-smooth(dt/1.097));stream(d,x,10.23,4,4)
   house(d,0,0,8,1.81,'ffeed5','1958b8',True,True)
   cam((-6.031,5.69,26),(0,7.99,9),57,(1.863,5.479,24.81),(.27,7.736,8.643))
   light(0,(-.2,8.4,13),(8.12,4.185,1.982));spark(d,t,50,7,8,2)
  if n=='rush':
   stream(d,2+13*dt,10,0,3,10);cam((2,10.28,7),(-1,11.47,1),66,(-1,9,5.7));flash=.38*smooth((u-.73)/.27)
  if n=='years':
   style['day']=.5+.5*cos(4*pi*u)
   style['fog']=tuple(mix((.16,.29,.58),(.76,.861,1),style['day']))
   style['amb']=tuple(mix((.246,.377,.605),(.88,.94,.96),style['day']))
   cam((1,16,27),(0,5,-3),57,(2.89,15,13))
  if n=='speed':
   x=9+17*dt;stream(d,x,9.36,0,5,8);cam((5,10.4,6),(1,10.73,1),64,(2,12,5.3))
  if n=='endcar':
   x=-4.6+5*smooth(u)
   stream(d,x+22.42,10,0,3,11);cam((-12,8,14),(-3,11,0),59,(-7,11.1,10),(.1,11.73,0))
  if n=='thirteen':
   car(d,0,10,0);cam((1.28,12.74,6.121),(0,13.129,1.642),48,(.018,13.18,5.138),(0,13.251,1.64))
   light(1,(0,14,4),(2.7,1.8,1.5))
  if n=='home':
   cam((-3.29,5.32,29.79),(0,5.407,10.494),48,(-.411,4.694,19.34),(0,4.542,11.89))
   light(1,(-1.3,6.89,14.61),(2.07,1.16,.672))
  if n not in ('home','years','thirteen'):
   spark(d,t,92,12,5,1)
 if k in ['bed','day','glass','clear']:
  if n in ('clock','float'):
   stream(d,4.6+(t-10.42)*8,1.858,-8.36,6)
   if n=='clock':
    cam((2.51,2.036,1.378),(1.744,2.054,-1.86),56,(1.92,1.84,1.213),(1.844,1.916,-1.875))
   else:cam((1.92,1.84,1.213),(1.844,1.916,-1.875),56,(1.255,2.116,1.43),(1.691,2.096,-2.33))
   light(1,(1.91,2.546,-1.11),(.872,.417,.107))

  if n in ('twins','sister','count','us','freeze','lost','vigil','watch','years','turn','nobed'):
   if n not in ('lost','nobed','years'):
    x=(6.1+8.23*(t-13.56))%32 if n!='freeze' else 8.325
    stream(d,x,1.887,-8.414,5,1 if t<42 else 8)
    light(1,(-.688,2.67,-2.89),(1.969,1.014,.385))
   if n in ('twins','sister','count','us','freeze'):
    spin=smooth((t-21.39)/.773) if n=='us' else 0
    person1(-.65,.077,-1.277,'jun',yaw=pi-.71*spin,look=-.213-.371*spin+.112*sin(t*3.05),mood=-1,arm=.181,other=.138,nod=-.157,turn=.052*cos(t*2.046))
    person1(.559,.078,-1.231,'kid',yaw=pi+.817*spin,look=.082+.419*spin+.11*sin(t*2.54),arm=.142,other=.241+(1.518*smooth((t-15.17)/1.121) if n in ('count','sister') else 0),nod=-.143,mood=-1)
    if n=='twins':cam((-.819,1.622,4.58),(0,1.98,-1.286),60,(.197,1.548,3.269),(0,1.937,-1.88))
    if n=='sister':cam((.391,2.317,-2.592),(-.672,1.831,-1.321),67,(.374,2.035,-2.713),(-.65,1.833,-1.234))
    if n=='count':cam((.994,1.34,2.329),(.036,2.083,-1.79),72,(.631,1.427,2.016),(-.086,2.244,-2.337))
    if n=='us':cam((-.143,1.974,-3.665),(-.123,1.675,-1.194),81,(.068,1.782,-3.481),(.046,1.672,-1.28),1)
    if n=='freeze':cam((-.46,1.798,3.803),(0,1.996,-1.625),59,(.003,1.829,3.526));light(1,(0,2.1,-2.689),(2.231,1.435,.67))
   if n=='lost':
    person1(.407,.079,-.985,'kid',yaw=pi+1.967*smooth(dt/1.207),look=.251*sin(t*3),mood=1.78,arm=.474,other=.15)
    cam((-.517,1.892,1.899),(.132,1.57,-1.07),61,(-.055,1.573,3.743),(-.256,1.633,-1.266));flash=.34*exp(-dt*8)
    for j in range(39):
     r=random.Random(80+j);v=r.uniform(.019,.065)*(1-u);q(-.651+r.uniform(-.46,.46)*(1+u),.27+r.random()*1.894+1.371*u,-1.281+r.random()*.632,v,v,v,'ffd268',2)
   if n=='nobed':
    person1(1.108,.076,.579,'kid',yaw=-1.337,mood=1.756,nod=.224)
    cam((-.16,3.334,6.617),(.202,1.384,-.568),71,(-.393,2.78,5.831),(.136,1.33,-.199))
   if n=='years':
    h=.5+.5*cos(pi*5*u);style['day']=h;style['fog']=tuple(mix((.068,.144,.397),(.756,.843,1),h))
    style['amb']=tuple(mix((.302,.317,.531),(.826,.81,.77),h))
    light(0,(-1.,2.363,1.428),tuple(mix((.641,.373,.231),(1.917,1.765,1.284),h)))
    cam((.41,1.758,3.808),(-.139,2.057,-1.177),61,(.116,1.947,3.346))
   if n=='vigil':
    person1(-.139,.072,-1.11,yaw=pi,nod=-.14,look=.19*cos(t*2.3))
    cam((.116,1.947,3.346),(-.139,2.057,-1.177),61,(.927,2.116,2.341),(-.046,2.192,-1.161))
   if n in ['watch','turn']:
    person1(-.325,.072,-.617,yaw=pi-.227,look=-.253+.259*cos(2.05*dt),mood=1.61 if n=='turn' else .28,nod=-.112)
    if n=='watch':cam((.992,1.948,-2.562),(-.28,2.017,-.613),56,(.159,2.232,-2.549))
    else:cam((.085,2.216,-2.575),(-.33,2.138,-.616),61,(.437,2.22,-2.524))
  if n in ('twice','reply','return','tap','eyes','boy'):
   name={'twice':'jun','return':'max'}.get(n,'kid')
   sc={'jun':.84,'max':1.,'kid':.82}[name];flip=1 if n in ('twice','tap','eyes','boy') else -1
   marks={'twice':[18.13,18.52],'reply':[19.826,20.1,20.4],'return':[58.693,59.033,59.371],'tap':[124.411,124.866]}.get(n,[])
   P=pulse(t,marks,.084)
   strength=smooth(dt/.426)
   lift=1.023*strength+.395*P+.167
   plane=-2.773;zc=plane+sc*.865
   E=Batch()
   def actor(B):
    person(B,0,.073,zc,name,t,yaw=pi,look=-flip*(.237 if marks else .384*(1-smooth(dt/.824))),arm=lift if flip==1 else .17,other=lift if flip==-1 else .17,reach=.139,mood=-.61 if t<28 else .728,nod=-.011,steady=True)
   actor(d)
   if n in ('boy','eyes','tap'):
    for j in [-1,1]:b(j*.862,1.63,plane,.139,3.16,.182,'612b15',-1)
    b(0,.804,plane,1.826,.147,.24,'5b3214',-1)
    for i in range(13):
     xx=.122*(i-6);ba(xx,.743,plane-.146,.205,.18,.186,'2d8f17',-2);ba(xx,.84,plane-.176,.134,.157,.151,'ec091c')
    if n=='boy':cam((.33,1.832,-6.775),(0,1.558,-2.381),51,(.118,1.782,-5.867))
    elif n=='eyes':cam((.073,1.938,-4.218),(0,1.772,-2.16),51,(-.11,1.923,-3.954))
    else:cam((1.124,1.808,-4.006),(.25,1.638,-2.396),63,(.661,1.789,-3.947))
    light(1,(1.126,2.565,-3.568),(1.635,1.022,.484))
   else:
    actor(E)
    for mesh,rows in E.data.items():
     for row in rows:
      u0=list(row);u0[2]=2*plane-u0[2]
      for z0 in (8,11,14):u0[z0]*=-1
      u0[15:18]=[row[15]*.41+.034,row[16]*.617+.073,row[17]*.744+.144]
      d.data[mesh].append(tuple(u0))
    q(0,2.296,-4.772,10.34,5.874,.06,'1e386e',.756)
    for j in range(4):q(-.257+j*.029,2.296,plane,.013,5.162,.012,'819fc5',.731,az=.127)
    yy=sc*1.961
    cam((flip*2.799,yy+.273,plane+.546),(.155*flip,yy-.051,plane+.027),57,(flip*2.675,yy+.164,plane+.423),(.231*flip,yy-.032,plane+.004))
    light(1,(.08,2.46,plane+.109),(1.342,.626,.192))
    light(2,(flip*1.488,2.639,plane-1.315),(.162,.426,.931))
   flash=.046*P
  if n=='stick':
   q(0,2,-.234,4.04,4.48,.222,'0a5b5f')
   b(0,2.722,-.092,.981,.553,.102,brass);digits(d,0,2.722,-.018,14,.366,'ffe791',1.17)
   for j in [-1,1]:d.star(j*.335,2.093+.177*j,-.039+.211*(1-smooth(u*2.6))*(j>0),.539,.534,.079,'ffcf36',1.101,az=j*.39)
   b(.994,.244,.461,1.035,.459,.832,'763a18',-1);person1(.994,.473,.488,'kid',yaw=pi,other=2.384+.114*sin(pi*u)-.651*smooth((u-.61)/.353),nod=-.161,reach=-.166)
   cam((-1.67,2.191,2.426),(-.17,2.089,.102),67,(-1.137,2.211,2.165))
 if k=='kitchen':
  if n in ['mum','stare','plate']:
   person1(.069,0,-.05,'mom',other=.27+sin(t*4.6)*.103,arm=.75+.35*sin(3*t),mood=.891,look=-.108,talk=.46+.381*sin(t*24))
   cy(0,1.224,2.009,1.041,.102,1.041,'eb7a66');cy(0,1.281,2.009,.942,.027,.942,white)
   if n=='mum':cam((2.246,3.082,5.566),(0,1.744,1.062),65,(1.689,2.971,4.945))
   if n=='plate':cam((-2.296,4.872,1.403),(0,1.26,1.548),64,(-1.628,3.438,1.871),(0,1.266,1.987),zoom=-2)
   if n=='stare':close(.061,2.189,0,2.986,-.49,.118,.424,56)
  else:
   cy0=1.177+(.133*(1-smooth((t-105.565)/1.54)) if n=='bake' else 0)
   cake(d,-.169,cy0,1.39,t,.787);light(1,(0,2.484,1.74),(.801,.538,.146))
   if n=='cake':
    person1(.116,.369,.17,'kid',mood=-1 if u<.66 else 1.74,nod=.065-.196*smooth((u-.528)/.372),look=.558*smooth((u-.59)/.353))
    cam((-.566,2.716,4.578),(.071,1.883,.807),52,(.154,2.541,4.138),(.104,1.976,.755))
   if n=='bake':
    person1(-.143,.036,.369,'mom',arm=1.352-.279*f,other=1.352-.279*f,mood=-1,nod=.156)
    cam((.517,3.144,5.648),(-.111,1.851,.877),55,(-.426,2.786,4.831))
   if n=='nine':
    light(1,(0,2.484,1.74),(.159,.066,.018))
    cam((-.169,3.472,1.986),(-.169,1.726,1.415),75,(-.169,3.349,1.536),(-.169,1.737,1.393),-3)

 if k=='balcony':
  style.update(rad=8,mist=.019)
  o=smooth((t-60.363)/.9);car(d,0,.436,-4.782,13,o);spark(d,t,104,6,-.57,-2)
  light(0,(-.435,3.639,-1.431),(1.182,.832,.51))
  light(1,(1.647,2.72,1.9),(.141,.327,.514))
  light(2,(.03,1.72,-2.816),tuple(mix((.1,.897,1.3),(1.558,.929,.327),o)))
  if n=='pane':cam((-4.426,1.766,.864),(-2.552,2.42,-3.118),64,(-2.518,2.56,-.261))
  if n in ['pane','shade']:
   # a soft amber pane behind a rising, block-shaped shadow
   q(-2.54,2.349,-3.076,1.232,1.259,.016,'ffab34',1.079)
   for j in [-1,1]:q(-2.54+j*.565,2.349,-3.05,.042,1.258,.013,'da7415',.891)
   P=pulse(t,[55.064,55.52],.079)
   v=smooth((t-53.239)/1.445)
   with d.pose(-2.544+.187*(1-v),1.312+.977*v+.038*P,-3.045+.035*P,az=-.189+.128*P):
    stem=max(.0,1.312+.977*v+.038*P-1.911)
    if stem>.01:b(0,-.162-stem*.5,0,.247,stem,.032,'5c2f23',.882)
    palm=max(0.,min(.449,1.312+.977*v+.038*P+.269-1.741))
    if palm>.012:b(0,.269-.5*palm,.013,.361,palm,.025,'3a1b16',.91)
   for j in range(3):q(-2.938+.036*j,2.367,-2.961,.016,1.19,.014,'ffda75',.746,az=-.19)
  if n=='shade':
   P=pulse(t,[55.064,55.52],.104)
   cam((-2.822,2.68,-.73),(-2.529,2.296,-3.11),53,(-2.533,2.311,-1.033))
   flash=.101*P
   for m in [55.064,55.52]:
    r=(t-m)*1.15
    if 0<r<.48:
     for j in range(28):q(-2.534+r*sin(.2244*j),2.374+r*cos(.2244*j),-2.973,.013,.013,.012,'efffff',1.7)
  if n=='open':cam((.415,2.063,3.394),(0,2.292,-3.07),64,(0,1.886,1.656));flash=.094*pulse(t,[61.203],.265)
  if n=='gap':
   person1(.16,.01,.636,yaw=pi,look=.227,nod=-.175)
   cam((2.69,4.237,3.471),(0,1.366,-1.512),65,(1.817,3.867,3.104))
  if n=='torch':
   # Grip closes around the torch on the balcony chest.
   g=smooth((dt-.484)/.674)
   b(.16,.376,.37,2.249,.686,1.302,'71361a',-1)
   b(.16,.759,.37,2.348,.127,1.358,'9c4c20',-1)
   for i,col in enumerate(['a71e1e','173470']):
    b(-.549,.914+i*.191,.349,.773,.189,.683,col,yaw=.064*i)
    q(-.549,.911+i*.191,.698,.723,.11,.045,white)
   with d.pose(.283,.985+.527*g,.542-.095*g,ax=-.174*g,az=.124*g):
    with d.pose(yaw=-.621):
     cy(0,0,0,.227,.849,.227,ink,ax=pi/2)
     cy(0,0,.284,.345,.274,.345,brass,ax=pi/2)
     cy(0,0,.429,.278,.027,.278,'ffefa1' if t>=63.94 else '807c6b',2.24 if t>=63.94 else 0,ax=pi/2)
    with d.pose(.019,.146+.624*(1-smooth(dt/.529)),.04,az=-.553):
     b(0,0,0,.323,.356,.39,'ffbf94')
     b(0,.622,0,.359,.912,.445,'1134c3')
     for j in range(2):b(0,.208+j*.106,0,.371,.055,.455,white)
   cam((.156,1.921,2.437),(.236,1.193,.507),57,(-.192,1.653,2.033),(.173,1.441,.62))
   light(0,(-.533,2.186,1.891),(1.372,.817,.53))
   flash=.139*pulse(t,[63.961],.074)
  if n=='leap':
   U=lim((u-.191)/.807);jump=4*U*(1-U)
   z=.024-3.061*U;y=.718*U+1.087*jump
   lean=.386*pulse(u,[.161],.124)+.145*jump
   person1(0,y,z,yaw=pi,prop='light',jump=.871*jump,lean=lean,arm=.594,other=.751,nod=-.237)
   cam((5.998,2.098,-1.47),(0,1.794,-1.19),66,(5.477,2.048,-1.451),(0,1.971,-1.782))
   light(0,(3.857,3.054,-.243),(1.493,.91,.553))
   flash=.158*smooth((u-.923)/.077)
 if k=='hall':
  style.update(amb=(.456,.338,.511),key=(.38,.41,.69),mist=.032,fog=(.369,.107,.231),rad=5)
  light(0,(0,3.29,-.24),(1.822,1.186,.527));light(1,(0,2.84,-5.044),(1.72,.686,.377));light(2,(-.36,2.139,3.827),(.872,.612,.929))
  if n=='hall':
   H=smooth((dt-.418)/2.683)
   z=5.859-.339*smooth(dt/.341)
   person1(.006,.039+.117*exp(-dt*16),z,yaw=pi,prop='light',arm=.277,other=.827,jump=.294*exp(-dt*5),lean=.306*pulse(dt,[.136],.137))
   camera=(mix((1.097,.344,6.884),(-.568,1.982,9.728),H),mix((.102,.298,5.691),(0,1.519,3.463),H),53+19*H)
   light(2,(1.721,1.849,4.372),(1.846,1.233,.758))
   flash=.159*exp(-10*dt)
   spark(d,t,71,4,.13,3,True)
  if n=='brass':
   cam((-1.239,1.763,5.427),(2.047,1.983,4),61,(.131,2.82,4.087),(2.02,3.129,4))
   light(1,(2.66,2.022,4.728),(3.654,2.104,1.038))
  if n=='walk':
   z=5.64-5.147*u;person1(0,.042,z,yaw=pi,walk=1,other=.94,prop='light',look=-.441)
   cam((-.621,1.278,z+3.49),(0,1.504,z-.417),75)
  if n=='find':
   person1(-.492,.041,.447,yaw=1.802,prop='light',other=1.083,look=-.18)
   cam((-1.49,1.964,2.305),(1.399,1.9,.33),68,(-1.022,2.218,1.378),(1.914,2.062,0))
  if n=='stars':
   cam((-.813,2.614,.47),(2.108,2.349,0),58,(.188,2.231,.068),(2.108,2.299,0))
   light(0,(1.621,2.762-.864*f,.282-.529*f),(1.716,1.311,.604))
  if n=='know':
   person1(0,.042,.053,yaw=1.471,look=-.168,nod=-.18,mood=1.783,prop='light',other=.86)
   cam((1.637,2.239,1.391),(0,2.022,.057),55,(1.587,2.17,.726))
 if k=='rail':
  if n in ['reveal','cap','unaged','confess','listen','speak']:
   speaking=n=='speak'
   person1(-1.98,.361,1.687,'jun',sit=True,yaw=.426 if n in ['confess','listen','speak'] else .193,arm=.281+(.336 if speaking else 0),other=.25,look=.282*sin(t*1.68),nod=-.045,mood=-1 if t<85 else .628,talk=.519+.473*sin(t*27) if speaking else 0,turn=.147*sin(t*1.313))
   light(2,(-1.53,2.248,3.978),(1.146,.784,.519))
   if n=='reveal':
    cam((-.441,1.724,6.562),(-1.68,1.585,1.144),58,(-1.761,2.165,5.739),(-1.95,1.577,1.675))
    for i in [-1,1]:q(-.435+i*(.559+1.962*smooth(dt/.58)),2,5.321,1.112,4.5,.11,'234460')
   if n=='cap':close(-1.98,2.285,1.72,2.786,.797,-.06,.467,59)
   if n=='unaged':close(-1.98,2.19,1.7,2.224,-.08,.106,.32,57)
   if n in ('confess','listen','speak'):
    person1(-.277,.074,1.968,yaw=-1.315,arm=.414+.327*sin(3.418*t),other=.328,mood=1 if n!='speak' else 1.685,look=-.079,talk=.428+.381*sin(27*t) if n=='confess' else 0,lean=.282,nod=-.041)
   if n=='confess':
    cam((-2.118,2.27,4.087),(-.452,1.856,1.944),57,(-1.633,2.137,3.77))
   if n=='listen':cam((-1.088,2.141,5.953),(-1.177,1.826,1.742),67,(-1.48,2.169,5.598))
   if n=='speak':cam((-1.048,2.217,3.891),(-1.98,2.055,1.664),56,(-.791,2.184,3.517))
  if n=='alarm':
   light(0,(0,3,1),(2.8,.023,.012));style['amb']=(.841,.153,.206)
   for j in [-1,1]:person1(j*.736,.076,.381,'jun' if j<0 else 'max',mood=1.83,nod=-.232,look=.351*sin(t*4))
   cam((-.597,1.284,4.739),(0,1.71,.392),62,(.488,1.638,4.446))
  if n=='look':
   for j in [-1,1]:person1(j*.731,.066,-.83,'jun' if j==-1 else 'max',yaw=pi,nod=.127)
   house(d,0,-2.619,-14,1.322,'f4b26e','d12f3c',True,True)
   cam((.02,2.639,3.691),(0,2.487,-2.66),67,(.012,2.826,.874),(0,2.184,-2.87))
  if n in ['grab','hold','warn','dont','still','behind','shadow']:
   grab=smooth((t-113.747)/.704)
   for j in [-1,1]:
    # Characters face each other, joining both hands.
    ang=-j*1.566
    who='jun' if j<0 else 'max'
    person1(j*(1.196-.462*grab),.074,.522,who,yaw=ang,arm=(1.367-.179*j)*grab,other=(1.367-.179*j)*grab,reach=.147,look=j*(.712 if t>119.55 else .34),nod=-.092 if j<0 else .083,mood=1.13 if t<130 else 1.65,talk=.513+.35*cos(t*28) if j<0 and n in ['warn','dont'] else 0)
   if n=='grab':cam((.17,2.842,4.513),(0,1.44,.526),63,(0,1.537,3.11),(0,1.224,.531))
   if n=='warn':cam((.385,1.984,2.521),(-.727,1.73,.522),54,(.118,1.855,2.362))
   if n=='dont':cam((.025,1.879,2.341),(-.717,1.806,.522),57,(-.108,1.942,2.082))
   if n=='hold':cam((.025,2.958,1.584),(0,1.394,.51),61,(.003,3.063,1.021))
   if n=='still':cam((.157,1.986,4.612),(0,1.53,.533),65,(-.126,1.719,4.058))
   if n in ['behind','shadow']:
    q(1.418,2.128,-.464,2.674,4.189,.147,'3292ad',.847 if n=='behind' else 1.102)
    q(.289,2.302,-.289,.121,3.89,.124,'39231b')
    for i in range(3):q(.603+i*.038,2.228,-.358,.019,3.695,.033,'76cbe3',.521,az=-.137)
    for v in [.171,3.891]:q(1.415,v,-.287,2.619,.119,.149,'70442a')
   if n=='behind':
    cam((-.12,2.161,3.324),(.789,2.104,.49),55,(.655,2.229,3.073),(.937,2.093,.451))
    light(0,(-2,2.95,1.3),(.71,.486,.604))
   if n=='shadow':
    # The hand behind his head forms a third answer.
    P=pulse(t,[133.705,134.068,134.445],.068)
    style['amb']=(.159,.229,.439);light(0,(-1.371,2.804,2.28),(.624,.591,.617));light(2,(2.092,2.51,-.013),(.29,.941,1.326))
    lift=smooth((dt-.134)/1.326)
    with d.pose(1.991+.243*(1-lift)-P*.066,.187+1.943*lift,-.243+.07*P,az=.102):
     b(0,-1.119,0,.256,2.021,.206,'080922');b(0,0,0,.422,.483,.241,'100d26')
     for j in range(4):
      h=.392+.146*sin(j*1.221);theta=(1.52-j)*.232
      b(-.164+j*.111-.5*h*sin(theta),.19+.5*h*cos(theta),0,.068,h,.119,'070618',az=theta)
      b(-.164+j*.111-h*sin(theta),.186+h*cos(theta),0,.071,.128,.118,'070618',az=theta+.244)
     b(-.264,.059,0,.112,.337,.137,'100a20',az=.781)
    cam((.628,2.246,4.33),(1.211,2.132,.248),53,(.899,2.225,4.091),(1.328,2.193,.218))
    flash=.069*P
    for at0 in [133.705,134.068,134.445]:
     R=(t-at0)*1.064
     if 0<R<.362:
      for a in range(39):q(1.919+R*sin(a*.1611),2.244+R*cos(a*.1611),-.362,.016,.015,.014,'74dbef',1.4)
 if k=='speaker':
  style.update(amb=(.884,.226,.297),rad=4)
  p=.5+.5*sin(t*6)
  light(0,(0,2.04,.29),(2.151,.363,.169));light(1,(0,3.31,-.331),(.993,.157,.191))
  if n=='static':
   cam((-1.199,1.441,3.31),(0,2.143,-1.745),63,(.19,2.528,1.784),(0,2.297,-1.692))
   for j in range(11):q(-1.148+.226*j,1.14,-1.619,.132,.071+.468*pulse(t,[95.813,95.944,96.22],.093)*abs(sin(38*t+j)),.081,'fff67c',1.87)
  else:
   digits(d,0,1.122,-1.604,14,.613,'ffecb5',2.051)
   for j in [-1,1]:ba(j*.998,1.117,-1.621,.184,.184,.169,'ff2322',1.5+p)
   cam((.022,1.741,2.875),(0,1.943,-1.721),64,(.012,1.832,1.657),(0,1.597,-1.759))
  flash=.047*p
 if k=='stairs':
  z=-2.849+(t-109.749)*1.806;y=z*.481+.087
  person1(0,y,z,'kid',walk=.714,arm=1.363,other=1.363,prop='cake',mood=-1)
  light(0,(-1.198,y+3,z+2.241),(1.437,.946,.517))
  if n=='run':cam((.397,y+1.328,z-3.927),(0,y+1.169,z),58,(-.476,y+1.294,z-3.448))
  else:cam((-.728,y+2.07,z+3.657),(0,y+1.279,z+.42),61,(.091,y+2.101,z+3.251))
 if n=='black':fade=0
 return fixed(k),d.freeze(),camera,style,t,*caption(t),fade,flash
