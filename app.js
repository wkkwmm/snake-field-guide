const FILTER_OPTIONS = {
  colors: ["绿色", "褐色", "黑色", "黄色", "红色", "灰色"],
  patterns: ["纯色", "环纹", "横纹", "纵纹", "斑点", "菱形斑", "杂色", "棋盘格"],
  habitats: ["水边", "林地", "农田", "住宅附近", "山地", "灌丛", "道路", "湿地"],
  body: ["细长", "中等", "粗壮"],
  features: ["尾尖偏红", "浅色唇线", "体侧纵线", "颈部可膨扁", "眼后黑纹", "体型很大", "鳞片起棱", "夜行"],
  tongue: ["红色", "黑色", "其他"],
};

const FEATURE_MATCHERS = {
  尾尖偏红: ["尾尖偏红", "尾尖常呈红褐色", "尾尖通常带红褐色", "红褐色"],
  浅色唇线: ["浅色唇线", "唇侧浅色线", "浅色线", "唇侧"],
  体侧纵线: ["体侧纵线", "体侧可能有浅色细线", "浅色纵纹", "体侧可能有纵线"],
  颈部可膨扁: ["颈部可膨扁", "可立起前身", "可竖起前身"],
  眼后黑纹: ["眼后黑色眉纹", "黑色眉纹", "眼后有一条明显的黑色眉纹"],
  体型很大: ["体型很大", "可达 2 米以上", "可达 3 米以上", "体型大而粗壮"],
  鳞片起棱: ["鳞片起棱", "鳞片起棱明显"],
  夜行: ["夜间", "夜行"],
};

const SMART_RULES = [
  { group: "colors", value: "绿色", terms: ["绿色", "翠绿", "青绿", "通体绿", "草绿"] },
  { group: "colors", value: "褐色", terms: ["褐色", "棕色", "土色", "褐灰"] },
  { group: "colors", value: "黑色", terms: ["黑色", "黑底", "乌黑", "全黑"] },
  { group: "colors", value: "黄色", terms: ["黄色", "黄底", "金黄", "橙黄"] },
  { group: "colors", value: "红色", terms: ["红色", "红底", "赤红"] },
  { group: "colors", value: "灰色", terms: ["灰色", "灰褐", "青灰"] },
  { group: "patterns", value: "纯色", terms: ["纯色", "通体一色", "没有花纹", "无明显花纹"] },
  { group: "patterns", value: "环纹", terms: ["环纹", "一圈一圈", "环带", "白环", "黑环", "黄环"] },
  { group: "patterns", value: "横纹", terms: ["横纹", "横带"] },
  { group: "patterns", value: "纵纹", terms: ["纵纹", "竖纹", "纵向条纹", "背线"] },
  { group: "patterns", value: "斑点", terms: ["斑点", "大斑", "圆斑", "黑斑"] },
  { group: "patterns", value: "菱形斑", terms: ["菱形", "菱形斑"] },
  { group: "patterns", value: "杂色", terms: ["杂色", "斑驳", "花花的", "混色"] },
  { group: "patterns", value: "棋盘格", terms: ["棋盘", "方格", "格纹"] },
  { group: "habitats", value: "水边", terms: ["水边", "水塘", "溪流", "河边", "沟渠", "水池", "湿地"] },
  { group: "habitats", value: "林地", terms: ["林地", "树林", "林下", "森林", "树丛"] },
  { group: "habitats", value: "农田", terms: ["农田", "田边", "田地", "稻田", "果园", "菜地"] },
  { group: "habitats", value: "住宅附近", terms: ["住宅", "房屋", "院子", "家门口", "室内", "厕所"] },
  { group: "habitats", value: "山地", terms: ["山地", "山上", "山坡", "海拔"] },
  { group: "habitats", value: "灌丛", terms: ["灌丛", "草丛", "灌木", "杂草"] },
  { group: "habitats", value: "道路", terms: ["道路", "公路", "路边", "马路", "小径"] },
  { group: "habitats", value: "湿地", terms: ["湿地", "沼泽", "泥塘"] },
  { group: "body", value: "细长", terms: ["细长", "很细", "瘦长", "又细又长"] },
  { group: "body", value: "中等", terms: ["中等", "不算粗", "筷子粗", "手指粗"] },
  { group: "body", value: "粗壮", terms: ["粗壮", "很粗", "手臂粗", "身体很粗"] },
  { group: "features", value: "尾尖偏红", terms: ["红尾", "尾巴红", "尾巴尖红", "尾巴尖有点红", "尾巴尖有一点红", "尾巴尖发红", "尾尖红", "焦尾"] },
  { group: "features", value: "浅色唇线", terms: ["白唇", "唇线", "嘴边白", "嘴唇白"] },
  { group: "features", value: "体侧纵线", terms: ["体侧纵线", "侧线", "身体侧面有线", "侧面白线"] },
  { group: "features", value: "颈部可膨扁", terms: ["颈部膨扁", "脖子变扁", "脖子鼓起", "立起来", "昂起头"] },
  { group: "features", value: "眼后黑纹", terms: ["黑眉", "眼后黑纹", "眼后黑线", "黑色眉纹"] },
  { group: "features", value: "体型很大", terms: ["很大", "很大条", "体型大", "两米", "两米多", "三米"] },
  { group: "features", value: "鳞片起棱", terms: ["鳞片起棱", "鳞片粗糙", "鳞片有棱"] },
  { group: "features", value: "夜行", terms: ["晚上", "夜间", "夜里", "半夜", "夜行"] },
  { group: "tongue", value: "红色", terms: ["红信", "红舌头", "舌头红", "蛇信红"] },
  { group: "tongue", value: "黑色", terms: ["黑信", "黑舌头", "舌头黑", "蛇信黑"] },
  { group: "tongue", value: "其他", terms: ["蓝信", "蓝色舌头", "黄信", "黄色舌头"] },
];

