const raiz = document.documentElement
const modo = document.querySelector('#modo')
const abrir = document.querySelector('#abrir')
const menu = document.querySelector('#menu')

modo.hidden = abrir.hidden = false
modo.setAttribute('aria-pressed', raiz.dataset.modo === 'nocturno')
modo.onclick = () => {
  const noche = raiz.dataset.modo !== 'nocturno'
  raiz.dataset.modo = noche ? 'nocturno' : 'riso'
  modo.setAttribute('aria-pressed', noche)
  try { localStorage.setItem('anl-' + raiz.className.split(' ')[0], raiz.dataset.modo) } catch {}
}

function mostrarMenu(visible) {
  abrir.setAttribute('aria-expanded', visible)
  menu.classList.toggle('abierto', visible)
}
raiz.classList.add('interactivo')
abrir.onclick = () => mostrarMenu(!menu.classList.contains('abierto'))
document.addEventListener('click', e => {
  if (!abrir.contains(e.target)) mostrarMenu(false)
})
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && menu.classList.contains('abierto')) {
    mostrarMenu(false)
    abrir.focus()
  }
})

