// UTC is used only for calendar arithmetic. Python supplies today's IST date.
function shiftMonth(month, delta) {
  const first = new Date(month + '-01T00:00:00Z');
  first.setUTCMonth(first.getUTCMonth() + delta);
  if (first.getUTCFullYear() < 1 || first.getUTCFullYear() > 9999) return month;
  return first.toISOString().slice(0, 7);
}

function renderMonth(sheet, month, data) {
  const date = new Date(month + '-01T00:00:00Z');
  const offset = (date.getUTCDay() + 6) % 7;
  date.setUTCMonth(date.getUTCMonth() + 1, 0);
  const days = date.getUTCDate();
  sheet.querySelector('.month').textContent = date.toLocaleString('en', {month:'long', timeZone:'UTC'});
  sheet.querySelector('.year').textContent = month.slice(0,4);
  const grid = sheet.querySelector('.grid');
  grid.replaceChildren();
  grid.style.setProperty('--rows', 1 + Math.ceil((offset + days) / 7));
  for (const letter of 'MTWTFSS') {
    const header = document.createElement('span');
    header.textContent = letter;
    grid.append(header);
  }
  for (let day = 1; day <= days; day++) {
    const iso = month + '-' + String(day).padStart(2, '0');
    const weekday = (offset + day - 1) % 7;
    const scheduled = data.weekdays.includes(weekday);
    const button = document.createElement('button');
    button.type = 'button';
    button.dataset.iso = iso;
    button.textContent = day;
    button.setAttribute('aria-label', iso + (scheduled ? ', classes scheduled' : ', no classes'));
    button.setAttribute('aria-pressed', String(data.selected === iso));
    if (iso === data.today) {
      button.classList.add('today');
      button.setAttribute('aria-current','date');
    }
    if (scheduled) button.classList.add('scheduled');
    if (weekday > 4) button.classList.add('weekend');
    if (day === 1) button.style.gridColumnStart = offset + 1;
    grid.append(button);
  }
}

