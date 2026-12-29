window.makeHero=(T,RB,tex)=>{
const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(77);
const S=(o)=>{o.castShadow=o.receiveShadow=true;return o};
const std=(o)=>new T.MeshStandardMaterial({roughness:.82,...o});
const G=(...c)=>{const g=new T.Group();c.forEach(o=>g.add(o));return g};
// painted cloth
const cloth=(base,w,h,extra)=>tex(w,h,g=>{g.fillStyle=base;g.fillRect(0,0,w,h);
 for(let i=0;i<13;i++){const x=rnd()*w,y=rnd()*h,l=w*(.35+rnd()*.5),a=(rnd()-.5)*1.4;g.save();g.translate(x,y);g.rotate(a);const q=g.createLinearGradient(0,-16,0,16);const d=rnd()>.42;q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(.5,d?'rgba(40,40,95,.17)':'rgba(255,255,255,.38)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.beginPath();g.ellipse(0,0,l/2,13,0,0,7);g.fill();g.restore()}
 const v=g.createLinearGradient(0,0,0,h);v.addColorStop(0,'rgba(255,255,255,.12)');v.addColorStop(1,'rgba(35,30,90,.30)');g.fillStyle=v;g.fillRect(0,0,w,h);
 g.strokeStyle='rgba(35,30,80,.45)';g.lineWidth=7;g.strokeRect(3,3,w-6,h-6);extra&&extra(g,w,h)});
const line=(g,c,w,...p)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
const W='#e6e8f2',OR='#ff8a1f',DK='#262a45',PU='#6a35e8';
const block=(w,h,d,maps)=>S(new T.Mesh(new RB(w,h,d,3,.045),maps.map(m=>std({map:m}))));
const torsoF=cloth(W,512,512,(g,w,h)=>{
 g.fillStyle=PU;g.fillRect(0,0,70,h);g.fillRect(w-70,0,70,h);line(g,'#2b1470',6,70,0,70,h);line(g,'#2b1470',6,w-70,0,w-70,h);
 line(g,'#8e93ad',8,256,0,256,h*.42);line(g,'#ffffff',2,261,0,261,h*.42);
 g.fillStyle='#1b1e33';g.fillRect(140,262,232,150);g.fillStyle='#3a3f63';g.fillRect(150,272,212,130);
 g.fillStyle='#54f0ff';g.fillRect(164,288,88,46);g.fillStyle='#0b3f55';for(let i=0;i<7;i++)g.fillRect(170+i*11,322-[8,18,12,26,20,30,14][i],7,[8,18,12,26,20,30,14][i]);
 [['#ff4a4a',284],['#ffd23a',314],['#53e36a',344]].forEach(([c,x])=>{g.fillStyle='#14162a';g.beginPath();g.arc(x,311,14,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(x,310,11,0,7);g.fill()});
 g.fillStyle='#8f95b8';for(let i=0;i<3;i++)g.fillRect(164,352+i*14,184,6);
 g.fillStyle='#1c1147';g.beginPath();g.arc(385,130,62,0,7);g.fill();g.strokeStyle=OR;g.lineWidth=9;g.stroke();g.fillStyle='#fff';g.font='62px AB';g.textAlign='center';g.fillText('RI',385,152);
 g.fillStyle=DK;g.fillRect(0,h-52,w,52);g.fillStyle=OR;g.fillRect(212,h-56,88,56);g.fillStyle='#7a3a00';g.fillRect(232,h-40,48,26)});
const torsoS=cloth(PU,256,512,(g,w,h)=>{g.fillStyle=DK;g.fillRect(0,h-52,w,52)}),plain=cloth(W,512,256);
const limbT=(leg)=>cloth(W,256,512,(g,w,h)=>{
 g.fillStyle=OR;g.fillRect(0,leg?250:150,w,34);g.fillStyle=PU;g.fillRect(0,leg?292:192,w,14);
 if(leg){g.fillStyle='#b9bdd2';g.fillRect(50,120,w-100,96);line(g,'#6d7290',5,50,120,w-50,120,w-50,216,50,216,50,120);for(let i=1;i<4;i++)line(g,'#8d92ae',4,50,120+i*24,w-50,120+i*24);
  g.fillStyle=DK;g.fillRect(0,h-126,w,126);g.fillStyle='#454b78';g.fillRect(0,h-126,w,16);g.fillStyle=OR;g.fillRect(0,h-26,w,26)}
 else{line(g,'#8d92ae',6,0,290,w,290);line(g,'#8d92ae',4,0,306,w,306);g.fillStyle='#454b78';g.fillRect(0,h-140,w,22);g.fillStyle=DK;g.fillRect(0,h-118,w,118);for(let i=1;i<4;i++)line(g,'#12142a',6,w*i/4,h-70,w*i/4,h)}});
const cap=cloth(W,256,256),dkc=cloth(DK,256,256,(g,w,h)=>{for(let i=1;i<4;i++)line(g,'#12142a',7,w*i/4,0,w*i/4,h)}),sole=cloth(OR,256,256,(g,w,h)=>{for(let i=1;i<6;i++)line(g,'#8c3f00',14,0,h*i/6,w,h*i/6)});
const limb=(leg)=>{const m=limbT(leg),o=block(.99,2,.99,[m,m,cap,leg?sole:dkc,m,m]);o.position.y=-.5-(leg?.5:0);return G(o)};
const torso=block(2,2,1,[torsoS,torsoS,plain,plain,torsoF,plain]);
// head
const pr=[];const R=.64,H=.62,b=.24;pr.push(new T.Vector2(0,-H));for(let i=0;i<=10;i++){const a=-Math.PI/2+i/10*Math.PI/2;pr.push(new T.Vector2(R-b+Math.cos(a)*b,-H+b+Math.sin(a)*b))}for(let i=0;i<=10;i++){const a=i/10*Math.PI/2;pr.push(new T.Vector2(R-b+Math.cos(a)*b,H-b+Math.sin(a)*b))}pr.push(new T.Vector2(0,H));
const skull=S(new T.Mesh(new T.LatheGeometry(pr,64),std({color:0xffc79e,roughness:.75,emissive:0xff9a70,emissiveIntensity:.16})));
const ft=tex(1024,800,g=>{g.lineCap='round';g.lineJoin='round';
 const eye=(x,f)=>{g.save();g.translate(x,330);g.scale(f,1);
  g.fillStyle='#fff';g.beginPath();g.ellipse(0,0,112,122,0,0,7);g.fill();
  g.save();g.clip();g.fillStyle='rgba(120,110,170,.35)';g.fillRect(-130,-130,260,62);
  g.fillStyle='#4a200f';g.beginPath();g.ellipse(-18,8,60,74,0,0,7);g.fill();g.fillStyle='#b5561f';g.beginPath();g.ellipse(-18,34,44,42,0,0,7);g.fill();g.fillStyle='#160703';g.beginPath();g.ellipse(-18,4,28,36,0,0,7);g.fill();
  g.fillStyle='#fff';g.beginPath();g.ellipse(-40*f*1-(f<0?-0:0),-26,20,25,0,0,7);g.fill();g.beginPath();g.ellipse(8,40,10,12,0,0,7);g.fill();g.restore();
  g.fillStyle='#1a0b0a';g.beginPath();g.moveTo(-122,-22);g.quadraticCurveTo(-70,-148,30,-136);g.quadraticCurveTo(104,-122,128,-40);g.lineTo(168,-62);g.lineTo(140,-16);g.lineTo(164,-14);g.lineTo(118,14);g.quadraticCurveTo(96,-88,20,-104);g.quadraticCurveTo(-62,-108,-122,-22);g.fill();
  g.strokeStyle='#1a0b0a';g.lineWidth=9;g.beginPath();g.moveTo(-60,112);g.quadraticCurveTo(10,140,74,100);g.stroke();
  g.lineWidth=26;g.beginPath();g.moveTo(-104,-172);g.quadraticCurveTo(10,-232,124,-190);g.stroke();g.restore()};
 eye(300,-1);eye(724,1);
 g.fillStyle='rgba(255,90,80,.33)';for(const x of[170,854]){g.beginPath();g.ellipse(x,520,78,40,0,0,7);g.fill()}
 g.strokeStyle='rgba(200,60,50,.6)';g.lineWidth=7;for(const x of[140,170,200,824,854,884]){g.beginPath();g.moveTo(x+10,502);g.lineTo(x-10,538);g.stroke()}
 g.beginPath();g.moveTo(352,556);g.quadraticCurveTo(512,606,690,536);g.quadraticCurveTo(680,742,520,742);g.quadraticCurveTo(380,738,352,556);g.fillStyle='#4a0c16';g.fill();g.save();g.clip();g.fillStyle='#fff';g.beginPath();g.moveTo(340,540);g.quadraticCurveTo(512,596,700,526);g.lineTo(690,590);g.quadraticCurveTo(512,650,356,600);g.fill();g.fillStyle='#ef5a68';g.beginPath();g.ellipse(520,752,104,66,0,0,7);g.fill();g.restore();
 g.strokeStyle='#1a0b0a';g.lineWidth=13;g.beginPath();g.moveTo(330,546);g.quadraticCurveTo(512,612,712,522);g.stroke();g.lineWidth=11;g.beginPath();g.moveTo(352,556);g.quadraticCurveTo(380,738,520,742);g.quadraticCurveTo(680,742,690,536);g.stroke()});
const th=2.0;const face=new T.Mesh(new T.CylinderGeometry(R+.006,R+.006,.98,48,1,true,-th/2,th),new T.MeshStandardMaterial({map:ft,transparent:true,roughness:.8,emissive:0xffffff,emissiveMap:ft,emissiveIntensity:.3}));face.position.y=-.04;face.receiveShadow=true;
// hair clumps: tapered bent blades with streaked vertex colors
const hv=[],hc=[],dark=new T.Color(0x2a120b),mid=new T.Color(0x5a2a14),hi=new T.Color(0xc4702a);
const clump=(root,dir,out,len,wid,curl,tone)=>{const n=7,rings=[];const p=root.clone(),d=dir.clone().normalize();
 for(let i=0;i<=n;i++){const t=i/n;const side=new T.Vector3().crossVectors(d,out).normalize(),nn=new T.Vector3().crossVectors(side,d).normalize();const w=wid*(t<.35?.75+.7*t:1-Math.pow((t-.35)/.65,1.5))+.004,k=w*.5;
  rings.push([p.clone().addScaledVector(side,-w),p.clone().addScaledVector(nn,k),p.clone().addScaledVector(side,w),p.clone().addScaledVector(nn,-k*.5)]);p.addScaledVector(d,len/n);d.addScaledVector(curl,1/n).normalize()}
 const col=t=>{const c=dark.clone().lerp(mid,Math.min(1,t*1.6+tone*.4));return c.lerp(hi,Math.max(0,t-.45)*tone*1.5)};
 for(let i=0;i<n;i++)for(let j=0;j<4;j++){const a=rings[i][j],b=rings[i][(j+1)%4],c=rings[i+1][j],e=rings[i+1][(j+1)%4];const s=j==0?.82:j==1?1.12:.55;const c0=col(i/n).multiplyScalar(s),c1=col((i+1)/n).multiplyScalar(s);
  [[a,c0],[b,c0],[c,c1],[b,c0],[e,c1],[c,c1]].forEach(([v,q])=>{hv.push(v.x,v.y,v.z);hc.push(q.r,q.g,q.b)})}};
const V=(x,y,z)=>new T.Vector3(x,y,z);
for(let ring=0;ring<4;ring++){const N=[9,15,19,22][ring];for(let i=0;i<N;i++){const a=i/N*6.283+ring*.37+(rnd()-.5)*.2;const fr=Math.cos(a);// a=0 front
 const rr=[.12,.34,.52,.63][ring],y=[.74,.70,.58,.40][ring];if(ring==3&&fr>.35)continue;
 const o=V(Math.sin(a),0,Math.cos(a));const front=fr>.35;
 const len=(front?[.62,.66,.52,.3][ring]:[.7,.72,.74,.66][ring])*(.85+rnd()*.35);
 const d=o.clone().multiplyScalar([1.2,1.0,.75,.35][ring]).add(V((rnd()-.5)*.5,[.55,.2,-.25,-.8][ring],0));
 clump(o.clone().multiplyScalar(rr).setY(y),d,V(o.x*.5,1,o.z*.5),len,.15+rnd()*.05,V((rnd()-.5)*.9,-(front?1.5:1.9),0).addScaledVector(o,-.25),rnd()*.9+.1)}}
// bangs
[-.62,-.46,-.3,-.14,.03,.2,.36,.52,.66].forEach((x,i)=>{const z=Math.sqrt(Math.max(0,.66*.66-x*x*.8));clump(V(x*.8,.62,z*.82),V(x*.5+.14,-.1,.75),V(0,.7,1),[.62,.5,.44,.52,.4,.5,.42,.52,.64][i],.125,V(.12-(i%2)*.4,-2.6,-.75),[.3,.8,.4,1,.5,.9,.3,.8,.4][i])});
const hg=new T.BufferGeometry();hg.setAttribute('position',new T.Float32BufferAttribute(hv,3));hg.setAttribute('color',new T.Float32BufferAttribute(hc,3));hg.computeVertexNormals();
const hair=(new T.Mesh(hg,std({vertexColors:true,roughness:.55,side:T.DoubleSide})));
const scalp=(new T.Mesh(new T.SphereGeometry(.67,32,20,0,6.3,0,1.45),std({color:0x2a120b})));scalp.position.set(0,.16,-.05);scalp.scale.set(1.02,.95,1);
// helmet
const HR=1.2;const glass=new T.Mesh(new T.SphereGeometry(HR,96,64),new T.ShaderMaterial({transparent:true,depthWrite:false,vertexShader:'varying vec3 n,v;void main(){vec4 p=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;v=-p.xyz;gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec3 n,v;void main(){vec3 N=normalize(n),E=normalize(v);float f=pow(1.-max(dot(N,E),0.),2.6);vec3 c=mix(vec3(.45,.75,1.),vec3(.85,.6,1.),N.x*.5+.5);float a=.05+f*.8;
 float arc=smoothstep(.80,.84,length(N.xy))*smoothstep(.93,.90,length(N.xy))*smoothstep(.35,.75,dot(normalize(N.xy),normalize(vec2(-.75,.65))));
 float dotq=smoothstep(.13,.09,length((N.xy-vec2(-.42,.74))*vec2(1.,1.)));
 float arc2=smoothstep(.84,.87,length(N.xy))*smoothstep(.93,.91,length(N.xy))*smoothstep(.8,.96,dot(normalize(N.xy),normalize(vec2(.8,-.5))));
 float w=max(arc*.85,arc2*.5);c=mix(c,vec3(1.),w);a=max(a,w);gl_FragColor=vec4(c*a,a);}`,premultipliedAlpha:true}));glass.material.blending=T.CustomBlending;glass.material.blendSrc=T.OneFactor;glass.material.blendDst=T.OneMinusSrcAlphaFactor;glass.position.y=.13;glass.renderOrder=5;
const headIn=G(skull,face,hair,scalp);const cyl=(r1,r2,h,c,y)=>{const o=S(new T.Mesh(new T.CylinderGeometry(r1,r2,h,40),std({color:c,roughness:.6})));o.position.y=y;return o};
const head=G(headIn,glass);head.position.y=1.72;
const collar=G(cyl(.86,.94,.2,0xd8dbe8,1.08),cyl(.95,.95,.07,0xff8a1f,1.13),cyl(.8,.8,.03,0x1d1f3a,1.185));
const pack=G(block(1.5,1.7,.7,Array(6).fill(cloth('#9aa0bd',256,256,(g,w,h)=>{line(g,'#5b6080',8,0,h/2,w,h/2);g.fillStyle=OR;g.fillRect(20,20,60,30)}))));pack.position.set(0,.05,-.85);
const aL=limb(0),aR=limb(0),lL=limb(1),lR=limb(1);
aL.position.set(1.36,.5,0);aL.rotation.set(-.55,0,2.35);
aR.position.set(-1.46,.52,0);aR.rotation.set(.35,0,-.55);
lL.position.set(.5,-1,0);lL.rotation.set(-.5,0,.06);lR.position.set(-.5,-1,0);lR.rotation.set(.45,0,-.08);
const body=G(torso,collar,head,pack,aL,aR,lL,lR);
const y=V(.66,.5,.56).normalize(),z=V(-.12,-.1,1);z.addScaledVector(y,-z.dot(y)).normalize();const x=new T.Vector3().crossVectors(y,z);body.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));
headIn.rotation.set(.12,-.1,.5);headIn.position.y=.08;
return body};