const PROVINCES = [
  "云南", "四川", "贵州", "广西", "广东", "海南", "福建", "浙江", "江西", "湖南", "湖北", "安徽",
  "江苏", "河南", "河北", "山东", "山西", "陕西", "甘肃", "青海", "宁夏", "新疆", "西藏", "内蒙古",
  "辽宁", "吉林", "黑龙江", "北京", "天津", "上海", "重庆", "台湾", "香港", "澳门",
];

const state = {
  snakes: [],
  credits: {},
  byId: new Map(),
  filters: {
    query: "",
    location: "",
    colors: new Set(),
    patterns: new Set(),
    habitats: new Set(),
    body: "",
    features: new Set(),
    tongue: new Set(),
    risk: "all",
  },
  catalogQuery: "",
  compare: [],
  currentView: "search",
  lastFocused: null,
  toastTimer: null,
};

const elements = {};

document.addEventListener("DOMContentLoaded", init);

async function init() {
  cacheElements();
  bindStaticEvents();
  renderFilterOptions();
  setLoadingState();

  try {
    const [snakesResponse, extraResponse, creditsResponse] = await Promise.all([
      fetch("data/snakes.json"),
      fetch("data/snakes-extra.json"),
      fetch("data/image-credits.json"),
    ]);
    if (!snakesResponse.ok || !extraResponse.ok || !creditsResponse.ok) {
      throw new Error("物种数据加载失败");
    }
    state.snakes = [...(await snakesResponse.json()), ...(await extraResponse.json())];
    state.credits = await creditsResponse.json();
    state.byId = new Map(state.snakes.map((snake) => [snake.id, snake]));
    const total = document.getElementById("species-total");
    if (total) total.textContent = String(state.snakes.length);
    renderCredits();
    renderCatalog();
    updateResults();
    handleLocationHash({ initial: true });
  } catch (error) {
    console.error(error);
    showLoadError();
  }
}

function cacheElements() {
  const ids = [
    "hero-search",
    "name-search",
    "smart-description",
    "smart-parse",
    "smart-status",
    "reset-filters",
    "location-select",
    "color-options",
    "pattern-options",
    "habitat-options",
    "body-options",
    "feature-options",
    "tongue-options",
    "risk-options",
    "results-grid",
    "results-empty",
    "result-count",
    "results-description",
    "result-method",
    "active-clues",
    "empty-reset",
    "open-guide",
    "catalog-search",
    "catalog-count",
    "catalog-grid",
    "catalog-empty",
    "credits-grid",
    "compare-tray",
    "compare-tray-names",
    "compare-clear",
    "compare-open",
    "species-dialog",
    "species-dialog-content",
    "compare-dialog",
    "compare-content",
    "toast",
  ];
  ids.forEach((id) => {
    elements[camelCase(id)] = document.getElementById(id);
  });
  elements.views = [...document.querySelectorAll("[data-view]")];
  elements.viewLinks = [...document.querySelectorAll("[data-view-link]")];
}

