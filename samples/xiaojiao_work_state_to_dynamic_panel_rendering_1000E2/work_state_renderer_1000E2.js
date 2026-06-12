
(function () {
  const stateId = document.body.dataset.stateId;
  const fixture = window.WORK_STATE_FIXTURE;
  const state = fixture.states.find((item) => item.state_id === stateId);
  if (!state) throw new Error("missing state: " + stateId);

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
  }
  function chips(items, cls = "pill") {
    return items.map((item) => `<span class="${cls}">${escapeHtml(item.label || item)}</span>`).join("");
  }
  function actions(items) {
    return `<section class="actions">${items.map((item, index) => `<span class="button${index === 0 ? " primary" : ""}">${escapeHtml(item.label)}</span>`).join("")}</section>`;
  }
  function knownFields(fields) {
    const rows = Object.entries(fields || {}).map(([key, value]) => `<div class="field-row"><span>${escapeHtml(key)}</span><b>${escapeHtml(value)}</b></div>`).join("");
    return rows ? `<section class="card"><div class="section-label">已知</div><div class="field-list">${rows}</div></section>` : "";
  }
  function missingFields(fields) {
    return fields && fields.length ? `<section class="card"><div class="section-label">待补充</div><div class="chips">${fields.map((item) => `<span class="field-chip">${escapeHtml(item)}</span>`).join("")}</div></section>` : "";
  }
  function optionGroups(groups) {
    if (!groups || !groups.length) return "";
    return `<section class="panel group-stack">${groups.map((group) => `<section class="field-group"><div class="field-label">${escapeHtml(group.label)}</div><div class="choices">${chips(group.options)}</div></section>`).join("")}</section>`;
  }
  function progress() {
    if (!state.step_index) return "";
    const width = Math.round((state.step_index / 5) * 100);
    return `<div class="progress"><span>第 ${state.step_index} / 5 步</span><div class="progress-track"><div class="progress-fill" style="width:${width}%"></div></div></div>`;
  }
  function onboarding() {
    const groups = optionGroups(state.option_groups);
    const options = state.options && state.options.length ? `<section class="panel choices">${chips(state.options)}</section>` : "";
    return `
      ${progress()}
      <section class="stage">
        <section class="hero">
          <div class="avatar">教</div>
          <div>
            <div class="byline"><span class="dot"></span><span>小教</span></div>
            <h1>${escapeHtml(state.question)}</h1>
          </div>
        </section>
        ${groups || options}
        ${actions(state.available_actions)}
      </section>`;
  }
  function completion() {
    return `
      ${progress()}
      <section class="stage">
        <section class="hero">
          <div class="avatar">✓</div>
          <div>
            <h1>${escapeHtml(state.question)}</h1>
          </div>
        </section>
        ${knownFields(state.known_fields)}
        ${missingFields(state.missing_fields)}
        ${actions(state.available_actions)}
      </section>`;
  }
  function dashboard() {
    const panels = (state.dynamic_panels || []).map((panel, index) => `
      <article class="card${index === 0 ? " accent" : ""}">
        <h3>${escapeHtml(panel.title)}</h3>
        <div class="field-list">
          <div class="field-row"><span>状态</span><b>${escapeHtml(panel.status_label || panel.status)}</b></div>
          <div class="field-row"><span>显示</span><b>${escapeHtml((panel.visible_labels || panel.visible_fields).join(" / "))}</b></div>
          <div class="field-row"><span>待补</span><b>${escapeHtml(panel.missing_info.join(" / "))}</b></div>
        </div>
        <div class="actions" style="margin-top:12px">${panel.available_actions.map((label) => `<span class="button">${escapeHtml(label)}</span>`).join("")}</div>
      </article>`).join("");
    return `
      <section class="dashboard">
        <section>
          <h1>${escapeHtml(state.question)}</h1>
        </section>
        <section class="dashboard-grid">
          ${panels}
          <article class="card">
            <h3>小教建议</h3>
            <div class="actions"><span class="button primary">生成草稿</span><span class="button">补教材目录</span></div>
          </article>
        </section>
      </section>`;
  }
  function render() {
    document.getElementById("app").innerHTML = state.visible_panel === "dashboard_preview" ? dashboard() : state.visible_panel === "initialization_complete" ? completion() : onboarding();
  }
  render();
}());
