const btn = document.getElementById('consultar');
const select = document.getElementById('municipio-ibge');
const status = document.getElementById('ibge-status');
let dados = [];
btn.addEventListener('click', async () => {
  btn.disabled = true;
  select.disabled = true;
  status.textContent = 'Consultando IBGE...';
  try {
    const response = await fetch('/api/ibge/municipios');
    if (!response.ok) throw new Error('IBGE indisponível');
    dados = await response.json();
    select.replaceChildren(new Option('Selecione um município', ''));
    dados.forEach((item, i) => select.add(new Option(item.municipio, String(i))));
    select.disabled = false;
    status.textContent = `${dados.length} municípios retornados pelo IBGE. Selecione um.`;
  } catch (_) {
    status.textContent = 'IBGE indisponível no momento. Preencha manualmente ou tente novamente.';
  } finally { btn.disabled = false; }
});
select.addEventListener('change', () => {
  if (select.value === '') return;
  const item = dados[Number(select.value)];
  for (const [key, value] of Object.entries(item)) {
    document.getElementById('cadastro').elements.namedItem(key).value = value;
  }
});
