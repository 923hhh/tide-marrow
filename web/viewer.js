import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'

function lightTemple(scene, renderer, building) {
  const filter = new T.PMREMGenerator(renderer)
  const room = new RoomEnvironment()
  scene.environment = filter.fromScene(room,0.025).texture
  filter.dispose()
  room.dispose()
  scene.environmentIntensity = 0.17
  scene.background = new T.Color(0x839093)
  scene.fog = new T.FogExp2(0x839093, 0.0028)
  scene.add(new T.HemisphereLight(0xb6c9dd,0x61472d,0.32))
  const sun = new T.DirectionalLight(0xffead0,2.16)
  sun.position.set(85,124,-47)
  sun.castShadow = true
  Object.assign(sun.shadow.camera,{left:-107,right:107,top:151,bottom:-64,near:1,far:350})
  sun.shadow.mapSize.set(2048,2048)
  sun.shadow.normalBias = .21
  sun.shadow.bias = -.00016
  scene.add(sun)
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = T.PCFShadowMap
  renderer.shadowMap.autoUpdate = false
  renderer.shadowMap.needsUpdate = true
  const lamps = [[-6,18,-28,420,0xffe3bd],[4,6,-23,209,0xf2ab76],[-9,10,10,420,0xc0dbff],
    [6,11,32,350,0xffd79a],[0,10,58,1400,0xffb478],[-34,67,98,14500,0xc2dfff]]
  for (const [x,y,z,power,color] of lamps) {
    const l = new T.PointLight(color,power, y>40 ? 125 : 37)
    l.position.set(x,y,z)
    scene.add(l)
  }
  // World-space mineral variation on the UV-free meshes.
  building.traverse(o => {
    if (!o.isMesh) return
    o.receiveShadow = o.castShadow = true
    const m = o.material
    if (m.name.includes('残热')) {
      m.emissive.setRGB(2.7,.39,.054)
      return
    }
    m.onBeforeCompile = shader => {
      shader.vertexShader = 'varying vec3 rockPos;\n' + shader.vertexShader.replace(
        '#include <project_vertex>', '#include <project_vertex>\nrockPos = (modelMatrix*vec4(transformed,1.)).xyz;')
      shader.fragmentShader = `
        varying vec3 rockPos;
        float grain(vec2 st) {
          vec3 p = fract(vec3(st.xyx) * .1031);
          p += dot(p,p.yzx + 33.33);
          return fract((p.x + p.y) * p.z);
        }
        float erosion(vec2 v){
          vec2 b=floor(v),f=fract(v);
          f=f*f*(3.-2.*f);
          return mix(mix(grain(b),grain(b+vec2(1,0)),f.x),
                     mix(grain(b+vec2(0,1)),grain(b+1.),f.x),f.y);
        }
      ` + shader.fragmentShader.replace('#include <roughnessmap_fragment>',`
        #include <roughnessmap_fragment>
        vec2 uvR=rockPos.xy + rockPos.z*vec2(.67,.43);
        float pits=.48*erosion(uvR*.98)+.32*erosion(uvR*4.)+.2*erosion(uvR*18.);
        float floorShade = smoothstep(-19.,-1.,rockPos.y);
        diffuseColor.rgb *= mix(vec3(.39,.32,.25),vec3(1.23),smoothstep(.22,.74,pits)) * (.18+.82*floorShade);
        roughnessFactor=clamp(roughnessFactor+.44*(pits-.43),.19,.82);
      `)
    }
  })
  const pool = new T.Mesh(new T.PlaneGeometry(4500,4500),new T.MeshStandardMaterial({
    color:0x11191a,metalness:.57,roughness:.28
  }))
  pool.rotation.x=-Math.PI/2
  pool.position.y=-18.5
  pool.receiveShadow=true
  scene.add(pool,building)
}