function bindStaticEvents() {
  elements.heroSearch.addEventListener("submit", (event) => {
    event.preventDefault();
    state.filters.query = elements.nameSearch.value.trim();
    updateResults();
    scrollToResults();
  });

  document.querySelectorAll("[data-quick-query]").forEach((button) => {
    button.addEventListener("click", () => {
      elements.nameSearch.value = button.dataset.quickQuery;
      state.filters.query = button.dataset.quickQuery;
      updateResults();
      scrollToResults();
    });
  });

  elements.smartParse.addEventListener("click", parseSmartDescription);
  elements.resetFilters.addEventListener("click", resetAllFilters);
  elements.emptyReset.addEventListener("click", resetAllFilters);
  elements.locationSelect.addEventListener("change", () => {
    state.filters.location = elements.locationSelect.value;
    updateResults();
  });

  document.querySelectorAll("[data-filter-group]").forEach((container) => {
    container.addEventListener("click", (event) => {
      const chip = event.target.closest(".chip");
      if (!chip) return;
      toggleChip(container.dataset.filterGroup, chip.dataset.value);
    });
  });

  elements.riskOptions.addEventListener("click", (event) => {
    const button = event.target.closest("[data-risk]");
    if (!button) return;
    state.filters.risk = button.dataset.risk;
    syncRiskButtons();
    updateResults();
  });

  elements.activeClues.addEventListener("click", (event) => {
    const button = event.target.closest("[data-remove-clue]");
    if (!button) return;
    removeClue(button.dataset.removeClue, button.dataset.value || "");
  });

  elements.catalogSearch.addEventListener("input", () => {
    state.catalogQuery = elements.catalogSearch.value.trim();
    renderCatalog();
  });

  [elements.resultsGrid, elements.catalogGrid].forEach((grid) => {
    grid.addEventListener("click", (event) => {
      const openButton = event.target.closest("[data-open-species]");
      if (openButton) {
        openSpecies(openButton.dataset.openSpecies, true);
        return;
      }
      const compareButton = event.target.closest("[data-compare]");
      if (compareButton) {
        toggleCompare(compareButton.dataset.compare);
      }
    });
  });

  elements.compareClear.addEventListener("click", () => {
    state.compare = [];
    syncCompareState();
  });

  elements.compareOpen.addEventListener("click", openCompareDialog);

  document.addEventListener("click", (event) => {
    const dialogClose = event.target.closest("[data-close-dialog]");
    if (dialogClose) {
      const dialog = document.getElementById(dialogClose.dataset.closeDialog);
      if (dialog?.open) dialog.close();
      return;
    }

    const viewTarget = event.target.closest("[data-view-target]");
    if (viewTarget) {
      window.location.hash = viewTarget.dataset.viewTarget;
    }
  });

  elements.speciesDialogContent.addEventListener("click", (event) => {
    const lookalike = event.target.closest("[data-open-species]");
    if (lookalike) {
      openSpecies(lookalike.dataset.openSpecies, true);
      return;
    }
    const compareButton = event.target.closest("[data-compare]");
    if (compareButton) {
      toggleCompare(compareButton.dataset.compare);
    }
  });

  elements.speciesDialog.addEventListener("click", (event) => {
    if (event.target === elements.speciesDialog) elements.speciesDialog.close();
  });
  elements.compareDialog.addEventListener("click", (event) => {
    if (event.target === elements.compareDialog) elements.compareDialog.close();
  });
  elements.speciesDialog.addEventListener("close", onSpeciesDialogClose);

  window.addEventListener("hashchange", () => handleLocationHash());
  window.addEventListener("popstate", () => handleLocationHash());
}

function renderFilterOptions() {
  Object.entries(FILTER_OPTIONS).forEach(([group, values]) => {
    const container = elements[`${singularGroup(group)}Options`] || document.getElementById(`${singularGroup(group)}-options`);
    if (!container) return;
    container.replaceChildren(
      ...values.map((value) => {
        const button = document.createElement("button");
        button.className = "chip";
        button.type = "button";
        button.dataset.value = value;
        button.setAttribute("aria-pressed", "false");
        button.textContent = value;
        return button;
      })
    );
  });
}

function singularGroup(group) {
  return {
    colors: "color",
    patterns: "pattern",
    habitats: "habitat",
    body: "body",
    features: "feature",
    tongue: "tongue",
  }[group];
}

function toggleChip(group, value) {
  if (group === "body") {
    state.filters.body = state.filters.body === value ? "" : value;
  } else {
    const collection = state.filters[group];
    if (!(collection instanceof Set)) return;
    if (collection.has(value)) collection.delete(value);
    else collection.add(value);
  }
  syncFilterChips();
  updateResults();
}

function syncFilterChips() {
  document.querySelectorAll("[data-filter-group] .chip").forEach((chip) => {
    const group = chip.closest("[data-filter-group]").dataset.filterGroup;
    const value = chip.dataset.value;
    const pressed = group === "body" ? state.filters.body === value : state.filters[group]?.has(value);
    chip.setAttribute("aria-pressed", String(Boolean(pressed)));
  });
}

function syncRiskButtons() {
  elements.riskOptions.querySelectorAll("[data-risk]").forEach((button) => {
    const active = button.dataset.risk === state.filters.risk;
    button.classList.toggle("is-active", active);
    button.setAttribute("aria-pressed", String(active));
  });
}

function parseSmartDescription() {
  const text = elements.smartDescription.value.trim();
  if (!text) {
    elements.smartStatus.textContent = "先写一句你确定看到的线索";
    return;
  }

  resetFilterState({ clearQuery: true, silent: true });
  let found = 0;
  PROVINCES.forEach((province) => {
    if (text.includes(province)) {
      state.filters.location = province;
      found += 1;
    }
  });

  SMART_RULES.forEach((rule) => {
    if (!rule.terms.some((term) => text.includes(term))) return;
    if (rule.group === "body") {
      if (!state.filters.body) {
        state.filters.body = rule.value;
        found += 1;
      }
      return;
    }
    const collection = state.filters[rule.group];
    if (collection instanceof Set && !collection.has(rule.value)) {
      collection.add(rule.value);
      found += 1;
    }
  });

  elements.locationSelect.value = state.filters.location;
  elements.nameSearch.value = "";
  elements.smartDescription.value = text;
  syncFilterChips();
  syncRiskButtons();
  updateResults();

  if (found) {
    elements.smartStatus.textContent = `已整理 ${found} 条线索，请检查并手动修正`;
  } else {
    elements.smartStatus.textContent = "没有提取到明确线索，请补充地点、颜色或环境";
  }

  if (window.innerWidth < 920) scrollToResults();
}

