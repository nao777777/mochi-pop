// アプリとして ついかする ボタンと オフラインの じゅんび
{
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('./sw.js').catch(() => {});
  const standalone = matchMedia('(display-mode: standalone), (display-mode: fullscreen)').matches || navigator.standalone;
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  let ask = null;
  const btn = document.createElement('button');
  btn.className = 'btn'; btn.id = 'install'; btn.textContent = 'アプリにする'; btn.hidden = standalone || !ios;
  document.querySelector('#title .row').append(btn);
  const box = document.createElement('section');
  box.className = 'scr shade'; box.id = 'iosHelp'; box.hidden = true; box.style.zIndex = 5;
  box.innerHTML = `<div class="card" style="width:min(420px,100%)"><h2>ホームがめんに ついか</h2>
    <p style="margin:0">1. Safariの 共有ボタン
      <svg width="24" height="28" viewBox="0 0 24 28" fill="none" stroke="#1c6fd6" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-6px"><path d="M8 11H4v14h16V11h-4M12 17V3M7.500 7.500 12 3l4.500 4.500"/></svg> を おす<br>
      2.「ホーム画面に追加」を えらぶ<br>3. ホームの もちの えから あそぼう！</p>
    <button class="btn go" id="iosOk">わかった</button></div>`;
  document.body.append(box);
  document.getElementById('iosOk').onclick = () => { box.hidden = true; };
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); ask = e; btn.hidden = false; });
  addEventListener('appinstalled', () => { btn.hidden = true; });
  btn.onclick = async () => {
    if (!ask) { box.hidden = false; return; }
    ask.prompt(); await ask.userChoice.catch(() => {}); ask = null; btn.hidden = true;
  };
}
