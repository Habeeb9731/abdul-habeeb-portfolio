// The AI summary under the meta row of each case study, with up to 5 follow-up questions per
// project per day. Answered by functions/api/case.js; the summary is written once and cached there.
// If the API isn't there (local preview) or fails, the card quietly removes itself.
(() => {
  const slug = document.currentScript?.dataset.slug;
  const meta = document.querySelector('.cs-meta');
  if (!slug || !meta || document.querySelector('.cs-ai')) return;

  const TEXT = {
    en: {
      tag: 'AI summary', by: 'Written by AI from this case study. It can make mistakes.',
      ask: 'Ask a follow-up', placeholder: name => `Ask about ${name}…`, send: 'Send question',
      left: n => n === 1 ? '1 question left for this project today' : `${n} questions left for this project today`,
      done: 'That’s all the questions for this project today. Read on below, or email Habeeb at hello@abdulhabeeb.com.',
      offTopic: 'I can only answer questions about this project and Habeeb’s work on it.',
      error: 'Something went wrong on my side. Please try again in a moment.',
    },
    de: {
      tag: 'KI-Zusammenfassung', by: 'Von einer KI aus dieser Fallstudie erstellt. Sie kann Fehler machen.',
      ask: 'Nachfragen', placeholder: name => `Frag etwas zu ${name}…`, send: 'Frage senden',
      left: n => n === 1 ? 'Heute noch 1 Frage zu diesem Projekt' : `Heute noch ${n} Fragen zu diesem Projekt`,
      done: 'Das waren alle Fragen zu diesem Projekt für heute. Lies unten weiter oder schreib Habeeb an hello@abdulhabeeb.com.',
      offTopic: 'Ich beantworte nur Fragen zu diesem Projekt und Habeebs Arbeit daran.',
      error: 'Da ist etwas schiefgelaufen. Versuch es gleich noch einmal.',
    },
  };
  const lang = () => (document.documentElement.lang === 'de' ? 'de' : 'en');
  const t = () => TEXT[lang()];
  const name = (document.querySelector('.cs-hero h1')?.textContent || '').trim() || 'this project';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let ownerKey = null;
  try { ownerKey = localStorage.getItem('ask-owner'); } catch { /* storage blocked */ }

  const spark = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5c.5 4.3 2.2 6 6.5 6.5-4.3.5-6 2.2-6.5 6.5-.5-4.3-2.2-6-6.5-6.5 4.3-.5 6-2.2 6.5-6.5Z"/><path d="M18.5 15.5c.2 1.6.9 2.3 2.5 2.5-1.6.2-2.3.9-2.5 2.5-.2-1.6-.9-2.3-2.5-2.5 1.6-.2 2.3-.9 2.5-2.5Z"/></svg>';
  const root = document.createElement('section');
  root.className = 'cs-ai is-loading';
  root.setAttribute('aria-busy', 'true');
  root.innerHTML = `
    <div class="cs-ai-main">
      <p class="cs-ai-top"><span class="cs-ai-tag">${spark}<b></b></span><span class="cs-ai-by"></span></p>
      <div class="cs-ai-sum" aria-live="polite"><i></i><i></i><i></i></div>
      <ul class="cs-ai-points"></ul>
    </div>
    <div class="cs-ai-chat">
      <p class="cs-ai-ask"></p>
      <div class="cs-ai-thread" aria-live="polite"></div>
      <div class="cs-ai-chips"></div>
      <form class="cs-ai-form">
        <input type="text" maxlength="300" autocomplete="off" />
        <button type="submit"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg></button>
      </form>
      <p class="cs-ai-left"></p>
    </div>`;
  meta.after(root);

  const $ = s => root.querySelector(s);
  const sum = $('.cs-ai-sum'), points = $('.cs-ai-points'), thread = $('.cs-ai-thread'), chips = $('.cs-ai-chips');
  const form = $('.cs-ai-form'), input = form.querySelector('input'), sendBtn = form.querySelector('button'), left = $('.cs-ai-left');
  const history = [];
  let remaining = 5, busy = false, data = null;

  const api = body => fetch('/api/case', {
    method: 'POST',
    headers: { 'content-type': 'application/json', ...(ownerKey ? { 'x-ask-owner': ownerKey } : {}) },
    body: JSON.stringify({ slug, lang: lang(), ...body }),
  });

  function syncText() {
    const x = t();
    $('.cs-ai-tag b').textContent = x.tag;
    $('.cs-ai-by').textContent = x.by;
    $('.cs-ai-ask').textContent = x.ask;
    input.placeholder = input.disabled ? '' : x.placeholder(name);
    input.setAttribute('aria-label', x.placeholder(name));
    sendBtn.setAttribute('aria-label', x.send);
    showLeft();
  }

  function showLeft() {
    if (remaining === null) { left.textContent = ''; return; }
    left.textContent = remaining > 0 ? t().left(remaining) : '';
    if (remaining <= 0 && !input.disabled) {
      input.disabled = sendBtn.disabled = true;
      input.placeholder = '';
      chips.replaceChildren();
      say('bot', t().done, 'is-note');
    }
  }

  // The summary appears word by word, the way a reply is written.
  function write(el, text) {
    el.replaceChildren();
    const words = text.split(/(\s+)/);
    if (reduced) { el.textContent = text; return; }
    const step = Math.min(28, 900 / words.length);
    words.forEach((w, i) => {
      if (!w.trim()) { el.append(w); return; }
      const s = document.createElement('span');
      s.textContent = w;
      s.style.animationDelay = `${Math.round(i * step)}ms`;
      el.append(s);
    });
  }

  function render() {
    root.classList.remove('is-loading');
    root.removeAttribute('aria-busy');
    write(sum, data.summary);
    points.replaceChildren(...data.highlights.map(h => Object.assign(document.createElement('li'), { textContent: h })));
    if (!input.disabled) {
      chips.replaceChildren(...data.questions.map(q => {
        const b = document.createElement('button');
        b.type = 'button';
        b.textContent = q;
        return b;
      }));
    }
  }

  async function load() {
    try {
      const res = await api({ action: 'summary' });
      const body = await res.json().catch(() => null);
      if (!res.ok || !body?.summary) throw new Error(res.status);
      data = { summary: body.summary, highlights: body.highlights || [], questions: body.questions || [] };
      if ('remaining' in body) remaining = body.remaining;
      render();
      showLeft();
    } catch {
      if (!data) root.remove();
    }
  }

  function say(role, text, extra = '') {
    const p = document.createElement('p');
    p.className = `cs-ai-msg is-${role}${extra ? ' ' + extra : ''}`;
    p.textContent = text;
    thread.append(p);
    root.classList.add('has-thread');
    return p;
  }

  async function ask(question) {
    question = question.trim().slice(0, 300);
    if (!question || busy || input.disabled) return;
    busy = true;
    sendBtn.disabled = true;
    chips.querySelectorAll('button').forEach(b => { if (b.textContent === question) b.remove(); });
    say('user', question);
    input.value = '';
    const wait = say('bot', '', 'is-wait');
    wait.innerHTML = '<i></i><i></i><i></i>';
    try {
      const res = await api({ action: 'ask', question, history });
      const body = await res.json().catch(() => ({}));
      wait.remove();
      if (res.status === 429) { remaining = 0; showLeft(); return; }
      if (!res.ok) { say('bot', t().error, 'is-note'); return; }
      if (body.on_topic) {
        write(say('bot', ''), body.answer);
        history.push({ role: 'user', content: question }, { role: 'assistant', content: body.answer });
        history.splice(0, Math.max(0, history.length - 8));
      } else {
        say('bot', t().offTopic, 'is-note');
      }
      if ('remaining' in body) { remaining = body.remaining; showLeft(); }
    } catch {
      wait.remove();
      say('bot', t().error, 'is-note');
    } finally {
      busy = false;
      if (!input.disabled) sendBtn.disabled = false;
    }
  }

  form.addEventListener('submit', e => { e.preventDefault(); ask(input.value); });
  chips.addEventListener('click', e => { const b = e.target.closest('button'); if (b) ask(b.textContent); });

  syncText();
  load();
  // The page's DE/EN switch: new labels, and the summary in that language (cached on the server too).
  new MutationObserver(() => { syncText(); if (data) load(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
})();