function updateResults() {
  if (!state.snakes.length) return;
  const f = state.filters;
  const activeTraits = getActiveTraitCount();
  const activeTraitGroups = getActiveTraitGroupCount();
  const hasNameQuery = Boolean(f.query);
  const hasScoringSignal = hasNameQuery || Boolean(f.location) || activeTraits > 0;
  const hasAnyFilter = hasScoringSignal || f.risk !== "all" || f.tongue.size > 0;

  let items = state.snakes.filter((snake) => matchesQuery(snake, f.query));
  items = items.filter((snake) => {
    if (f.risk === "venomous") return snake.venomous;
    if (f.risk === "safe") return !snake.venomous;
    return true;
  });

  const scored = items
    .map((snake, index) => ({ snake, index, score: scoreSnake(snake) }))
    .filter(({ score }) => {
      if (!hasAnyFilter) return true;
      if (!hasTraitFilters()) return true;
      const minimumHits = activeTraitGroups <= 1 ? 1 : activeTraitGroups === 2 ? 2 : activeTraitGroups === 3 ? 2 : 3;
      return score.groupHits >= minimumHits;
    })
    .sort((a, b) => {
      if (!hasScoringSignal) {
        return riskWeight(b.snake) - riskWeight(a.snake) || a.index - b.index;
      }
      return b.score.percent - a.score.percent || riskWeight(b.snake) - riskWeight(a.snake) || a.index - b.index;
    })
    .slice(0, 100);

  elements.resultCount.textContent = String(scored.length);
  elements.resultsGrid.replaceChildren(...scored.map(({ snake, score }) => speciesCard(snake, hasScoringSignal ? score : null)));
  elements.resultsEmpty.hidden = scored.length > 0;
  elements.resultsDescription.textContent = hasNameQuery
    ? `名称与关键词搜索：“${f.query}”。结果会继续结合已选线索排序。`
    : activeTraits > 0 || f.location
      ? "已按线索吻合程度排序。请查看匹配依据，并同时保留多个候选。"
      : "当前展示中国常见与高关注收录物种。加选线索后，候选会逐步收窄。";
  elements.resultMethod.textContent = hasAnyFilter
    ? "吻合度只表示线索覆盖程度，不是识别概率，也不是毒性判断。"
    : "结果仅表示线索匹配程度，不是物种鉴定结论。";

  renderActiveClues();
  syncCompareState();
}

function scoreSnake(snake) {
  const f = state.filters;
  let score = 0;
  let max = 0;
  let groupHits = 0;
  const matched = [];
  const mismatched = [];
  const matchedGroups = new Set();

  if (f.location) {
    const hasRegion = snake.regions.includes(f.location);
    max += 12;
    if (hasRegion) {
      score += 12;
      matched.push(f.location);
      matchedGroups.add("location");
    } else {
      mismatched.push(`${f.location}未收录`);
    }
  }

  const listGroups = [
    ["colors", 20],
    ["patterns", 24],
    ["habitats", 17],
  ];

  listGroups.forEach(([group, weight]) => {
    const selected = [...f[group]];
    if (!selected.length) return;
    max += weight;
    const hits = selected.filter((value) => snake[group].includes(value));
    score += weight * (hits.length / selected.length);
    if (hits.length) {
      groupHits += 1;
      matchedGroups.add(group);
      matched.push(...hits);
    }
    selected.filter((value) => !hits.includes(value)).forEach((value) => mismatched.push(value));
  });

  if (f.body) {
    max += 10;
    if (snake.body === f.body) {
      score += 10;
      groupHits += 1;
      matchedGroups.add("body");
      matched.push(f.body);
    } else {
      mismatched.push(f.body);
    }
  }

  if (f.features.size) {
    const selected = [...f.features];
    max += 18;
    const hits = selected.filter((feature) => matchesFeature(snake, feature));
    score += 18 * (hits.length / selected.length);
    if (hits.length) {
      groupHits += 1;
      matchedGroups.add("features");
      matched.push(...hits);
    }
    selected.filter((feature) => !hits.includes(feature)).forEach((feature) => mismatched.push(feature));
  }

  return {
    percent: max ? Math.round((score / max) * 100) : 0,
    matched: [...new Set(matched)],
    mismatched: [...new Set(mismatched)],
    groupHits,
    matchedGroups: [...matchedGroups],
  };
}

