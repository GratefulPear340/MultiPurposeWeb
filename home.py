<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Command Center</title>
   
<style>
    .theme-bar { display: flex; gap: 6px; flex-wrap: wrap; justify-content: center; margin-bottom: -10px; }
  .world-clocks { display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; margin-top: 8px; }
  .wc-pill { background: rgba(24, 24, 27, 0.8); border: 1px solid #27272a; padding: 4px 10px; border-radius: 12px; font-size: 11px; color: #a1a1aa; }
  #aimArena { width: 100%; height: 150px; background: #09090b; border: 1px solid #27272a; border-radius: 10px; position: relative; overflow: hidden; cursor: crosshair; }
  #aimTarget { width: 26px; height: 26px; background: #ef4444; border: 2px solid white; border-radius: 50%; position: absolute; display: none; box-shadow: 0 0 12px #ef4444; }

  * { box-sizing: border-box; }
  body {
    margin: 0;
    min-height: 100vh;
    background-color: #09090b;
    background-image: radial-gradient(circle at 50% 0%, #1e1b4b 0%, #09090b 65%);
    color: #f4f4f5;
    font-family: 'Segoe UI', system-ui, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 30px 20px;
    gap: 22px;
  }

  /* Clock & Date */
  .header { text-align: center; }
  #clock {
    font-size: 72px;
    font-weight: 700;
    letter-spacing: -1px;
    line-height: 1;
    color: #ffffff;
  }
  #date {
    color: #a1a1aa;
    font-size: 14px;
    margin-top: 8px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }

  /* Multi-Search Switcher */
  .search-wrap {
    width: 100%;
    max-width: 600px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .search-tabs {
    display: flex;
    gap: 6px;
    justify-content: center;
  }
  .tab-btn {
    background: #18181b;
    border: 1px solid #27272a;
    color: #a1a1aa;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s;
  }
  .tab-btn:hover, .tab-btn.active {
    color: white;
    border-color: #6366f1;
    background: rgba(99, 102, 241, 0.2);
  }
  .search-box input {
    width: 100%;
    padding: 15px 24px;
    border-radius: 14px;
    border: 1px solid #27272a;
    background: #18181b;
    color: white;
    font-size: 16px;
    outline: none;
    transition: 0.2s;
  }
  .search-box input:focus {
    border-color: #6366f1;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
  }

  /* App Launcher */
  .apps {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    width: 100%;
    max-width: 600px;
  }
  @media (max-width: 500px) { .apps { grid-template-columns: repeat(2, 1fr); } }

  .app-btn {
    text-decoration: none;
    color: #e4e4e7;
    background: #18181b;
    border: 1px solid #27272a;
    padding: 16px 12px;
    border-radius: 14px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    font-size: 13px;
    font-weight: 600;
    transition: 0.2s;
  }
  .app-btn span.icon { font-size: 22px; }
  .app-btn:hover {
    background: #27272a;
    border-color: #6366f1;
    transform: translateY(-2px);
  }

  /* Quick-Copy Vault Panel */
  .vault-panel {
    width: 100%;
    max-width: 600px;
    background: #18181b;
    border: 1px solid #27272a;
    border-radius: 14px;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .vault-panel h3 {
    margin: 0;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #71717a;
    display: flex;
    justify-content: space-between;
  }
  .vault-form {
    display: flex;
    gap: 8px;
  }
  .vault-form input {
    flex: 1;
    background: #09090b;
    border: 1px solid #27272a;
    border-radius: 8px;
    padding: 8px 12px;
    color: white;
    font-size: 13px;
    outline: none;
  }
  .vault-form button {
    background: #6366f1;
    border: none;
    color: white;
    font-weight: bold;
    padding: 0 16px;
    border-radius: 8px;
    cursor: pointer;
  }
  .vault-list {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }
  .copy-chip {
    background: #09090b;
    border: 1px solid #27272a;
    padding: 8px 12px;
    border-radius: 8px;
    font-size: 13px;
    display: flex;
    align-items: center;
    gap: 10px;
    cursor: pointer;
    transition: 0.15s;
  }
  .copy-chip:hover { border-color: #6366f1; }
  .copy-chip .del { color: #ef4444; font-weight: bold; }
    .hero-row { display: flex; align-items: center; gap: 25px; flex-wrap: wrap; justify-content: center; }
  .weather-card { background: #18181b; border: 1px solid #27272a; padding: 14px 20px; border-radius: 14px; cursor: pointer; }
  .weather-temp { font-size: 28px; font-weight: 700; }
  .weather-city { font-size: 12px; color: #a1a1aa; }
  .pomo-row { display: flex; align-items: center; justify-content: space-between; }
  .pomo-time { font-size: 32px; font-weight: 800; font-variant-numeric: tabular-nums; }
  .pomo-btns { display: flex; gap: 6px; }
  .pomo-btns button { background: #6366f1; border: none; color: white; padding: 8px 12px; border-radius: 8px; font-weight: 600; cursor: pointer; font-size: 12px; }
  .pomo-btns button.alt { background: #27272a; }

    .sound-row { display: flex; gap: 8px; flex-wrap: wrap; }
  .sound-btn { background: #09090b; border: 1px solid #27272a; color: #a1a1aa; padding: 8px 14px; border-radius: 10px; font-size: 13px; font-weight: 600; cursor: pointer; transition: 0.2s; flex: 1; }
  .sound-btn.playing { border-color: #22c55e; color: #4ade80; background: rgba(34, 197, 94, 0.15); }
  .habit-list { display: flex; flex-direction: column; gap: 8px; }
  .habit-item { background: #09090b; border: 1px solid #27272a; padding: 10px 14px; border-radius: 10px; display: flex; justify-content: space-between; align-items: center; cursor: pointer; font-size: 13px; }
  .habit-item.checked { border-color: #6366f1; background: rgba(99, 102, 241, 0.15); }
  .streak-badge { background: rgba(249, 115, 22, 0.2); color: #fb923c; padding: 3px 8px; border-radius: 12px; font-weight: 700; font-size: 12px; }
  .shortcut-hint { font-size: 11px; color: #71717a; text-align: center; margin-top: -10px; }

</style>
</head>
<body>
  <div class="theme-bar">
    <button class="tab-btn" onclick="setTheme('midnight')">Midnight</button>
    <button class="tab-btn" onclick="setTheme('cyber')">Cyberpunk</button>
    <button class="tab-btn" onclick="setTheme('matrix')">Matrix</button>
    <button class="tab-btn" onclick="setTheme('oled')">OLED</button>
    <button class="tab-btn" onclick="setBgUrl()">Wallpaper URL</button>
    <button class="tab-btn" onclick="resetBg()">Reset BG</button>
  </div>

    <div class="hero-row">
    <div class="header">
      <div id="clock">00:00:00</div>
      <div id="date">Loading...</div>
            <div class="world-clocks" id="worldClocks"></div>

    </div>
    <div class="weather-card" onclick="changeCity()" title="Click to change city (broken)💀💀">
      <div class="weather-temp" id="wTemp">--°C</div>
      <div class="weather-city" id="wCity">Kuala Lumpur</div>
    </div>
  </div>


  <!-- Multi-Search Engine Switcher -->
  <div class="search-wrap">
    <div class="search-tabs">
      <button class="tab-btn active" onclick="setSearch('brave', this)">🦁 Brave</button>
      <button class="tab-btn" onclick="setSearch('youtube', this)">▶️ YouTube</button>
      <button class="tab-btn" onclick="setSearch('roblox', this)">🎮 Roblox</button>
      <button class="tab-btn" onclick="setSearch('google', this)">🔍 Google</button>
    </div>
    <form class="search-box" id="searchForm" action="https://brave.com" method="GET">
      <input type="text" id="searchInput" name="q" placeholder="Search Brave..." autocomplete="off" autofocus>
    </form>
  </div>

  <!-- App Launcher -->
  <div class="apps">
    <a class="app-btn" href="https://discord.com"><span class="icon">💬</span>Discord</a>
    <a class="app-btn" href="https://roblox.com"><span class="icon">🎮</span>Roblox</a>
    <a class="app-btn" href="https://youtube.com"><span class="icon">▶️</span>YouTube</a>
    <a class="app-btn" href="https://facebook.com"><span class="icon">📘</span>Facebook</a>
    <a class="app-btn" href="https://google.com"><span class="icon">✉️</span>Gmail</a>
    <a class="app-btn" href="https://spotify.com"><span class="icon">🎧</span>Spotify</a>
    <a class="app-btn" href="https://github.com"><span class="icon">💻</span>GitHub</a>
    <a class="app-btn" href="https://google.com"><span class="icon">📁</span>Drive</a>
  </div>

  <!-- Quick-Copy Clipboard Vault -->
  <div class="vault-panel">
    <h3>Quick-Copy Vault <span id="toast" style="color:#4ade80;"></span></h3>
    <div class="vault-form">
      <input type="text" id="clipLabel" placeholder="Label (e.g. Discord)">
      <input type="text" id="clipText" placeholder="Text to copy🤓🤓">
      <button onclick="addClip()">+</button>
    </div>
    <div class="vault-list" id="vaultList"></div>
  </div>
      <!-- Pomodoro Timer -->
  <div class="vault-panel">
    <h3>Focus Timer <span id="pomoStatus">Ready</span></h3>
    <div class="pomo-row">
      <div class="pomo-time" id="pomoDisplay">25:00</div>
      <div class="pomo-btns">
        <button onclick="startPomo()">Start</button>
        <button class="alt" onclick="pausePomo()">Pause</button>
        <button class="alt" onclick="resetPomo(1)">1m</button>
        <button class="alt" onclick="resetPomo(5)">5m</button>
        <button class="alt" onclick="resetPomo(10)">10m</button>
        <button class="alt" onclick="resetPomo(20)">20m</button>
      </div>
    </div>
  </div>
      <!-- 3. Ambient Sound Mixer (Pure Browser Audio) -->
  <div class="vault-panel">
    <h3>Ambient Audio <span style="font-size:11px; color:#71717a;">No internet needed</span></h3>
    <div class="sound-row">
      <button class="sound-btn" id="btn-rain" onclick="toggleSound('rain')">🌧️ Rain</button>
      <button class="sound-btn" id="btn-brown" onclick="toggleSound('brown')">🌊 Deep Focus</button>
      <button class="sound-btn" id="btn-white" onclick="toggleSound('white')">📻 Static</button>
    </div>
  </div>

  <!-- 4. Daily Habit Streak Tracker -->
  <div class="vault-panel">
    <h3>Daily Habits <button onclick="addHabit()" style="background:#6366f1; border:none; color:white; border-radius:6px; padding:2px 8px; cursor:pointer; font-weight:bold;">+ Add</button></h3>
    <div class="habit-list" id="habitList"></div>
  </div>
  <!-- 5. Music Player with Dropdown & Search -->
  <div class="vault-panel">
    <h3>Music Player</h3>
    <div class="vault-form">
      <select id="musicPreset" onchange="pickPreset()" style="background:#09090b; border:1px solid #27272a; border-radius:8px; padding:8px; color:white; font-size:13px; outline:none;">
        <option value="lofi hip hop radio">🎧 Lo-Fi Beats</option>
        <option value="synthwave radio">🌆 Synthwave</option>
        <option value="gaming phonk mix">🔥 Phonk / Gaming</option>
        <option value="video game lofi">🎮 Game OST</option>
        <option value="rainy jazz cafe">☕ Jazz Cafe</option>
      </select>
      <input type="text" id="musicQuery" placeholder="Or type any song / artist...">
      <button onclick="playMusic()">▶</button>
    </div>
       <div style="display:flex; align-items:center; gap:10px; margin-top:6px;">
      <label for="mp3Picker" style="background:#27272a; border:1px solid #3f3f46; color:#e4e4e7; padding:8px 14px; border-radius:8px; font-size:12px; font-weight:600; cursor:pointer; white-space:nowrap;">📂 Load MP3</label>
      <input type="file" id="mp3Picker" accept="audio/*" style="display:none;" onchange="loadLocalMp3(event)">
      <audio id="localAudioPlayer" controls style="width:100%; height:36px;"></audio>
    </div>
    <canvas id="visualizer" width="560" height="45" style="width:100%; height:45px; background:#09090b; border-radius:8px; margin-top:8px;"></canvas>

  </div>
  <!-- Quick Calculator & Scratchpad -->
  <div class="vault-panel">
    <h3>Quick Calc &amp; Scratchpad <span id="calcResult" style="color:#4ade80; font-weight:bold;"></span></h3>
    <div class="vault-form">
      <input type="text" id="calcInput" placeholder="Type math (e.g. 245 * 18) and press Enter...">
      <button onclick="runCalc()">=</button>
    </div>
    <textarea id="quickNotes" placeholder="Auto-saving scratchpad..." style="width:100%; height:90px; background:#09090b; border:1px solid #27272a; border-radius:8px; color:#e4e4e7; padding:10px; font-family:inherit; font-size:13px; resize:none; outline:none;"></textarea>
  </div>
  <div class="vault-panel">
    <h3>Reflex Aim Trainer <span>Score: <b id="aimScore" style="color:#4ade80;">0</b> | Best: <b id="aimBest" style="color:#fb923c;">0</b></span></h3>
    <div id="aimArena">
      <div id="aimTarget" onclick="hitTarget(event)"></div>
      <button id="aimStartBtn" onclick="startAimGame()" style="position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); background:#6366f1; border:none; color:white; padding:8px 16px; border-radius:8px; font-weight:bold; cursor:pointer;">Play 15s Round</button>
    </div>
  </div>

  <div class="shortcut-hint">Shortcuts: Press <b>/</b> to search • Press <b>Alt + 1–8</b> to open apps</div>


  <script>
    // 1. Live Clock
    function updateClock() {
      const now = new Date();
      document.getElementById('clock').textContent = now.toLocaleTimeString([], { hour12: false });
      document.getElementById('date').textContent = now.toLocaleDateString(undefined, {
        weekday: 'long', month: 'short', day: 'numeric'
      });
    }
    setInterval(updateClock, 1000);
    updateClock();

    // 2. Search Engine Switcher
    const engines = {
      brave:   { url: 'https://brave.com', param: 'q', placeholder: 'Search Brave...' },
      youtube: { url: 'https://youtube.com/results', param: 'search_query', placeholder: 'Search YouTube...' },
      roblox:  { url: 'https://roblox.com/discover/', param: 'Keyword', placeholder: 'Search Roblox...' },
      google:  { url: 'https://google.com', param: 'q', placeholder: 'Search Google...' }
    };
    function setSearch(key, btn) {
      const e = engines[key];
      document.getElementById('searchForm').action = e.url;
      const input = document.getElementById('searchInput');
      input.name = e.param;
      input.placeholder = e.placeholder;
      input.focus();
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    }

    // 3. Quick-Copy Vault
    let clips = JSON.parse(localStorage.getItem('ccClips') || '[{"label":"GG","text":"ggwp!"}]');
    function renderClips() {
      const box = document.getElementById('vaultList');
      box.innerHTML = '';
      clips.forEach((c, i) => {
        const div = document.createElement('div');
        div.className = 'copy-chip';
        div.innerHTML = `<span onclick="copyClip('${c.text.replace(/'/g, "\\'")}')">📋 ${c.label}</span><span class="del" onclick="delClip(${i})">&times;</span>`;
        box.appendChild(div);
      });
      localStorage.setItem('ccClips', JSON.stringify(clips));
    }
    function addClip() {
      const label = document.getElementById('clipLabel').value.trim();
      const text = document.getElementById('clipText').value.trim();
      if (!label || !text) return;
      clips.push({ label, text });
      document.getElementById('clipLabel').value = '';
      document.getElementById('clipText').value = '';
      renderClips();
    }
    function copyClip(text) {
      navigator.clipboard.writeText(text);
      const toast = document.getElementById('toast');
      toast.textContent = "Copied!";
      setTimeout(() => toast.textContent = "", 1500);
    }
    function delClip(i) { clips.splice(i, 1); renderClips(); }
    renderClips();
        // 4. Live Weather
    let city = JSON.parse(localStorage.getItem('ccCity') || '{"name":"Kuala Lumpur","lat":3.139,"lon":101.6869}');
    async function loadWeather() {
      try {
        const res = await fetch(`https://open-meteo.com{city.lat}&longitude=${city.lon}&current_weather=true`);
        const data = await res.json();
        document.getElementById('wTemp').textContent = `${Math.round(data.current_weather.temperature)}°C`;
        document.getElementById('wCity').textContent = city.name;
      } catch {
        document.getElementById('wCity').textContent = `${city.name} (Offline)`;
      }
    }
    async function changeCity() {
      const name = prompt("Enter city name:", city.name);
      if (!name) return;
      const geo = await fetch(`https://open-meteo.com{encodeURIComponent(name)}&count=1`);
      const gData = await geo.json();
      if (gData.results && gData.results[0]) {
        city = { name: gData.results[0].name, lat: gData.results[0].latitude, lon: gData.results[0].longitude };
        localStorage.setItem('ccCity', JSON.stringify(city));
        loadWeather();
      }
    }
    loadWeather();

    // 5. Pomodoro Timer
    let pomoSec = 25 * 60, pomoId = null;
    function drawPomo() {
      const m = String(Math.floor(pomoSec / 60)).padStart(2, '0');
      const s = String(pomoSec % 60).padStart(2, '0');
      document.getElementById('pomoDisplay').textContent = `${m}:${s}`;
    }
    function startPomo() {
      if (pomoId) return;
      document.getElementById('pomoStatus').textContent = "Running";
      pomoId = setInterval(() => {
        if (pomoSec > 0) { pomoSec--; drawPomo(); }
        else { pausePomo(); document.getElementById('pomoStatus').textContent = "Done😂😂"; alert("Time's up💀💀💀💀"); }
      }, 1000);
    }
    function pausePomo() { clearInterval(pomoId); pomoId = null; document.getElementById('pomoStatus').textContent = "Paused"; }
    function resetPomo(m) { pausePomo(); pomoSec = m * 60; document.getElementById('pomoStatus').textContent = "Ready"; drawPomo(); }

    let audioCtx = null, noiseNode = null, activeSound = null;
    function toggleSound(type) {
      document.querySelectorAll('.sound-btn').forEach(b => b.classList.remove('playing'));
      if (noiseNode) { noiseNode.disconnect(); noiseNode = null; }
      if (activeSound === type) { activeSound = null; return; }
      if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const bufferSize = 2 * audioCtx.sampleRate;
      const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
      const data = buffer.getChannelData(0);
      let lastOut = 0;
      for (let i = 0; i < bufferSize; i++) {
        const white = Math.random() * 2 - 1;
        if (type === 'white') data[i] = white * 0.04;
        else if (type === 'rain') data[i] = (lastOut + (0.05 * white)) / 1.05 * 0.15;
        else data[i] = (lastOut + (0.02 * white)) / 1.02 * 0.25;
        lastOut = data[i];
      }
      noiseNode = audioCtx.createBufferSource();
      noiseNode.buffer = buffer;
      noiseNode.loop = true;
      noiseNode.connect(audioCtx.destination);
      noiseNode.start();
      activeSound = type;
      document.getElementById('btn-' + type).classList.add('playing');
    }

    document.addEventListener('keydown', (e) => {
      if (e.key === '/' && document.activeElement.tagName !== 'INPUT') {
        e.preventDefault();
        document.getElementById('searchInput').focus();
      }
      if (e.altKey && e.key >= '1' && e.key <= '8') {
        const apps = document.querySelectorAll('.apps .app-btn');
        const idx = parseInt(e.key) - 1;
        if (apps[idx]) window.location.href = apps[idx].href;
      }
    });

    let habits = JSON.parse(localStorage.getItem('ccHabits') || '[{"name":"Code / Study 30m","streak":1,"lastDate":""},{"name":"Workout","streak":0,"lastDate":""}]');
    const todayStr = new Date().toDateString();
    function renderHabits() {
      const box = document.getElementById('habitList');
      box.innerHTML = '';
      habits.forEach((h, i) => {
        const doneToday = h.lastDate === todayStr;
        const div = document.createElement('div');
        div.className = 'habit-item' + (doneToday ? ' checked' : '');
        div.innerHTML = `<span onclick="toggleHabit(${i})">${doneToday ? '✅' : '⬜'} ${h.name}</span><div><span class="streak-badge">🔥 ${h.streak}d</span> <span onclick="delHabit(${i})" style="color:#ef4444; margin-left:8px; font-weight:bold;">&times;</span></div>`;
        box.appendChild(div);
      });
      localStorage.setItem('ccHabits', JSON.stringify(habits));
    }
    function toggleHabit(i) {
      if (habits[i].lastDate === todayStr) { habits[i].lastDate = ''; habits[i].streak = Math.max(0, habits[i].streak - 1); }
      else { habits[i].lastDate = todayStr; habits[i].streak += 1; }
      renderHabits();
    }
    function addHabit() {
      const name = prompt("New daily habit:");
      if (name && name.trim()) { habits.push({ name: name.trim(), streak: 0, lastDate: '' }); renderHabits(); }
    }
    function delHabit(i) { habits.splice(i, 1); renderHabits(); }
    renderHabits();

    function playMusic() {
      const q = document.getElementById('musicQuery').value.trim();
      if (!q) return;
      const base = "https:" + "//music." + "youtube" + ".com/search?q=";
      window.open(base + encodeURIComponent(q), "_blank");
    }

    function pickPreset() {
      const val = document.getElementById('musicPreset').value;
      document.getElementById('musicQuery').value = val;
      playMusic();
    }

    document.getElementById('musicQuery').addEventListener('keypress', e => {
      if (e.key === 'Enter') playMusic();
    });
    function loadLocalMp3(event) {
      const file = event.target.files[0];
      if (!file) return;
      const player = document.getElementById('localAudioPlayer');
      player.src = URL.createObjectURL(file);
      player.play();
    }
    let visCtx = null, analyser = null, visSetup = false;
    function setupVisualizer() {
      if (visSetup) return;
      const audio = document.getElementById('localAudioPlayer');
      const canvas = document.getElementById('visualizer');
      const ctx = canvas.getContext('2d');
      visCtx = new (window.AudioContext || window.webkitAudioContext)();
      const src = visCtx.createMediaElementSource(audio);
      analyser = visCtx.createAnalyser();
      analyser.fftSize = 64;
      src.connect(analyser);
      analyser.connect(visCtx.destination);
      visSetup = true;
      const dataArray = new Uint8Array(analyser.frequencyBinCount);
      function drawBars() {
        requestAnimationFrame(drawBars);
        analyser.getByteFrequencyData(dataArray);
        ctx.fillStyle = '#09090b';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        const barWidth = (canvas.width / dataArray.length) * 1.5;
        let x = 0;
        for (let i = 0; i < dataArray.length; i++) {
          const barHeight = (dataArray[i] / 255) * canvas.height;
          ctx.fillStyle = '#6366f1';
          ctx.fillRect(x, canvas.height - barHeight, barWidth - 2, barHeight);
          x += barWidth;
        }
      }
      drawBars();
    }
    document.getElementById('localAudioPlayer').addEventListener('play', () => {
      setupVisualizer();
      if (visCtx && visCtx.state === 'suspended') visCtx.resume();
    });

    function runCalc() {
      const expr = document.getElementById('calcInput').value.replace(/[^0-9+\-*/().% ]/g, '');
      if (!expr) return;
      try {
        const ans = Function('"use strict";return (' + expr + ')')();
        document.getElementById('calcResult').textContent = '= ' + ans;
        document.getElementById('calcInput').value = ans;
      } catch {
        document.getElementById('calcResult').textContent = 'Invalid math';
      }
    }
    document.getElementById('calcInput').addEventListener('keypress', e => { if (e.key === 'Enter') runCalc(); });

    const qNotes = document.getElementById('quickNotes');
    qNotes.value = localStorage.getItem('ccQuickNotes') || '';
    qNotes.addEventListener('input', () => localStorage.setItem('ccQuickNotes', qNotes.value));
    const themePresets = {
      midnight: 'radial-gradient(circle at 50% 0%, #1e1b4b 0%, #09090b 65%)',
      cyber: 'linear-gradient(135deg, #3b0764 0%, #09090b 60%, #4c0519 100%)',
      matrix: 'radial-gradient(circle at 50% 0%, #052e16 0%, #09090b 65%)',
      oled: 'none'
    };
    function setTheme(name) {
      document.body.style.backgroundImage = themePresets[name];
      localStorage.setItem('ccSavedTheme', name);
      localStorage.removeItem('ccSavedBg');
    }
    function setBgUrl() {
      const url = prompt("Paste image link:");
      if (!url) return;
      document.body.style.backgroundImage = "url('" + url + "')";
      document.body.style.backgroundSize = "cover";
      document.body.style.backgroundPosition = "center";
      localStorage.setItem('ccSavedBg', url);
    }
    function resetBg() {
      localStorage.removeItem('ccSavedBg');
      setTheme('midnight');
    }
    if (localStorage.getItem('ccSavedBg')) {
      document.body.style.backgroundImage = "url('" + localStorage.getItem('ccSavedBg') + "')";
      document.body.style.backgroundSize = "cover";
      document.body.style.backgroundPosition = "center";
    } else if (localStorage.getItem('ccSavedTheme')) {
      setTheme(localStorage.getItem('ccSavedTheme'));
    }

    function updateWorldClocks() {
      const zones = [
        { label: 'NYC', tz: 'America/New_York' },
        { label: 'London', tz: 'Europe/London' },
        { label: 'Tokyo', tz: 'Asia/Tokyo' }
      ];
      const box = document.getElementById('worldClocks');
      if (!box) return;
      box.innerHTML = zones.map(z => {
        const t = new Date().toLocaleTimeString('en-US', { timeZone: z.tz, hour: '2-digit', minute: '2-digit', hour12: true });
        return '<span class="wc-pill"><b>' + z.label + ':</b> ' + t + '</span>';
      }).join('');
    }
    setInterval(updateWorldClocks, 1000);
    updateWorldClocks();

    let aimScore = 0, aimActive = false;
    document.getElementById('aimBest').textContent = localStorage.getItem('ccAimBest') || '0';
    function moveTarget() {
      const arena = document.getElementById('aimArena');
      const target = document.getElementById('aimTarget');
      const maxX = arena.clientWidth - 32;
      const maxY = arena.clientHeight - 32;
      target.style.left = Math.max(4, Math.floor(Math.random() * maxX)) + 'px';
      target.style.top = Math.max(4, Math.floor(Math.random() * maxY)) + 'px';
    }
    function startAimGame() {
      aimScore = 0;
      aimActive = true;
      document.getElementById('aimScore').textContent = '0';
      document.getElementById('aimStartBtn').style.display = 'none';
      const target = document.getElementById('aimTarget');
      target.style.display = 'block';
      moveTarget();
      setTimeout(() => {
        aimActive = false;
        target.style.display = 'none';
        const btn = document.getElementById('aimStartBtn');
        btn.textContent = 'Play Again (' + aimScore + ')';
        btn.style.display = 'block';
        const best = parseInt(localStorage.getItem('ccAimBest') || '0');
        if (aimScore > best) {
          localStorage.setItem('ccAimBest', aimScore);
          document.getElementById('aimBest').textContent = aimScore;
        }
      }, 15000);
    }
    function hitTarget(e) {
      e.stopPropagation();
      if (!aimActive) return;
      aimScore++;
      document.getElementById('aimScore').textContent = aimScore;
      moveTarget();
    }

  </script>

</body>
</html>