export async function create(stage,stick) {
  const renderer = new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'})
  renderer.toneMapping=T.ACESFilmicToneMapping
  renderer.toneMappingExposure=.85
  const canvas=renderer.domElement
  canvas.setAttribute('aria-label','潮髓圣殿，拖动查看四周')
  const scene=new T.Scene()
  const camera=new T.PerspectiveCamera(72,1,.06,1280)
  const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  const [glb,shore]=await Promise.all(['temple.glb','shore.glb'].map(file=>
    loader.loadAsync(new URL(file,import.meta.url).href)))
  shore.scene.scale.set(2.9,1.22,1.85)
  shore.scene.position.y=4
  glb.scene.add(shore.scene)
  lightTemple(scene,renderer,glb.scene)
  stage.replaceChildren(canvas)
  const orbit=new OrbitControls(camera,canvas)
  orbit.target.set(0,52,0)
  orbit.enablePan=false
  orbit.minDistance=122
  orbit.maxDistance=372
  orbit.maxPolarAngle=Math.PI*.505
  const keys=new Set()
  const axis=new T.Vector2()
  const clamp=T.MathUtils.clamp
  let active=false, stop=0, yaw=0, pitch=0, drag=null, finger=null, frame=0, last=0
  function resize(){
    camera.aspect=innerWidth/innerHeight
    camera.fov=stop===3 ? (camera.aspect<1?66:49) : (camera.aspect<1?85:72)
    camera.updateProjectionMatrix()
    renderer.setPixelRatio(Math.min(devicePixelRatio,1.5,Math.sqrt(2200000/(innerHeight*innerWidth))))
    renderer.setSize(innerWidth,innerHeight)
    draw()
  }
  addEventListener('resize',resize)
  function draw(){
    if(active && !frame) frame=requestAnimationFrame(render)
  }
  function render(time) {
    frame=0
    const dt=Math.min((time-last)*.001,.065)
    last=time
    if(!active) return
    if(stop!==3){
      const dx=axis.x+Number(keys.has('KeyD'))-Number(keys.has('KeyA'))
      const dz=axis.y+Number(keys.has('KeyS'))-Number(keys.has('KeyW'))
      const distance=dt*(keys.has('ShiftLeft')||keys.has('ShiftRight') ? 15 : 5.3)/Math.max(1,Math.hypot(dx,dz))
      const p=camera.position, cs=Math.cos(yaw),sn=Math.sin(yaw)
      // Three.js Z runs opposite to the bridge axis in Blender.
      const inside=(x,z)=> (Math.abs(x)<2.96 && z>-30 && z<189) ||
        (Math.abs(x)<30 && (Math.abs(z-19)<1.28 || Math.abs(z+23)<1.28))
      const x=p.x+(cs*dx+sn*dz)*distance,z=p.z+(cs*dz-sn*dx)*distance
      if(inside(x,p.z))p.x=x
      if(inside(p.x,z))p.z=z
      camera.rotation.set(pitch,yaw,0,'YXZ')
      if(dx||dz) draw()
    }
    renderer.render(scene,camera)
  }
  orbit.addEventListener('change',draw)
  function clear(){
    keys.clear()
    axis.set(0,0)
    stick.firstElementChild.style.transform=''
    drag=finger=null
  }
  function place(i){
    clear()
    active=true
    stop=i
    orbit.enabled=i===3
    if(i===3){
      camera.position.set(122,158,innerWidth<innerHeight ? 271 : 211)
      orbit.update()
    }else{
      const [x,z,tilt]=[[-.52,129,.39],[-.76,28,.2],[-2.25,-16,.39]][i]
      camera.position.set(x,1.65,z)
      yaw=0
      pitch=tilt
    }
    resize()
  }
  addEventListener('keydown',e=>{
    if(!active||stop===3||e.metaKey||e.ctrlKey)return
    if(['KeyW','KeyS','KeyD','KeyA','ShiftLeft','ShiftRight'].includes(e.code)){
      keys.add(e.code)
      draw()
    }
  })
  addEventListener('keyup',e=>keys.delete(e.code))
  addEventListener('blur',clear)
  canvas.addEventListener('pointerdown',e=>{
    if(stop===3||drag!==null)return
    drag={id:e.pointerId,x:e.clientX,y:e.clientY}
    canvas.setPointerCapture(e.pointerId)
  })
  canvas.addEventListener('pointermove',e=>{
    if(e.pointerId!==drag?.id)return
    yaw-=(e.clientX-drag.x)*.005
    pitch=clamp(pitch-(e.clientY-drag.y)*.005,-1.47,1.47)
    drag.x=e.clientX
    drag.y=e.clientY
    draw()
  })
  canvas.addEventListener('lostpointercapture',()=>drag=null)
  function move(e){
    if(e.pointerId!==finger)return
    const r=stick.getBoundingClientRect()
    axis.set(e.clientX-r.x-r.width/2,e.clientY-r.y-r.height/2).divideScalar(35).clampLength(0,1)
    stick.firstElementChild.style.transform='translate('+axis.x*35+'px,'+axis.y*35+'px)'
    draw()
  }
  stick.onpointerdown=e=>{finger=e.pointerId;stick.setPointerCapture(finger);move(e)}
  stick.onpointermove=move
  stick.onlostpointercapture=()=>{finger=null;axis.set(0,0);stick.firstElementChild.style.transform=''}
  return {place,reset:()=>place(stop),pause(){active=false;clear();orbit.enabled=false}}
}
