let lastResult = null;

const form = document.getElementById('calcForm');
const resultBox = document.getElementById('resultBox');
const errorBox = document.getElementById('errorBox');
const submitBtn = document.getElementById('submitBtn');
const saveBtn = document.getElementById('saveBtn');
const scenarioName = document.getElementById('scenarioName');
const scenariosBox = document.getElementById('scenariosBox');

const FIELD_NAMES = {
  fuel: 'Расход топлива',
  liters_per_100km: 'Расход топлива',
  payload: 'Полезная нагрузка',
  weightp: 'Полезная нагрузка',
  unit_weight: 'Масса машины',
  empty_kg: 'Масса пустой',
  full_kg: 'Масса снаряжённой',
  crew: 'Экипаж',
  crew_size: 'Экипаж',
  units: 'Количество машин',
  unit_quantity: 'Количество машин',
  distance_km: 'Дистанция',
  distance: 'Дистанция',
  cargo_mass_kg: 'Масса груза',
  cargo_weight: 'Масса груза'
};

const LIMITS = {
  fuel: { min: 0.1, max: 200 },
  payload: { min: 1 },
  empty: { min: 1 },
  curb: { min: 1 },
  crew: { min: 1, max: 20 },
  units: { min: 1 },
  distance: { min: 0.1 },
  cargo: { min: 1 }
};

function readField(id, label) {
  const el = document.getElementById(id);
  const val = Number(el.value);
  const lim = LIMITS[id];
  if (el.value === '' || Number.isNaN(val)) {
    throw new Error(`Поле «${label}» должно быть числом.`);
  }
  if (lim.min !== undefined && val < lim.min) {
    throw new Error(`Поле «${label}» должно быть не меньше ${lim.min}.`);
  }
  if (lim.max !== undefined && val > lim.max) {
    throw new Error(`Поле «${label}» должно быть не больше ${lim.max}.`);
  }
  return val;
}

function formatValidationError(detail) {
  if (!Array.isArray(detail)) return String(detail);
  return detail.map(item => {
    const loc = item.loc || [];
    const key = loc[loc.length - 1];
    const name = FIELD_NAMES[key] || key;
    if (item.type === 'less_than_equal') return `Поле «${name}»: не больше ${item.ctx?.le}.`;
    if (item.type === 'greater_than') return `Поле «${name}»: больше ${item.ctx?.gt}.`;
    if (item.type === 'greater_than_equal') return `Поле «${name}»: не меньше ${item.ctx?.ge}.`;
    if (item.type === 'missing') return `Поле «${name}»: обязательное.`;
    return `Поле «${name}»: ${item.msg || 'некорректное значение'}.`;
  });
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  errorBox.innerHTML = '';
  submitBtn.disabled = true;
  submitBtn.textContent = 'Расчёт…';

  let payload;
  try {
    payload = {
      fuel: { liters_per_100km: readField('fuel', 'Расход топлива') },
      payload: { weightp: readField('payload', 'Полезная нагрузка') },
      unit_weight: {
        empty_kg: readField('empty', 'Масса пустой'),
        full_kg: readField('curb', 'Масса снаряжённой')
      },
      crew: { crew_size: readField('crew', 'Экипаж') },
      units: { unit_quantity: readField('units', 'Количество машин') },
      distance_km: { distance: readField('distance', 'Дистанция') },
      cargo_mass_kg: { cargo_weight: readField('cargo', 'Масса груза') }
    };
  } catch (err) {
    errorBox.innerHTML = `<div class="error">${err.message}</div>`;
    submitBtn.disabled = false;
    submitBtn.textContent = 'Рассчитать';
    return;
  }

  try {
    const res = await fetch('/calc/convoy', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      const lines = err.detail ? formatValidationError(err.detail) : [`Ошибка ${res.status}`];
      throw new Error(lines.join('<br>'));
    }
    const data = await res.json();
    lastResult = data;
    renderResult(data);
  } catch (err) {
    errorBox.innerHTML = `<div class="error">${err.message}</div>`;
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = 'Рассчитать';
  }
});

function renderResult(r) {
  resultBox.classList.remove('result-empty');
  resultBox.innerHTML = `
    <div class="result-row"><span class="label">Топливо на рейс (туда-обратно)</span><span class="value">${r.fuel.per_trip_l} л</span></div>
    <div class="result-row"><span class="label">Полезная нагрузка за рейс</span><span class="value">${r.payload.total_kg} кг</span></div>
    <div class="result-row"><span class="label">Число рейсов</span><span class="value khaki">${r.trips}</span></div>
    <div class="result-row"><span class="label">Общий расход топлива</span><span class="value khaki">${r.total_fuel_l} л</span></div>
    <div class="result-row"><span class="label">Масса колонны в движении</span><span class="value">${r.convoy_weight.total_kg} кг</span></div>
    <div class="result-row"><span class="label">Суммарный экипаж</span><span class="value">${r.crew.total} чел.</span></div>
  `;
}

saveBtn.addEventListener('click', async () => {
  if (!lastResult) {
    alert('Сначала выполните расчёт');
    return;
  }
  const name = scenarioName.value.trim() || 'Без названия';
  const body = {
    name,
    liters_per_100km: Number(document.getElementById('fuel').value),
    weightp: Number(document.getElementById('payload').value),
    empty_kg: Number(document.getElementById('empty').value),
    full_kg: Number(document.getElementById('curb').value),
    crew_size: Number(document.getElementById('crew').value),
    unit_quantity: Number(document.getElementById('units').value),
    distance: Number(document.getElementById('distance').value),
    cargo_weight: Number(document.getElementById('cargo').value)
  };
  try {
    const res = await fetch('/scenarios', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.detail ? formatValidationError(err.detail).join('<br>') : `Ошибка ${res.status}`);
    }
    scenarioName.value = '';
    await loadScenarios();
  } catch (e) {
    alert('Не удалось сохранить: ' + e.message);
  }
});

async function loadScenarios() {
  try {
    const res = await fetch('/scenarios');
    if (!res.ok) return;
    const list = await res.json();
    if (list.length === 0) {
      scenariosBox.className = 'result-empty';
      scenariosBox.textContent = 'Сохранённых сценариев нет';
      return;
    }
    scenariosBox.className = '';
    scenariosBox.innerHTML = list.map(s => `
      <div class="result-row">
        <span class="label">${s.name} <small>(${new Date(s.created_at).toLocaleString()})</small></span>
        <span class="value khaki">${s.total_fuel_l} л · ${s.trips} рейс. · ${s.convoy_weight_kg} кг · ${s.total_crew} чел.</span>
      </div>`).join('');
  } catch (e) {
  }
}

loadScenarios();