function matchesFeature(snake, feature) {
  const matchers = FEATURE_MATCHERS[feature] || [feature];
  const haystack = [
    ...snake.features,
    ...snake.identify,
    snake.activeTime,
    snake.summary,
    snake.description,
    snake.size,
  ].join(" ");
  return matchers.some((term) => haystack.includes(term));
}

function matchesQuery(snake, rawQuery) {
  const query = normalizeText(rawQuery);
  if (!query) return true;
  const haystack = normalizeText(
    [
      snake.name,
      ...snake.aliases,
      snake.scientificName,
      snake.taxonomyNote || "",
      ...snake.colors,
      ...snake.patterns,
      ...snake.habitats,
      ...snake.features,
      snake.riskLabel,
      snake.summary,
      snake.description,
    ].join(" ")
  );
  return query.split(/\s+/).filter(Boolean).every((word) => haystack.includes(word));
}

function normalizeText(value) {
  return String(value || "").toLowerCase().replace(/\s+/g, " ").trim();
}

function hasTraitFilters() {
  const f = state.filters;
  return Boolean(f.colors.size || f.patterns.size || f.habitats.size || f.body || f.features.size);
}

function getActiveTraitCount() {
  const f = state.filters;
  return f.colors.size + f.patterns.size + f.habitats.size + (f.body ? 1 : 0) + f.features.size;
}

function getActiveTraitGroupCount() {
  const f = state.filters;
  return [f.colors.size > 0, f.patterns.size > 0, f.habitats.size > 0, Boolean(f.body), f.features.size > 0].filter(Boolean).length;
}

function riskWeight(snake) {
  return snake.risk === "critical" || snake.risk === "high" ? 3 : snake.risk === "medical" ? 2 : 1;
}

function speciesCard(snake, score) {
  const article = document.createElement("article");
  article.className = "species-card";
  const credit = state.credits[snake.id];
  const image = credit?.path || `assets/img/species/${snake.id}.jpg`;
  const regionLabel = getRegionLabel(snake);
  const tags = score?.matched.length
    ? score.matched.slice(0, 4).map((tag) => `<span>${escapeHtml(tag)}</span>`).join("")
    : snake.features.slice(0, 3).map((tag) => `<span class="tag-muted">${escapeHtml(tag)}</span>`).join("");
  const matchText = score ? matchLevel(score.percent) : "全部物种";
  const comparePressed = state.compare.includes(snake.id);
  const meter = score
    ? `<div class="match-meter" aria-label="线索吻合度 ${score.percent}%">
        <div class="match-meter__track"><div class="match-meter__bar" style="width:${Math.max(6, score.percent)}%"></div></div>
        <span>${score.percent}%</span>
      </div>`
    : "";

  article.innerHTML = `
    <button class="species-card__media" type="button" data-open-species="${escapeAttr(snake.id)}" aria-label="查看${escapeAttr(snake.name)}详情">
      <img src="${escapeAttr(image)}" alt="${escapeAttr(snake.name)}的观察照片" loading="lazy" />
      <span class="species-card__photo-note">iNaturalist · ${escapeHtml(credit?.license || "授权照片")}</span>
    </button>
    <div class="species-card__body">
      <div class="species-card__topline">
        <span class="risk-badge ${escapeAttr(snake.riskClass)}">${escapeHtml(snake.riskLabel)}</span>
        <span class="region-badge">${escapeHtml(regionLabel)}</span>
      </div>
      <h3><button class="species-card__name-button" type="button" data-open-species="${escapeAttr(snake.id)}">${escapeHtml(snake.name)}</button></h3>
      <p class="latin-name">${escapeHtml(snake.scientificName)}</p>
      <p class="species-card__summary">${escapeHtml(snake.summary)}</p>
      <div class="matched-tags" aria-label="匹配线索">${tags || `<span class="tag-muted">${escapeHtml(matchText)}</span>`}</div>
      ${meter}
      <div class="species-card__actions">
        <button class="button button--primary button--small" type="button" data-open-species="${escapeAttr(snake.id)}">查看详情</button>
        <button class="button button--ghost button--small compare-toggle" type="button" data-compare="${escapeAttr(snake.id)}" aria-pressed="${comparePressed}">
          ${comparePressed ? "已加入比较" : "加入比较"}
        </button>
      </div>
    </div>
  `;
  return article;
}

function matchLevel(percent) {
  if (percent >= 80) return "高度吻合";
  if (percent >= 60) return "较吻合";
  if (percent >= 35) return "部分吻合";
  return "线索较少";
}

function getRegionLabel(snake) {
  const location = state.filters.location;
  if (!location) return "中国有记录";
  if (location === "其他") return "地区待核验";
  return snake.regions.includes(location) ? `${location}有分布` : `${location}未收录`;
}

