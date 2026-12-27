(function () {
  "use strict";

  function formatApiError(detail, fallbackText) {
    if (typeof detail === "string" && detail.trim()) {
      return detail;
    }
    if (Array.isArray(detail)) {
      return detail
        .map(function (err) {
          if (err && typeof err === "object") {
            var loc = Array.isArray(err.loc) ? err.loc.join(".") : "";
            var msg = err.msg ? String(err.msg) : "Validation error";
            return loc ? loc + ": " + msg : msg;
          }
          return String(err);
        })
        .join(" | ");
    }
    if (detail && typeof detail === "object") {
      try {
        return JSON.stringify(detail);
      } catch (_e) {
        return fallbackText;
      }
    }
    return fallbackText || "Request failed.";
  }

  function classifyStatusBadge(status) {
    if (status === "completed") {
      return "status-badge status-ok";
    }
    if (
      status === "awaiting_human_approval" ||
      status === "consensus_not_reached" ||
      status === "budget_exhausted"
    ) {
      return "status-badge status-warn";
    }
    return "status-badge status-danger";
  }

  function initWorkflowLab() {
    var lab = document.getElementById("workflow-lab");
    if (!lab) {
      return;
    }

    var tabs = Array.prototype.slice.call(lab.querySelectorAll(".workflow-tab"));
    var tierPill = document.getElementById("workflow-tier-pill");
    var titleEl = document.getElementById("workflow-title");
    var descEl = document.getElementById("workflow-description");
    var presetListEl = document.getElementById("preset-list");
    var formEl = document.getElementById("workflow-form");
    var taskInputEl = document.getElementById("task-input");
    var paramsEl = document.getElementById("workflow-params");
    var errorBannerEl = document.getElementById("error-banner");
    var runStatusEl = document.getElementById("run-status");
    var metricsGridEl = document.getElementById("metrics-grid");
    var traceTimelineEl = document.getElementById("trace-timeline");
    var stateInspectorEl = document.getElementById("state-inspector");

    var workflowsById = {};
    var activeWorkflowId = null;

    function clearError() {
      errorBannerEl.textContent = "";
      errorBannerEl.hidden = true;
    }

    function showError(message) {
      errorBannerEl.textContent = message;
      errorBannerEl.hidden = false;
    }

    function applyPreset(workflow, preset) {
      taskInputEl.value = preset.task;
      var presetBtns = presetListEl.querySelectorAll(".preset-btn");
      Array.prototype.forEach.call(presetBtns, function (btn) {
        if (btn.getAttribute("data-preset-id") === preset.id) {
          btn.classList.add("is-selected");
        } else {
          btn.classList.remove("is-selected");
        }
      });

      workflow.params_schema.forEach(function (schema) {
        var inputEl = paramsEl.querySelector('[data-param-name="' + schema.name + '"]');
        if (!inputEl) {
          return;
        }
        var val = Object.prototype.hasOwnProperty.call(preset.params, schema.name)
          ? preset.params[schema.name]
          : schema.default;
        if (schema.type === "bool") {
          inputEl.checked = Boolean(val);
        } else {
          inputEl.value = String(val);
        }
      });
    }

    function renderParams(workflow) {
      paramsEl.textContent = "";
      workflow.params_schema.forEach(function (param) {
        var fieldWrap = document.createElement("div");
        fieldWrap.className = "form-field";

        if (param.type === "bool") {
          var cbLabel = document.createElement("label");
          cbLabel.className = "checkbox-label";
          var cb = document.createElement("input");
          cb.type = "checkbox";
          cb.name = param.name;
          cb.checked = Boolean(param.default);
          cb.setAttribute("data-param-name", param.name);
          cb.setAttribute("data-param-type", "bool");
          var spanText = document.createElement("span");
          spanText.textContent = param.label;
          cbLabel.appendChild(cb);
          cbLabel.appendChild(spanText);
          fieldWrap.appendChild(cbLabel);
        } else {
          var label = document.createElement("label");
          label.className = "field-label";
          label.setAttribute("for", "param-" + param.name);
          label.textContent = param.label;
          fieldWrap.appendChild(label);

          if (param.type === "enum") {
            var select = document.createElement("select");
            select.id = "param-" + param.name;
            select.name = param.name;
            select.setAttribute("data-param-name", param.name);
            select.setAttribute("data-param-type", "enum");
            (param.options || []).forEach(function (opt) {
              var option = document.createElement("option");
              option.value = opt;
              option.textContent = opt;
              if (opt === param.default) {
                option.selected = true;
              }
              select.appendChild(option);
            });
            fieldWrap.appendChild(select);
          } else {
            var numInput = document.createElement("input");
            numInput.id = "param-" + param.name;
            numInput.name = param.name;
            numInput.type = "number";
            numInput.setAttribute("data-param-name", param.name);
            numInput.setAttribute("data-param-type", param.type);
            if (param.min !== null && param.min !== undefined) {
              numInput.min = String(param.min);
            }
            if (param.max !== null && param.max !== undefined) {
              numInput.max = String(param.max);
            }
            if (param.step !== null && param.step !== undefined) {
              numInput.step = String(param.step);
            }
            numInput.value = String(param.default);
            fieldWrap.appendChild(numInput);
          }
        }

        if (param.help) {
          var helpEl = document.createElement("span");
          helpEl.className = "param-help";
          helpEl.textContent = param.help;
          fieldWrap.appendChild(helpEl);
        }

        paramsEl.appendChild(fieldWrap);
      });
    }

    function selectWorkflow(workflowId) {
      var workflow = workflowsById[workflowId];
      if (!workflow) {
        return;
      }
      activeWorkflowId = workflowId;
      clearError();

      tabs.forEach(function (tab) {
        var isMatch = tab.getAttribute("data-workflow-id") === workflowId;
        if (isMatch) {
          tab.classList.add("is-active");
          tab.setAttribute("aria-selected", "true");
        } else {
          tab.classList.remove("is-active");
          tab.setAttribute("aria-selected", "false");
        }
      });

      tierPill.textContent = workflow.tier;
      titleEl.textContent = workflow.title;
      descEl.textContent = workflow.description;

      renderParams(workflow);

      presetListEl.textContent = "";
      workflow.presets.forEach(function (preset) {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "preset-btn";
        btn.setAttribute("data-preset-id", preset.id);
        btn.textContent = preset.label;
        btn.addEventListener("click", function () {
          clearError();
          applyPreset(workflow, preset);
        });
        presetListEl.appendChild(btn);
      });

      if (workflow.presets.length > 0) {
        applyPreset(workflow, workflow.presets[0]);
      }
    }

    function collectCoercedParams(workflow) {
      var payload = {};
      workflow.params_schema.forEach(function (param) {
        var el = paramsEl.querySelector('[data-param-name="' + param.name + '"]');
        if (!el) {
          return;
        }
        if (param.type === "int") {
          payload[param.name] = parseInt(el.value, 10);
        } else if (param.type === "float") {
          payload[param.name] = parseFloat(el.value);
        } else if (param.type === "bool") {
          payload[param.name] = Boolean(el.checked);
        } else {
          payload[param.name] = String(el.value);
        }
      });
      return payload;
    }

    function renderRunResult(data) {
      runStatusEl.textContent = "";
      var badge = document.createElement("span");
      badge.className = classifyStatusBadge(data.status);
      badge.textContent = data.status;

      var meta = document.createElement("span");
      meta.className = "status-meta";
      meta.textContent =
        "Reason: " +
        data.termination_reason +
        " · Latency: " +
        data.metrics.latency_ms +
        " ms — " +
        data.final_output;

      runStatusEl.appendChild(badge);
      runStatusEl.appendChild(meta);

      var metricItems = [
        ["Steps", String(data.metrics.total_steps)],
        ["Agent Calls", String(data.metrics.tool_or_agent_calls)],
        ["Gate / Guardrail Events", String(data.metrics.guardrail_or_gate_events)],
        ["Estimated Tokens", String(data.metrics.estimated_tokens)],
      ];
      metricsGridEl.textContent = "";
      metricItems.forEach(function (pair) {
        var card = document.createElement("div");
        card.className = "metric-card";
        var lbl = document.createElement("span");
        lbl.className = "metric-label";
        lbl.textContent = pair[0];
        var val = document.createElement("strong");
        val.className = "metric-value";
        val.textContent = pair[1];
        card.appendChild(lbl);
        card.appendChild(val);
        metricsGridEl.appendChild(card);
      });

      traceTimelineEl.textContent = "";
      data.steps.forEach(function (step) {
        var card = document.createElement("div");
        card.className = "trace-step";

        var header = document.createElement("div");
        header.className = "trace-step-header";

        var stepNum = document.createElement("span");
        stepNum.className = "step-num";
        stepNum.textContent = "Step " + step.step_index;

        var actor = document.createElement("span");
        actor.className = "actor-badge";
        actor.textContent = step.actor;

        var phase = document.createElement("span");
        phase.className = "phase-badge";
        phase.textContent = step.phase;

        var statusSpan = document.createElement("span");
        statusSpan.className = "step-status";
        statusSpan.textContent = step.status + " (" + step.duration_ms + "ms)";

        header.appendChild(stepNum);
        header.appendChild(actor);
        header.appendChild(phase);
        header.appendChild(statusSpan);

        var actionEl = document.createElement("div");
        actionEl.className = "trace-action";
        actionEl.textContent = "Action: " + step.action;

        var obsEl = document.createElement("div");
        obsEl.className = "trace-observation";
        obsEl.textContent = step.observation;

        card.appendChild(header);
        card.appendChild(actionEl);
        card.appendChild(obsEl);
        traceTimelineEl.appendChild(card);
      });

      stateInspectorEl.textContent = JSON.stringify(data.final_state, null, 2);
    }

    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var wfId = tab.getAttribute("data-workflow-id");
        if (wfId) {
          selectWorkflow(wfId);
        }
      });
    });

    formEl.addEventListener("submit", function (event) {
      event.preventDefault();
      clearError();
      if (!activeWorkflowId || !workflowsById[activeWorkflowId]) {
        showError("Workflow catalog is not loaded yet.");
        return;
      }

      var workflow = workflowsById[activeWorkflowId];
      var payload = {
        task: taskInputEl.value,
        params: collectCoercedParams(workflow),
      };

      fetch("/api/workflows/" + encodeURIComponent(activeWorkflowId) + "/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      })
        .then(function (res) {
          return res.json().then(function (body) {
            return { ok: res.ok, status: res.status, body: body };
          });
        })
        .then(function (result) {
          if (!result.ok) {
            showError(formatApiError(result.body && result.body.detail, "HTTP " + result.status));
            return;
          }
          renderRunResult(result.body);
        })
        .catch(function (err) {
          showError("Failed to run simulation: " + (err && err.message ? err.message : String(err)));
        });
    });

    fetch("/api/workflows")
      .then(function (res) {
        if (!res.ok) {
          throw new Error("HTTP " + res.status);
        }
        return res.json();
      })
      .then(function (data) {
        (data.workflows || []).forEach(function (wf) {
          workflowsById[wf.id] = wf;
        });
        if (data.workflows && data.workflows.length > 0) {
          selectWorkflow(data.workflows[0].id);
        }
      })
      .catch(function (err) {
        showError("Unable to load workflows: " + (err && err.message ? err.message : String(err)));
      });
  }

  function initCompareForm() {
    var formEl = document.getElementById("compare-form");
    var resultEl = document.getElementById("compare-result");
    if (!formEl || !resultEl) {
      return;
    }

    formEl.addEventListener("submit", function (event) {
      event.preventDefault();
      var payload = {
        task_ambiguity: parseInt(document.getElementById("compare-ambiguity").value, 10),
        subtask_count: parseInt(document.getElementById("compare-subtasks").value, 10),
        requires_specialization: Boolean(document.getElementById("compare-specialization").checked),
        requires_human_approval: Boolean(document.getElementById("compare-hitl").checked),
        tolerance_for_latency: String(document.getElementById("compare-latency").value),
      };

      fetch("/api/compare", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      })
        .then(function (res) {
          return res.json().then(function (body) {
            return { ok: res.ok, status: res.status, body: body };
          });
        })
        .then(function (result) {
          resultEl.textContent = "";
          if (!result.ok) {
            var errP = document.createElement("p");
            errP.className = "error-banner";
            errP.textContent = formatApiError(
              result.body && result.body.detail,
              "Validation error (HTTP " + result.status + ")"
            );
            resultEl.appendChild(errP);
            return;
          }

          var d = result.body;
          var badge = document.createElement("span");
          badge.className = "tier-badge";
          badge.textContent =
            "Recommendation: " + d.recommended_paradigm + " (confidence " + d.confidence_score + ")";

          var headline = document.createElement("h3");
          headline.textContent = d.headline;

          var pattern = document.createElement("p");
          pattern.className = "muted-text";
          pattern.textContent = "Suggested Pattern: " + d.suggested_pattern;

          var scoresGrid = document.createElement("div");
          scoresGrid.className = "compare-scores";

          var card1 = document.createElement("div");
          card1.className = "metric-card";
          var lbl1 = document.createElement("span");
          lbl1.className = "metric-label";
          lbl1.textContent = "AI Agent Fit Score";
          var val1 = document.createElement("strong");
          val1.className = "metric-value";
          val1.textContent = d.ai_agent_fit_score + " / 100";
          card1.appendChild(lbl1);
          card1.appendChild(val1);

          var card2 = document.createElement("div");
          card2.className = "metric-card";
          var lbl2 = document.createElement("span");
          lbl2.className = "metric-label";
          lbl2.textContent = "Agentic AI Fit Score";
          var val2 = document.createElement("strong");
          val2.className = "metric-value";
          val2.textContent = d.agentic_ai_fit_score + " / 100";
          card2.appendChild(lbl2);
          card2.appendChild(val2);

          scoresGrid.appendChild(card1);
          scoresGrid.appendChild(card2);

          var reasonsList = document.createElement("ul");
          reasonsList.className = "compare-reasons";
          (d.reasons || []).forEach(function (r) {
            var li = document.createElement("li");
            li.textContent = r;
            reasonsList.appendChild(li);
          });

          resultEl.appendChild(badge);
          resultEl.appendChild(headline);
          resultEl.appendChild(pattern);
          resultEl.appendChild(scoresGrid);
          resultEl.appendChild(reasonsList);
        })
        .catch(function (err) {
          resultEl.textContent = "";
          var errP = document.createElement("p");
          errP.className = "error-banner";
          errP.textContent = "Comparison failed: " + (err && err.message ? err.message : String(err));
          resultEl.appendChild(errP);
        });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initWorkflowLab();
    initCompareForm();
  });
})();
