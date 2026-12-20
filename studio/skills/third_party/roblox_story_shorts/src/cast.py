from engine import *
ink='141725';dark='2c1113';white='ffefd9';gold='ffb720';brass='b86b29';red='cb1223';blue='174bcc'
def person(d,x,y,z,who,t,yaw=0,walk=0,arm=0,other=0,look=0,nod=0,mood=0,talk=0,sit=False,prop='',reach=0,turn=0,jump=0,lean=0,steady=False):
 girl=who=='jun';kid=who=='kid';mom=who=='mom';teen=who=='max'
 s=.82 if kid else .84 if girl else 1.04 if mom else 1.
 skin='ffbf94';hair='572413' if girl else '4e2114' if mom else '42150b'
 coat='cc0735' if girl else '51b4aa' if mom else '3684e5' if kid else '123dd3'
 pants='542718' if girl else '192349'
 shoe='ffbc14' if girl else '2a1823' if mom else 'd70c16'
 phase=sin(t*10.9)
 bob=abs(phase)*.06*walk+(.0 if steady else .008*sin(t*3.9))
 b=d.b;q=d.q;ba=d.ball;cy=d.cyl
 with d.pose(x,y+bob*s,z,yaw,scale=s):
  for side in (-1,1):
   with d.pose(side*.211,.90,0,ax=(-1.48 if sit else side*(.682*phase*walk+1.03*jump))):
    b(0,-.347,0,.405,.715,.46,pants)
    b(0,-.63,0,.411,.126,.471,'3d221b' if girl else '111933')
    b(0,-.762,.055,.409,.212,.586,shoe)
    b(0,-.865,.055,.418,.09,.603,white if kid or teen else '53261a' if girl else ink)
    b(0,-.694,.289,.376,.109,.188,shoe)
    if teen or kid:
     for k in range(2):q(0,-.621-.018*k,.26+.076*k,.249,.022,.061,white)
    if girl:b(0,-.638,.004,.435,.074,.487,'ffae08')
  with d.pose(0,.90,0,ax=.099*walk+lean,az=.018*cos(t*4.2) if not steady else 0):
   b(0,.40,0,.844,.859,.482,coat)
   if girl or kid:
    b(0,.441,0,.85,.184,.491,'fff0d6' if girl else 'f1f4ff')
    b(0,.001,0,.858,.102,.501,'99072b' if girl else '2860c3')
    if girl:
     for k in range(14):q((k-6.5)*.061,.001,.25,.024,.092,.009,'bd103a')
     cy(0,.829,0,.57,.117,.53,'ad0e2b')
    else:d.star(.247,.612,.262,.211,.211,.039,gold,.22,az=.11)
   if mom:
    b(0,.266,.25,.669,.679,.044,'ffe8b5')
    b(0,.125,0,.901,.102,.611,'ffdfa3')
    b(0,-.079,.284,.881,.569,.043,'ffeaba')
    b(0,-.046,.314,.392,.225,.041,'ffda92')
    for sg in [-1,1]:b(.26*sg,.637,0,.098,.439,.519,'ffedc5',az=-sg*.124)
   if teen:
    b(0,.387,.252,.211,.806,.026,white)
    b(0,.793,-.145,.716,.164,.39,'102d92')
    b(0,.371,-.366,.727,.862,.31,'763519');b(0,.528,-.547,.701,.349,.115,'91411e')
    b(0,.319,-.613,.13,.139,.07,'ffc03b',.23)
    b(0,.843,-.405,.233,.055,.069,'763519')
    for sg in [-1,1]:
     b(sg*.307,.605,0,.091,.471,.57,'854120')
     b(sg*.116,.387,.273,.029,.8,.02,ink)
     b(sg*.119,.751,.293,.042,.092,.018,'c3bfbc')
     b(.255*sg,.163,.253,.042,.203,.024,white,az=sg*.549)
     b(.27*sg,.034,.25,.291,.048,.026,white)
    d.star(.216,.553,.296,.198,.198,.038,gold,.35,az=.089)
   for side in (-1,1):
    lift=(arm if side==-1 else other)+(phase*side*.599*walk if prop!='cake' else 0)+jump*side*.77
    with d.pose(.591*side,.705,0,ax=-lift,az=side*(.103-reach)):
     b(0,-.132 if kid else -.199,0,.326,.463 if kid else .669,.451,coat)
     if kid:b(0,-.306,0,.34,.046,.459,'2264c9')
     if girl:
      b(0,-.494,0,.342,.105,.466,'940323')
      for j in range(7):q(.047*(j-3),-.493,.236,.015,.093,.012,'cd1438')
     if teen:
      for h in [-.403,-.501]:b(0,h,0,.337,.055,.469,white)
     if mom:b(0,-.478,0,.34,.125,.463,'369687')
     b(0,-.593 if kid else -.679,0,.317,.51 if kid else .314,.423,skin)
     if side==1 and prop=='light':
      cy(0,-.79,0,.183,.7,.183,ink);cy(0,-1.049,0,.284,.219,.284,'ad6630');cy(0,-1.171,0,.245,.052,.245,'ffec9e',2.48)
     if prop=='cake':
      with d.pose(0,-.849,.251,ax=lift):
       cy(0,0,0,.647,.047,.647,white)
       for j,col in enumerate(['e99437','fff4bf','e99437','ffe7c9']):b(0,.065+.066*j,0,.283,.07,.343,col)
       ba(.033,.324,.024,.109,.109,.109,red)
   cy(0,.872,0,.393,.235,.391,skin)
   with d.pose(0,1.273,0,look+.034*sin(t*2.137),nod+.021*cos(t*3.4),turn):
    b(0,0,0,.799,.744,.738,skin)
    b(0,.314,-.035,.846,.25,.821,hair)
    b(0,.044,-.321,.841,.587,.24,hair)
    for sg in [-1,1]:
     b(sg*.387,.133,-.069,.101,.386,.644,hair)
     b(sg*.403,.067,.217,.052,.274,.064,hair)
     if girl:
      for j in range(4):b(sg*(.417+.017*j),-.021,.257-.188*j,.161,.714,.213,['732d14','562415','7b3215','481b0d'][j],az=sg*(.149+.027*j))
     if mom:
      b(sg*.236,.312,.289,.466,.184,.335,hair,az=-sg*.489)
      b(sg*.302,.237,-.136,.376,.521,.784,hair,az=sg*.34)
    if girl:
     for k in range(5):b(-.288+.145*k,.257+.045*sin(k*3),.359,.149,.162,.146,'73290d',az=.105*(k-2))
     ba(0,.411,-.047,1.146,.65,1.123,'ffb609')
     for k in range(32):
      u=k*pi/16
      with d.pose(yaw=u):
       b(0,.364,.539,.111,.19,.083,'ffb806' if k%2==0 else 'ffa700',ax=-.15)
       b(0,.544,.459,.099,.245,.101,'ffaf09',ax=-.55)
     ba(0,.771,-.047,.318,.313,.314,'fff7e8')
     for j in range(9):b(.119*cos(j*2.4),.77+.09*cos(j*1.43),-.042+.119*sin(j*2.4),.128,.128,.111,white,yaw=j*.78,ax=.15*j)
    elif mom:
     ba(0,.522,-.228,.537,.433,.502,hair)
     for k in range(6):b(.164*sin(k*1.051),.493,-.215+.163*cos(k*1.051),.199,.356,.201,'622515',yaw=k*.81)
    else:
     for i in range(5):
      a=i-2
      b(.185*a,.288+.052*cos(1.52*i),.351,.214,.184+.034*cos(i),.251,'571b09' if i%2 else '441409',ax=.323,az=.175*sin(i*2))
      b(.173*a,.456+.075*sin(i*1.75),.042,.21,.222,.631,'5a210f' if i%2 else '481505',ax=-.29,az=.493)
      b(.168*a,.368+.055*cos(i),-.269,.228,.249,.363,'381508',ax=.44,az=.37)
     for sg in [-1,1]:
      for j in range(3):b(sg*.411,.156+.071*j,.059-.162*j,.199,.225,.23,hair,az=.414,ax=.283)
    blink=abs(sin(t*1.145+(1.6 if girl else .2 if kid else 2.4)))<.05
    for sg in (-1,1):
     ex=.117*sg;ey=.011
     if blink:b(ex,ey,.376,.09,.012,.013,dark)
     else:
      ba(ex,ey,.374,.067,.119,.018,'10090a')
      ba(ex-.011,ey+.023,.384,.019,.024,.008,'fffff9',.91)
     b(ex,.116+.016*abs(mood)+(.037 if mom and sg<0 else 0),.376,.118,.028,.022,'2c0f09',az=(-.045-.209*mood)*sg)
    if mood>1.4 or talk>.11:
     h=.088+talk*.066
     ba(0,-.144,.375,.087+.031*talk,h,.024,'301014')
     ba(0,-.144-h*.28,.387,.052+talk*.022,h*.276,.006,'f56571')
    else:
     for sg in [-1,1]:b(.027*sg,-.143,.377,.067,.016,.018,dark,az=sg*(.349 if mood<0 else -.299 if mood>.39 else .015))