function renderActiveClues() {
  const f = state.filters;
  const clues = [];
  if (f.query) clues.push({ group: "query", value: f.query, label: `搜索：${f.query}` });
  if (f.location) clues.push({ group: "location", value: f.location, label: f.location });
  f.colors.forEach((value) => clues.push({ group: "colors", value, label: value }));
  f.patterns.forEach((value) => clues.push({ group: "patterns", value, label: value }));
  f.habitats.forEach((value) => clues.push({ group: "habitats", value, label: value }));
  if (f.body) clues.push({ group: "body", value: f.body, label: f.body });
  f.features.forEach((value) => clues.push({ group: "features", value, label: value }));
  f.tongue.forEach((value) => clues.push({ group: "tongue", value, label: `${value}舌信（仅记录）` }));
  if (f.risk === "venomous") clues.push({ group: "risk", value: "venomous", label: "仅看毒蛇" });
  if (f.risk === "safe") clues.push({ group: "risk", value: "safe", label: "仅看非毒蛇" });

  elements.activeClues.replaceChildren();
  const label = document.createElement("span");
  label.className = "active-clues__label";
  label.textContent = "当前线索";
  elements.activeClues.append(label);

  if (!clues.length) {
    const empty = document.createElement("span");
    empty.className = "active-clues__empty";
    empty.textContent = "尚未选择，正在浏览全部物种";
    elements.activeClues.append(empty);
    return;
  }

  clues.forEach((clue) => {
    const tag = document.createElement("span");
    tag.className = "clue-tag";
    tag.append(document.createTextNode(clue.label));
    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = "×";
    remove.dataset.removeClue = clue.group;
    remove.dataset.value = clue.value;
    remove.setAttribute("aria-label", `移除线索：${clue.label}`);
    tag.append(remove);
    elements.activeClues.append(tag);
  });
}

function removeClue(group, value) {
  if (group === "query") {
    state.filters.query = "";
    elements.nameSearch.value = "";
  } else if (group === "location") {
    state.filters.location = "";
    elements.locationSelect.value = "";
  } else if (group === "body") {
    state.filters.body = "";
  } else if (group === "risk") {
    state.filters.risk = "all";
    syncRiskButtons();
  } else if (state.filters[group] instanceof Set) {
    state.filters[group].delete(value);
  }
  syncFilterChips();
  updateResults();
}

function resetAllFilters() {
  resetFilterState({ clearQuery: true, silent: false });
  elements.smartDescription.value = "";
  elements.smartStatus.textContent = "只提取你明确写出的可见线索";
  updateResults();
}

function resetFilterState({ clearQuery = true, silent = false } = {}) {
  state.filters.location = "";
  state.filters.colors.clear();
  state.filters.patterns.clear();
  state.filters.habitats.clear();
  state.filters.body = "";
  state.filters.features.clear();
  state.filters.tongue.clear();
  state.filters.risk = "all";
  if (clearQuery) {
    state.filters.query = "";
    elements.nameSearch.value = "";
  }
  elements.locationSelect.value = "";
  syncFilterChips();
  syncRiskButtons();
  if (!silent) elements.smartStatus.textContent = "只提取你明确写出的可见线索";
}

function renderCatalog() {
  if (!state.snakes.length) return;
  const items = state.snakes.filter((snake) => matchesQuery(snake, state.catalogQuery));
  elements.catalogCount.textContent = state.catalogQuery ? `找到 ${items.length} 种` : `共 ${state.snakes.length} 种`;
  elements.catalogGrid.replaceChildren(...items.map((snake) => speciesCard(snake, null)));
  elements.catalogEmpty.hidden = items.length > 0;
}

function renderCredits() {
  const items = state.snakes.map((snake) => {
    const credit = state.credits[snake.id];
    if (!credit) return null;
    const item = document.createElement("article");
    item.className = "credit-item";
    item.innerHTML = `
      <img src="${escapeAttr(credit.path)}" alt="${escapeAttr(snake.name)}缩略图" loading="lazy" />
      <div>
        <strong>${escapeHtml(snake.name)}</strong>
        <span>${escapeHtml(credit.attribution)} · ${escapeHtml(credit.license)}</span>
        <a href="${escapeAttr(credit.source)}" target="_blank" rel="noopener noreferrer">查看原始观察记录 ↗</a>
      </div>
    `;
    return item;
  }).filter(Boolean);
  elements.creditsGrid.replaceChildren(...items);
}

function toggleCompare(id) {
  if (!state.byId.has(id)) return;
  const index = state.compare.indexOf(id);
  if (index >= 0) {
    state.compare.splice(index, 1);
  } else if (state.compare.length >= 3) {
    showToast("最多同时比较 3 个候选");
    return;
  } else {
    state.compare.push(id);
  }
  syncCompareState();
}

function syncCompareState() {
  const selected = state.compare.map((id) => state.byId.get(id)).filter(Boolean);
  elements.compareTray.hidden = selected.length === 0;
  elements.compareTrayNames.replaceChildren(
    ...selected.map((snake) => {
      const tag = document.createElement("span");
      tag.textContent = snake.name;
      return tag;
    })
  );
  elements.compareOpen.disabled = selected.length < 2;
  elements.compareOpen.textContent = selected.length < 2 ? "再选 1 个" : "并排比较";

  document.querySelectorAll("[data-compare]").forEach((button) => {
    const active = state.compare.includes(button.dataset.compare);
    button.setAttribute("aria-pressed", String(active));
    if (button.classList.contains("compare-toggle")) {
      button.textContent = active ? "已加入比较" : "加入比较";
    }
  });
}

