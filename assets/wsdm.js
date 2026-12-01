// Research illustrations use synthetic examples, never experimental predictions.
(() => {
  const exhibit = document.querySelector('.wsdm-exhibit');
  if (!exhibit) return;
  const en = document.documentElement.lang === 'en';
  const tabs = [...exhibit.querySelectorAll('[data-wsdm-tab]')];
  const panels = [...exhibit.querySelectorAll('[data-wsdm-panel]')];
  const tablist = exhibit.querySelector('.wsdm-tabs');
  function activate(key) {
    for (const tab of tabs) {
      const selected = tab.dataset.wsdmTab === key;
      tab.setAttribute('aria-selected', String(selected));
      tab.tabIndex = selected ? 0 : -1;
    }
    for (const panel of panels) panel.hidden = panel.dataset.wsdmPanel !== key;
  }
  tablist.setAttribute('role', 'tablist');
  for (const tab of tabs) {
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-controls', 'wsdm-' + tab.dataset.wsdmTab);
    tab.addEventListener('click', () => activate(tab.dataset.wsdmTab));
    tab.addEventListener('keydown', event => {
      let index = tabs.indexOf(tab);
      if (event.key === 'ArrowRight') index = (index + 1) % tabs.length;
      else if (event.key === 'ArrowLeft') index = (index + tabs.length - 1) % tabs.length;
      else if (event.key === 'Home') index = 0;
      else if (event.key === 'End') index = tabs.length - 1;
      else return;
      event.preventDefault();
      activate(tabs[index].dataset.wsdmTab);
      tabs[index].focus();
    });
  }
  for (const panel of panels) {
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', 'wsdm-tab-' + panel.dataset.wsdmPanel);
    panel.tabIndex = 0;
  }
  function showLinkedPaper() {
    const key = location.hash.replace('#wsdm-', '');
    if (panels.some(panel => panel.dataset.wsdmPanel === key)) activate(key);
  }
  activate('mechedit');
  showLinkedPaper();
  addEventListener('hashchange', showLinkedPaper);
  tablist.hidden = false;
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(entries => {
      exhibit.classList.toggle('wsdm-offscreen', !entries[0].isIntersecting);
    }).observe(exhibit);
  }

  const twin = exhibit.querySelector('.twin-demo');
  const mechanisms = {
    baseline: en ? ['No edit', 'No intervention selected. The shared environment is unchanged.'] : ['未编辑', '尚未选择干预，共享环境保持不变。'],
    shelter: en ? ['Shelter availability', 'The shelter becomes available. Flood forcing and the infrastructure model stay fixed.'] : ['避难所可用性', '避难所变为可用，洪水驱动与基础设施模型保持不变。'],
    route: en ? ['Route assignment', 'The declared route changes. The same environmental trajectory is used for comparison.'] : ['路线分配', '调整声明的路线，继续使用同一条环境演化路径进行比较。']
  };
  for (const button of twin.querySelectorAll('[data-action-choice]')) {
    button.addEventListener('click', () => {
      const action = button.dataset.actionChoice;
      twin.dataset.action = action;
      twin.querySelectorAll('[data-action-choice]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      twin.querySelector('[data-mechanism]').textContent = mechanisms[action][0];
      twin.querySelector('[data-mechanism-status]').textContent = mechanisms[action][1];
    });
  }

  const clock = exhibit.querySelector('.clock-demo');
  const clockStates = en ? {
    '00': 'The target day and the available evidence both support the original state: open.',
    '10': 'Tuesday is the target, but Monday’s evidence cannot establish the later state. Abstain rather than use the future report.',
    '01': 'Wednesday’s report is available, but the query asks about Monday. Preserve the historical answer: open.',
    '11': 'The query asks about Tuesday, and Wednesday’s report is available. The supported answer is now: closed.'
  } : {
    '00': '查询时间与可用证据均对应原始状态：开放。',
    '10': '查询周二状态，但周一的证据无法确认后续状态。此时应拒答，不能借用未来的报告。',
    '01': '周三的报告虽已可得，查询的仍是周一状态。应保持历史答案：开放。',
    '11': '查询周二状态，且周三报告已可得。此时有证据支持的答案是：关闭。'
  };
  for (const button of clock.querySelectorAll('[data-clock-state]')) {
    button.addEventListener('click', () => {
      clock.dataset.clock = button.dataset.clockState;
      clock.querySelectorAll('[data-clock-state]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      clock.querySelector('[data-clock-status]').textContent = clockStates[button.dataset.clockState];
    });
  }

  const conserve = exhibit.querySelector('.conserve-demo');
  const range = conserve.querySelector('#copy-count');
  const distinctButton = conserve.querySelector('.distinct-toggle');
  let distinct = false;
  function updateEvidence() {
    const count = Number(range.value);
    conserve.dataset.distinct = String(distinct);
    conserve.querySelectorAll('[data-copy]').forEach(card => {
      card.hidden = Number(card.dataset.copy) >= count;
      card.classList.toggle('has-distinct', distinct && Number(card.dataset.copy) === count - 1);
    });
    conserve.querySelector('[data-pages]').textContent = String(count);
    conserve.querySelector('[data-facts]').textContent = distinct ? '2' : '1';
    conserve.querySelector('[data-conserve-title]').textContent = en
      ? (distinct ? 'Repeated A. Distinct B.' : 'Many pages. One fact.')
      : (distinct ? '重复的 A，不同的 B。' : '多个页面，同一事实。');
    conserve.querySelector('.extra-fact').hidden = !distinct;
    distinctButton.setAttribute('aria-pressed', String(distinct));
    distinctButton.textContent = en ? (distinct ? 'Remove fact B' : 'Add a distinct fact B') : (distinct ? '移除事实 B' : '加入不同的事实 B');
    conserve.querySelector('[data-conserve-status]').textContent = en
      ? (distinct ? `${count} ${count === 1 ? 'page carries' : 'pages carry'} A, and one also carries B. Preserve 2 distinct facts.` : `${count} ${count === 1 ? 'page carries' : 'pages repeat'} A. The evidence count stays at 1.`)
      : (distinct ? `${count} 个页面包含 A，其中一个还包含 B。保留 2 项不同的证据。` : `${count} 个页面${count === 1 ? '包含' : '重复'} A，独有证据仍只有 1 项。`);
  }
  range.addEventListener('input', updateEvidence);
  distinctButton.addEventListener('click', () => { distinct = !distinct; updateEvidence(); });
  updateEvidence();
})();
