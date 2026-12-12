export default function({parentElement: root, data, setTriggerValue}) {
  const grid = root.querySelector('.tiles');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const counters = [];
  grid.replaceChildren();
  grid.classList.remove('enter');
  for (const [i, [label, value, day]] of data.tiles.entries()) {
    const tile = document.createElement(day ? 'button' : 'div');
    const caption = document.createElement('span');
    const number = document.createElement('strong');
    const format = i === 1 ? minutes => Math.floor(minutes/60) + 'h' +
      (minutes%60 ? ' ' + minutes%60 + 'm' : '') : String;
    tile.style.setProperty('--delay', i*95 + 'ms');
    caption.textContent = label;
    number.textContent = format(value);
    tile.append(caption, number);
    if (day) {
      tile.type = 'button';
      const action = document.createElement('span');
      action.className = 'action';
      action.textContent = day === 'Week' ? 'View timetable →' : 'View ' + day + ' →';
      tile.append(action);
      tile.onclick = () => setTriggerValue('view', day);
    }
    number.setAttribute('aria-label', format(value));
    // Count whole hours for whole-hour totals so temporary minutes never wrap the action.
    const step = i === 1 && value % 60 === 0 ? 60 : 1;
    counters.push({number, value, format, step, delay:i*95});
    grid.append(tile);
  }
  if (!data.enter || reduce.matches) return;
  let frame, trigger, observer, started = false;
  function reveal() {
    if (started || reduce.matches) return;
    started = true;
    grid.classList.add('enter');
    const start = performance.now();
    function count(now) {
      for (const {number, value, format, step, delay} of counters) {
        const t = reduce.matches ? 1 : Math.min(1, Math.max(0,(now-start-delay)/520));
        number.textContent = format(step * Math.round(value / step * (1-(1-t)**3)));
      }
      if (now-start < 840) frame = requestAnimationFrame(count);
    }
    frame = requestAnimationFrame(count);
  }
  // Streamlit normally scrolls a nested pane. IntersectionObserver respects that
  // clipping without inspecting or attaching handlers to Streamlit's private DOM.
  const {gsap, ScrollTrigger} = vendor;
  if (gsap && ScrollTrigger && document.scrollingElement?.scrollHeight > innerHeight + 1) {
    gsap.registerPlugin(ScrollTrigger);
    trigger = ScrollTrigger.create({trigger:grid, start:'top 98%', once:true, onEnter:reveal});
  } else if ('IntersectionObserver' in window) {
    observer = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) {
        observer.disconnect();
        reveal();
      }
    });
    observer.observe(grid);
  } else reveal();
  return () => {
    observer?.disconnect();
    trigger?.kill();
    cancelAnimationFrame(frame);
  };
}