function openCompareDialog() {
  const selected = state.compare.map((id) => state.byId.get(id)).filter(Boolean);
  if (selected.length < 2) {
    showToast("至少选择两个候选才能比较");
    return;
  }

  const rows = [
    ["风险提示", (snake) => `<span class="risk-badge ${escapeAttr(snake.riskClass)}">${escapeHtml(snake.riskLabel)}</span>`],
    ["学名", (snake) => `<em>${escapeHtml(snake.scientificName)}</em>`],
    ["体型", (snake) => `${escapeHtml(snake.body)} · ${escapeHtml(snake.size)}`],
    ["主要颜色", (snake) => escapeHtml(snake.colors.join("、"))],
    ["斑纹", (snake) => escapeHtml(snake.patterns.join("、"))],
    ["生境", (snake) => escapeHtml(snake.habitats.join("、"))],
    ["关键特征", (snake) => escapeHtml(snake.features.join("；"))],
    ["分布提示", (snake) => escapeHtml(snake.regions.slice(0, 6).join("、") + (snake.regions.length > 6 ? "等" : ""))],
  ];

  const table = document.createElement("table");
  table.className = "compare-table";
  table.innerHTML = `
    <thead>
      <tr>
        <th scope="col">比较项</th>
        ${selected.map((snake) => `<th scope="col"><img src="${escapeAttr(state.credits[snake.id]?.path || "")}" alt="${escapeAttr(snake.name)}" />${escapeHtml(snake.name)}</th>`).join("")}
      </tr>
    </thead>
    <tbody>
      ${rows.map(([label, renderer]) => `
        <tr>
          <th scope="row">${escapeHtml(label)}</th>
          ${selected.map((snake) => `<td>${renderer(snake)}</td>`).join("")}
        </tr>
      `).join("")}
    </tbody>
  `;
  elements.compareContent.replaceChildren(table);
  elements.compareDialog.showModal();
}

function openSpecies(id, updateHash = false) {
  const snake = state.byId.get(id);
  if (!snake) return;
  state.lastFocused = document.activeElement;
  renderSpeciesDetail(snake);
  if (!elements.speciesDialog.open) elements.speciesDialog.showModal();
  if (updateHash) {
    history.pushState({ species: id }, "", `#species=${id}`);
  }
}

function renderSpeciesDetail(snake) {
  const credit = state.credits[snake.id];
  const lookalikes = snake.lookalikes
    .map((item) => {
      const target = state.byId.get(item.id);
      if (!target) return "";
      return `
        <button class="lookalike-button" type="button" data-open-species="${escapeAttr(target.id)}">
          <strong>${escapeHtml(target.name)} · ${escapeHtml(target.riskLabel)}</strong>
          <span>${escapeHtml(item.difference)}</span>
        </button>
      `;
    })
    .join("");
  const sources = snake.sources
    .map((source) => `<a href="${escapeAttr(source.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(source.label)} ↗</a>`)
    .join("");
  const comparePressed = state.compare.includes(snake.id);

  elements.speciesDialogContent.innerHTML = `
    <div class="dialog__header">
      <div>
        <p class="eyebrow">SPECIES DETAIL</p>
        <h2 id="species-dialog-title">${escapeHtml(snake.name)}</h2>
      </div>
      <button class="icon-button" type="button" data-close-dialog="species-dialog" aria-label="关闭详情">×</button>
    </div>

    <div class="species-detail">
      <div class="species-detail__media">
        <img src="${escapeAttr(credit?.path || `assets/img/species/${snake.id}.jpg`)}" alt="${escapeAttr(snake.name)}的观察照片" />
        <p class="photo-credit">
          ${escapeHtml(credit?.attribution || "照片来源见资料说明")} · ${escapeHtml(credit?.license || "")}
          ${credit?.source ? ` · <a href="${escapeAttr(credit.source)}" target="_blank" rel="noopener noreferrer">原始观察记录 ↗</a>` : ""}
        </p>
      </div>

      <div class="species-detail__copy">
        <div class="species-detail__title-row">
          <div>
            <p class="latin-name">${escapeHtml(snake.scientificName)}</p>
            ${snake.taxonomyNote ? `<p class="field-hint">${escapeHtml(snake.taxonomyNote)}</p>` : ""}
          </div>
          <span class="risk-badge ${escapeAttr(snake.riskClass)}">${escapeHtml(snake.riskLabel)}</span>
        </div>

        <p class="species-detail__summary">${escapeHtml(snake.description)}</p>
        <div class="detail-meta">
          <span>${escapeHtml(snake.body)}体型</span>
          <span>${escapeHtml(snake.size)}</span>
          <span>${escapeHtml(snake.activeTime)}</span>
          <span>${escapeHtml(snake.habitats.slice(0, 3).join(" · "))}</span>
        </div>

        <section class="detail-section" aria-labelledby="identify-${escapeAttr(snake.id)}">
          <h3 id="identify-${escapeAttr(snake.id)}">可以对照的特征</h3>
          <ul>${snake.identify.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
        </section>

        <section class="detail-section" aria-labelledby="distribution-${escapeAttr(snake.id)}">
          <h3 id="distribution-${escapeAttr(snake.id)}">分布与发现环境</h3>
          <p><strong>分布提示：</strong>${escapeHtml(snake.regions.join("、"))}。</p>
          <p><strong>常见环境：</strong>${escapeHtml(snake.habitats.join("、"))}。</p>
          <p class="field-hint">分布只表示有记录，不代表在该地区一定常见，也不用于计算真实遇见概率。</p>
        </section>

        <section class="detail-section">
          <div class="danger-panel ${snake.venomous ? "" : "safe"}">
            <strong>${snake.venomous ? "不要靠近或尝试处理蛇" : "非毒蛇也不代表可以徒手抓取"}</strong>
            <p>${escapeHtml(snake.dangerNote)}</p>
          </div>
        </section>

        <section class="detail-section" aria-labelledby="lookalikes-${escapeAttr(snake.id)}">
          <h3 id="lookalikes-${escapeAttr(snake.id)}">容易混淆的候选</h3>
          <div class="lookalike-list">${lookalikes || "<p>暂未收录相似种，请结合专业资料判断。</p>"}</div>
        </section>

        <section class="detail-section">
          <h3>资料与图片</h3>
          <div class="source-links">${sources}</div>
        </section>

        <div class="species-card__actions">
          <button class="button button--primary" type="button" data-close-dialog="species-dialog">返回候选列表</button>
          <button class="button button--ghost compare-toggle" type="button" data-compare="${escapeAttr(snake.id)}" aria-pressed="${comparePressed}">
            ${comparePressed ? "已加入比较" : "加入比较"}
          </button>
        </div>
      </div>
    </div>
  `;
}

