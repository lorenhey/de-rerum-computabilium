/* DE RERUM COMPUTABILIUM — Script mínimo sin dependencias
 * 1. Selector de tema Sistema / Claro / Oscuro (predeterminado: Sistema).
 * 2. Filtrado de corpus y carga de trazas verificadas desde assets/traces.json.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "drc-theme";
  var mediaQuery = window.matchMedia
    ? window.matchMedia("(prefers-color-scheme: dark)")
    : null;

  function getSavedMode() {
    try {
      var val = localStorage.getItem(STORAGE_KEY);
      if (val === "light" || val === "dark" || val === "system") {
        return val;
      }
    } catch (e) {
      /* almacenamiento no disponible */
    }
    return "system";
  }

  function resolveTheme(mode) {
    if (mode === "light" || mode === "dark") {
      return mode;
    }
    return mediaQuery && mediaQuery.matches ? "dark" : "light";
  }

  function applyTheme(mode, persist) {
    var resolved = resolveTheme(mode);
    document.documentElement.setAttribute("data-theme-mode", mode);
    document.documentElement.setAttribute("data-theme", resolved);
    document.documentElement.style.colorScheme = resolved;

    if (persist) {
      try {
        if (mode === "system") {
          localStorage.removeItem(STORAGE_KEY);
        } else {
          localStorage.setItem(STORAGE_KEY, mode);
        }
      } catch (e) {
        /* almacenamiento no disponible */
      }
    }

    var buttons = document.querySelectorAll("[data-theme-option]");
    for (var i = 0; i < buttons.length; i++) {
      var btn = buttons[i];
      var isSelected = btn.getAttribute("data-theme-option") === mode;
      btn.setAttribute("aria-pressed", isSelected ? "true" : "false");
    }
  }

  function initThemeControls() {
    var mode = getSavedMode();
    applyTheme(mode, false);

    var buttons = document.querySelectorAll("[data-theme-option]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () {
        var nextMode = this.getAttribute("data-theme-option");
        if (nextMode === "system" || nextMode === "light" || nextMode === "dark") {
          applyTheme(nextMode, true);
        }
      });
    }

    if (mediaQuery) {
      var onChange = function () {
        if (getSavedMode() === "system") {
          applyTheme("system", false);
        }
      };
      if (mediaQuery.addEventListener) {
        mediaQuery.addEventListener("change", onChange);
      } else if (mediaQuery.addListener) {
        mediaQuery.addListener(onChange);
      }
    }
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderTraceTable(container, entry, limit) {
    var steps = entry.steps || [];
    var visibleCount = limit && steps.length > limit ? limit : steps.length;
    var rowsHtml = "";

    for (var i = 0; i < visibleCount; i++) {
      var s = steps[i];
      var extra = s.precision ? s.precision : "—";
      var note = s.annotation ? s.annotation : "—";
      rowsHtml +=
        "<tr>" +
        '<td class="num-col">' + escapeHtml(s.index) + "</td>" +
        '<td class="mono nowrap">' + escapeHtml(s.operation) + "</td>" +
        '<td class="mono">' + escapeHtml(s.operands) + "</td>" +
        '<td class="mono">' + escapeHtml(s.result) + "</td>" +
        '<td class="mono nowrap">' + escapeHtml(extra) + "</td>" +
        '<td class="num-col">' + escapeHtml(s.cost) + "</td>" +
        "<td>" + escapeHtml(note) + "</td>" +
        "</tr>";
    }

    var html =
      '<div class="table-wrap"><table class="trace-table">' +
      "<thead><tr>" +
      '<th class="num-col">#</th>' +
      "<th>Operación</th>" +
      "<th>Operandos</th>" +
      "<th>Resultado</th>" +
      "<th>Notación</th>" +
      '<th class="num-col">Coste</th>' +
      "<th>Anotación</th>" +
      "</tr></thead><tbody>" +
      rowsHtml +
      "</tbody></table></div>";

    if (limit && steps.length > limit) {
      html +=
        '<div class="trace-more">' +
        '<button type="button" class="btn-plain" data-show-all-steps="1">' +
        "Mostrar los " + steps.length + " pasos completos" +
        "</button></div>";
    }

    container.innerHTML = html;

    var expandBtn = container.querySelector("[data-show-all-steps]");
    if (expandBtn) {
      expandBtn.addEventListener("click", function () {
        renderTraceTable(container, entry, 0);
      });
    }
  }

  function initCorpusPage() {
    var corpusRoot = document.querySelector("[data-corpus-page]");
    if (!corpusRoot) {
      return;
    }

    var searchInput = document.getElementById("corpus-search");
    var periodSelect = document.getElementById("corpus-period");
    var resetBtn = document.getElementById("corpus-reset");
    var statusEl = document.getElementById("corpus-status");
    var entries = document.querySelectorAll(".corpus-entry");
    var indexRows = document.querySelectorAll("#corpus-index-table tbody tr");

    function applyFilter() {
      var q = searchInput ? searchInput.value.trim().toLowerCase() : "";
      var period = periodSelect ? periodSelect.value : "all";
      var visible = 0;

      for (var i = 0; i < entries.length; i++) {
        var el = entries[i];
        var elPeriod = el.getAttribute("data-period") || "";
        var text = (el.getAttribute("data-search") || el.textContent || "").toLowerCase();
        var matchPeriod = period === "all" || elPeriod === period;
        var matchQuery = !q || text.indexOf(q) !== -1;
        var show = matchPeriod && matchQuery;
        el.hidden = !show;
        if (show) {
          visible++;
        }

        var id = el.getAttribute("id");
        for (var j = 0; j < indexRows.length; j++) {
          if (indexRows[j].getAttribute("data-row-id") === id) {
            indexRows[j].hidden = !show;
            break;
          }
        }
      }

      if (statusEl) {
        statusEl.textContent =
          "Mostrando " + visible + " de " + entries.length + " reconstrucciones.";
      }
    }

    if (searchInput) {
      searchInput.addEventListener("input", applyFilter);
    }
    if (periodSelect) {
      periodSelect.addEventListener("change", applyFilter);
    }
    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        if (searchInput) searchInput.value = "";
        if (periodSelect) periodSelect.value = "all";
        applyFilter();
      });
    }

    var tracesUrl = corpusRoot.getAttribute("data-traces-url") || "../assets/traces.json";
    var traceCache = null;

    function loadTraces(callback) {
      if (traceCache) {
        callback(null, traceCache);
        return;
      }
      fetch(tracesUrl)
        .then(function (resp) {
          if (!resp.ok) {
            throw new Error("HTTP " + resp.status);
          }
          return resp.json();
        })
        .then(function (data) {
          var map = {};
          var list = data.reconstructions || [];
          for (var i = 0; i < list.length; i++) {
            map[list[i].id] = list[i];
          }
          traceCache = map;
          callback(null, map);
        })
        .catch(function (err) {
          callback(err, null);
        });
    }

    var boxes = document.querySelectorAll("details.trace-box[data-trace-id]");
    for (var k = 0; k < boxes.length; k++) {
      boxes[k].addEventListener("toggle", function () {
        if (!this.open) {
          return;
        }
        var body = this.querySelector(".trace-body");
        if (!body || body.getAttribute("data-loaded") === "1") {
          return;
        }
        var id = this.getAttribute("data-trace-id");
        body.textContent = "Cargando traza verificada…";
        loadTraces(function (err, map) {
          if (err || !map || !map[id]) {
            body.textContent =
              "No fue posible cargar la traza desde " + tracesUrl +
              ". Ejecute localmente: drc run " + id + " --mode trace";
            return;
          }
          body.setAttribute("data-loaded", "1");
          renderTraceTable(body, map[id], 25);
        });
      });
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    initThemeControls();
    initCorpusPage();
  });
})();
