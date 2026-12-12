const $ = id => document.getElementById(id)
const titles = ['潮髓', '吞咽', '蛰动', '肺叶', '俯听']
let current = 0
const shots = titles.map((name, i) => {
  const button = document.createElement('button')
  button.innerHTML = '<img src="web/thumb0' + (i+1) + '.webp" alt="' + name + '">'
  button.onclick = () => show(i)
  $('frames').append(button)
  return button
})
function show(i) {
  current = (i + shots.length) % shots.length
  $('art').src = 'web/0' + (current+1) + '.webp'
  $('art').alt = titles[current]
  $('counter').textContent = '0' + (current+1) + '　/　' + titles[current]
  shots.forEach((button, n) => button.setAttribute('aria-pressed', n === current))
}
show(0)
$('prev').onclick = () => show(current-1)
$('next').onclick = () => show(current+1)
if (!document.fullscreenEnabled) $('full').hidden = true
$('full').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen()

let viewer, busy = false
const stops = [...document.querySelectorAll('nav button')]
function place(i) {
  stops.forEach((button,n) => button.setAttribute('aria-pressed',n === i))
  const touch = matchMedia('(pointer:coarse)').matches
  $('stick').hidden = i === 3
  $('help').textContent = i === 3
    ? (touch ? '拖动旋转 · 双指缩放' : '拖动旋转　·　滚轮缩放')
    : (touch ? '左侧摇杆移动 · 拖动画面转头' : 'WASD 移动　·　拖动转头　·　Shift 加速')
  viewer.place(i)
}
stops.forEach((button,i) => button.onclick = () => place(i))
async function enter(i) {
  if (busy) return
  busy = true
  $('loading').hidden = $('notice').hidden = true
  try {
    if (!viewer) {
      $('loading').hidden = false
      const { create } = await import('./engine.js')
      viewer = await create($('stage'), $('stick'))
    }
    document.body.classList.add('live')
    $('exit').hidden = $('walk').hidden = false
    place(i)
  } catch (error) {
    console.error(error)
    $('notice').textContent = '三维场景未能载入，请检查网络和 WebGL 2 支持。仍可浏览下方图集。'
    $('notice').hidden = false
  } finally {
    busy = false
    $('loading').hidden = true
  }
}
$('enter').onclick = () => enter(1)
$('orbit').onclick = () => enter(3)
$('reset').onclick = () => viewer.reset()
$('exit').onclick = () => {
  viewer.pause()
  document.body.classList.remove('live')
  $('exit').hidden = $('walk').hidden = true
  $('enter').focus()
}
addEventListener('keydown', e => {
  if (!$('walk').hidden) {
    if (e.key === 'Escape') $('exit').click()
  } else if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    show(current + (e.key === 'ArrowRight' ? 1 : -1))
  }
})
if(location.hash==='#walk') enter(1)