export default function({parentElement: root, data, setTriggerValue}) {
  const find = selector => root.querySelector(selector);
  const stage = find('.stage'), paper = find('.sheet'), band = find('.band');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const events = new AbortController();
  const listen = (node, name, fn) => node.addEventListener(name, fn, {signal:events.signal});
  const {gsap, Observer} = vendor;
  if (gsap && Observer) gsap.registerPlugin(Observer);

  // Preserve purely visual state without making a Streamlit request for each flip.
  const state = {};
  try { Object.assign(state, JSON.parse(sessionStorage.getItem(data.storage))); } catch {}
  function save() {
    try { sessionStorage.setItem(data.storage, JSON.stringify(state)); } catch {}
  }
  const today = data.today.slice(0,7);
  if (!/^\d{4}-(0[1-9]|1[0-2])$/.test(state.month) || state.month.startsWith('0000')) {
    state.month = data.selected?.slice(0,7) || today;
  }
  renderMonth(paper, state.month, data);
  find('.rings').replaceChildren(...Array.from({length:9}, () => document.createElement('span')));

  const label = new Intl.DateTimeFormat('en-GB', {
    weekday:'long', day:'numeric', month:'long', year:'numeric', timeZone:'Asia/Kolkata'
  });
  const clock = new Intl.DateTimeFormat('en-GB', {
    timeZone:'Asia/Kolkata', hour:'2-digit', minute:'2-digit', second:'2-digit', hourCycle:'h23'
  });
  const pause = find('.right button');
  const start = performance.now();
  let refreshed = false;
  function tick() {
    const instant = data.now + performance.now() - start;
    find('time').textContent = clock.format(state.frozen || instant) + ' IST';
    find('.date').textContent = label.format(instant);
    if (!refreshed && instant >= data.boundary) {
      refreshed = true;
      setTriggerValue('boundary', true);
    }
  }
  function clockControl() {
    pause.title = state.frozen ? 'Resume clock' : 'Pause clock';
    pause.setAttribute('aria-label', pause.title);
    find('.line').classList.toggle('paused', !!state.frozen);
    tick();
  }
  listen(pause,'click', () => {
    state.frozen = state.frozen ? null : data.now + performance.now() - start;
    save();
    clockControl();
  });
  clockControl();
  const timer = setInterval(tick, 1000);

  // Only the loose leaf moves. The real buttons stay on the sheet underneath.
  let turn, drag, suppressClick = false;
  function show(month) {
    state.month = month;
    save();
    if (paper.querySelector('.grid:focus-within')) band.focus({preventScroll:true});
    renderMonth(paper, month, data);
  }
  function prepare(direction) {
    const target = shiftMonth(state.month, direction);
    if (turn || target === state.month) return;
    turn = {target, direction};
    if (!gsap || motion.matches) return;
    const leaf = paper.cloneNode(true);
    leaf.classList.add('leaf');
    leaf.inert = true;
    leaf.setAttribute('aria-hidden','true');
    if (direction < 0) renderMonth(leaf, target, data);
    else renderMonth(paper, target, data);
    paper.after(leaf);
    turn.leaf = leaf;
    const shade = paper.querySelector('.shade');
    const timeline = gsap.timeline({paused:true});
    timeline.set(leaf, {transformOrigin:'50% 0%', z:5, rotationX:0})
      .to(leaf, {rotationX:18, borderBottomRightRadius:'24%', duration:.18, ease:'power1.in'})
      .to(leaf, {rotationX:100, scaleY:.86, duration:.44, ease:'power2.inOut'})
      .fromTo(shade, {opacity:0, backgroundPosition:'50% 0%'},
        {opacity:.85, backgroundPosition:'50% 50%', duration:.31}, 0)
      .to(shade, {opacity:0, backgroundPosition:'50% 100%', duration:.41}, .31);
    turn.timeline = timeline;
    timeline.progress(direction > 0 ? 0 : 1);
  }
  function settle(commit) {
    if (!turn) return;
    const {target, direction, timeline, leaf} = turn;
    const finish = () => {
      leaf?.remove();
      timeline?.kill();
      paper.querySelector('.shade').removeAttribute('style');
      turn = null;
      show(commit ? target : state.month);
    };
    if (!timeline || motion.matches) return finish();
    const forward = commit === (direction > 0);
    if (timeline.progress() === Number(forward)) return finish();
    timeline.eventCallback(forward ? 'onComplete' : 'onReverseComplete', finish);
    if (!commit) timeline.timeScale(1.8);
    if (forward) timeline.play();
    else timeline.reverse();
  }
  function flip(direction) {
    if (turn || drag) return;
    if (paper.querySelector('.grid:focus-within')) band.focus({preventScroll:true});
    prepare(direction);
    settle(true);
  }
  function choose(iso) {
    if (turn || drag) return;
    if (iso.slice(0,7) !== state.month) show(iso.slice(0,7));
    state.refocus = iso;
    save();
    setTriggerValue('selection', iso);
  }

  // One burst per gesture. Momentum extends the quiet interval without queuing flips.
  let engaged = false, wheelLocked = false, quiet, hintTimer;
  const wheel = gsap && Observer && Observer.create({
    target:stage, type:'wheel', preventDefault:true, debounce:false, tolerance:24,
    ignoreCheck:event => event.ctrlKey || Math.abs(event.deltaX) > Math.abs(event.deltaY),
    onChangeY:self => {
      if (!wheelLocked && engaged) flip(Math.sign(self.deltaY));
      wheelLocked = true;
    },
    onWheel:() => {
      clearTimeout(quiet);
      quiet = setTimeout(() => { wheelLocked = false; }, 210);
    }
  });
  wheel?.disable();
  function expand() {
    stage.classList.add('expanded');
    if (!state.hinted) {
      state.hinted = true;
      save();
      find('.hint').hidden = false;
      hintTimer = setTimeout(() => { find('.hint').hidden = true; }, 3800);
    }
  }
  function engage() {
    expand();
    engaged = true;
    wheel?.enable();
  }
  function collapse() {
    engaged = false;
    wheel?.disable();
    stage.classList.remove('expanded');
    stage.style.removeProperty('--x');
    stage.style.removeProperty('--y');
    stage.style.removeProperty('--light');
    find('.hint').hidden = true;
  }
  listen(stage,'pointerenter', e => { if (e.pointerType === 'mouse') expand(); });
  listen(stage,'pointerleave', e => {
    if (e.pointerType === 'mouse' && !drag) collapse();
  });
  listen(stage,'focusin', engage);
  listen(stage,'focusout', e => { if (!stage.contains(e.relatedTarget) && !drag) collapse(); });
  listen(stage,'keydown', e => {
    if (!['ArrowRight','ArrowLeft','Home','Escape'].includes(e.key)) return;
    e.preventDefault();
    e.stopPropagation();
    if (e.key === 'Escape') {
      if (drag) endDrag(false);
      e.target.blur();
      collapse();
    } else if (!e.repeat) {
      engage();
      if (e.key === 'Home') choose(data.today);
      else flip(e.key === 'ArrowRight' ? 1 : -1);
    }
  });
  listen(band,'dblclick', () => choose(data.today));
  listen(stage,'pointerdown', e => {
    if (!e.isPrimary || e.button !== 0 || turn || !paper.contains(e.target)) return;
    suppressClick = e.pointerType === 'touch' && !engaged;
    engage();
    if (e.pointerType === 'touch' || !e.target.closest('button')) band.focus({preventScroll:true});
    if (!e.target.closest('.curl')) drag = {id:e.pointerId, y:e.clientY};
  });
  listen(stage,'pointermove', e => {
    const box = stage.getBoundingClientRect();
    if (drag && drag.id === e.pointerId) {
      const distance = drag.y - e.clientY;
      if (!drag.direction && Math.abs(distance) > 6) {
        suppressClick = true;
        drag.direction = Math.sign(distance);
        stage.setPointerCapture(e.pointerId);
        band.focus({preventScroll:true});
        prepare(drag.direction);
      }
      if (drag.direction) {
        drag.progress = Math.max(0, Math.min(.95, distance * drag.direction / (box.height * .48)));
        turn?.timeline?.progress(drag.direction > 0 ? drag.progress : 1 - drag.progress);
      }
    } else if (!motion.matches && !turn && e.pointerType === 'mouse') {
      const x = 2*(e.clientX-box.left)/box.width - 1;
      const y = 2*(e.clientY-box.top)/box.height - 1;
      stage.style.setProperty('--x', -2*y + 'deg');
      stage.style.setProperty('--y', 3*x + 'deg');
      stage.style.setProperty('--light', .29 - .18*x - .09*y);
    }
  });
  function endDrag(complete) {
    const last = drag;
    drag = null;
    if (last?.direction) settle(complete && last.progress >= .23);
  }
  listen(stage,'pointerup', e => { if (e.pointerId === drag?.id) endDrag(true); });
  listen(stage,'pointercancel', e => { if (e.pointerId === drag?.id) endDrag(false); });
  listen(stage,'lostpointercapture', e => {
    // Touch browsers transfer implicit capture from the date button to the stage.
    if (e.target === stage && e.pointerId === drag?.id) endDrag(false);
  });
  listen(stage,'click', e => {
    if (turn || (suppressClick && e.detail)) return;
    const button = e.target.closest('button');
    if (!button) return;
    if (button.dataset.iso) choose(button.dataset.iso);
    else if (button.matches('.curl')) flip(button.matches('.next') ? 1 : -1);
  });
  if (state.refocus && state.refocus === data.selected) {
    delete state.refocus;
    save();
    paper.querySelector('[aria-pressed=true]')?.focus({preventScroll:true});
  }
  return () => {
    events.abort();
    clearInterval(timer);
    clearTimeout(quiet);
    clearTimeout(hintTimer);
    wheel?.kill();
    turn?.timeline?.kill();
    turn?.leaf?.remove();
    paper.querySelector('.shade').removeAttribute('style');
  };
}
