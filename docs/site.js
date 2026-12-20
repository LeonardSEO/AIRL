const byId = id => document.getElementById(id);
const meanings = {
  open: 'Trainers must share runnable weights, code, data information and public credit. Closed models require separate permission.',
  attribution: 'Trainers must publish a searchable credit record. The trained model can stay private.',
  commercial: 'Commercial training requires prior permission. Noncommercial training can stay private.',
  notrain: 'All training requires separate permission, even for personal and research projects.'
};
let pair;
const file = (data, type) => URL.createObjectURL(new Blob([data], {type}));
function select() {
  const key = document.querySelector('input:checked').value;
  pair = catalog[key];
  const id = pair.policy.identifier;
  byId('name').textContent = id.split('-1.0')[0];
  byId('draft').textContent = 'Public draft ' + pair.policy.draft;
  byId('summary').textContent = meanings[key];
  byId('terms').href = 'https://github.com/LeonardSEO/AIRL/blob/main/licenses/' + id + '.txt';
  const json = byId('json');
  if (json.href) URL.revokeObjectURL(json.href);
  json.href = file(JSON.stringify(pair.policy, null, 2) + '\n', 'application/json');
}
byId('year').value = new Date().getFullYear();
byId('holder').oninput = e => e.target.setCustomValidity('');
document.querySelector('form').onsubmit = e => {
  e.preventDefault();
  const holder = byId('holder');
  const name = holder.value.trim();
  if (!name || /[\p{C}\p{Zl}\p{Zp}]/u.test(name)) {
    holder.setCustomValidity('Enter a printable name.');
    return holder.reportValidity();
  }
  const link = document.createElement('a');
  link.href = file(pair.text.replace('[YEAR] [RIGHTS HOLDER]', () => byId('year').valueAsNumber + ' ' + name), 'text/plain');
  link.download = 'LICENSE';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 5000);
};
function timeline() {
  const days = Number(byId('duration').value);
  byId('days').textContent = days + (days === 1 ? ' day' : ' days');
  const schedule = byId('schedule');
  schedule.replaceChildren();
  function add(label, day) {
    const item = document.createElement('span');
    const date = document.createElement('b');
    date.textContent = 'Day ' + day;
    item.append(label, date);
    schedule.append(item);
  }
  for (let d = 90; d < days; d += 90) add('Checkpoint', d);
  add('Run ends', days);
  add('Final release by', Math.min(days + 30, Math.ceil(days / 90) * 90));
}
byId('duration').oninput = timeline;
timeline();
document.querySelectorAll('input[type=radio]').forEach(r => r.onchange = select);
select();
document.querySelectorAll('.cmd button').forEach(button => {
  button.onclick = async () => {
    try {
      await navigator.clipboard.writeText(button.previousElementSibling.textContent);
      button.textContent = 'Copied';
    } catch {
      button.textContent = 'Copy manually';
    }
    setTimeout(() => button.textContent = 'Copy', 2000);
  };
});