function onSpeciesDialogClose() {
  const view = state.currentView || "search";
  if (window.location.hash.startsWith("#species=")) {
    history.replaceState(null, "", `#${view}`);
  }
  if (state.lastFocused instanceof HTMLElement) {
    state.lastFocused.focus({ preventScroll: true });
  }
}

function handleLocationHash({ initial = false } = {}) {
  const hash = window.location.hash.replace(/^#/, "");
  if (hash.startsWith("species=")) {
    const id = hash.slice("species=".length);
    showView(state.currentView || "catalog", { scroll: false, updateHash: false });
    openSpecies(id, false);
    return;
  }

  const allowed = ["search", "catalog", "safety", "about"];
  const view = allowed.includes(hash) ? hash : "search";
  if (elements.speciesDialog.open) elements.speciesDialog.close();
  showView(view, { scroll: !initial, updateHash: false });
}

function showView(view, { scroll = true, updateHash = false } = {}) {
  state.currentView = view;
  elements.views.forEach((section) => {
    section.hidden = section.dataset.view !== view;
  });
  elements.viewLinks.forEach((link) => {
    const active = link.dataset.viewLink === view;
    link.classList.toggle("is-active", active);
    if (active) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  });
  if (updateHash && window.location.hash !== `#${view}`) {
    window.location.hash = view;
  }
  if (scroll) window.scrollTo({ top: 0, behavior: "smooth" });
}

function setLoadingState() {
  elements.resultsGrid.innerHTML = `
    <div class="empty-state" style="grid-column:1/-1">
      <strong>正在载入物种资料</strong>
      <p>请稍候，网页正在读取本地 JSON 数据和图片授权信息。</p>
    </div>
  `;
  elements.catalogGrid.innerHTML = elements.resultsGrid.innerHTML;
}

function showLoadError() {
  const message = `
    <div class="empty-state" style="grid-column:1/-1">
      <strong>物种资料未能载入</strong>
      <p>如果你是直接双击打开网页，请改为在项目目录运行本地服务器，或部署到 GitHub Pages 后再访问。</p>
    </div>
  `;
  elements.resultsGrid.innerHTML = message;
  elements.catalogGrid.innerHTML = message;
  elements.resultCount.textContent = "—";
  elements.catalogCount.textContent = "载入失败";
}

function scrollToResults() {
  document.getElementById("results-title")?.scrollIntoView({ behavior: "smooth", block: "start" });
}

function showToast(message) {
  window.clearTimeout(state.toastTimer);
  elements.toast.textContent = message;
  elements.toast.classList.add("is-visible");
  state.toastTimer = window.setTimeout(() => {
    elements.toast.classList.remove("is-visible");
  }, 2400);
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function escapeAttr(value) {
  return escapeHtml(value);
}

function camelCase(value) {
  return value.replace(/-([a-z])/g, (_, letter) => letter.toUpperCase());
}
