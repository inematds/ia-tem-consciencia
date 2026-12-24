// Clarifica a ação após pausar sem substituir o controlador das cenas.
const resumeLabel = { pt: 'Retomar', en: 'Resume', es: 'Reanudar' }
const idioma = document.documentElement.lang.split('-')[0]
for (const button of document.querySelectorAll('.scan [data-btn]')) {
  button.addEventListener('click', () => {
    if (button.textContent === 'Replay' || button.textContent === 'Repetir') {
      button.textContent = resumeLabel[idioma]
    }
  })
}
