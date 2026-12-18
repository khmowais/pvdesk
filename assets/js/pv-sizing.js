/**
 * PVDesk - PV Array Sizing Calculator
 *
 * Estimates the solar array capacity, module count, approximate area and
 * expected generation from daily energy consumption, peak sun hours, a
 * performance ratio and a chosen module rating.
 *
 * Results are indicative estimates for early-stage planning only. They are
 * not a substitute for a full engineering design.
 */

(function () {
    "use strict";

    var DAYS_PER_MONTH = 30.4;
    var DAYS_PER_YEAR = 365;
    var MODULE_WATTS_PER_M2 = 210; // Typical modern module ~21% efficiency

    function byId(id) {
        return document.getElementById(id);
    }

    function num(value, fallback) {
        var parsed = parseFloat(value);
        return isFinite(parsed) && parsed > 0 ? parsed : fallback;
    }

    function clamp(value, min, max) {
        return Math.min(Math.max(value, min), max);
    }

    function fmt(value, decimals) {
        var places = typeof decimals === "number" ? decimals : 0;
        return Number(value).toLocaleString("en-US", {
            minimumFractionDigits: places,
            maximumFractionDigits: places
        });
    }

    function calculate() {
        var dailyKwh = num(byId("pv-energy").value, 0);
        var psh = clamp(num(byId("pv-psh").value, 0), 0.1, 12);
        var pr = clamp(num(byId("pv-pr").value, 0.78), 0.3, 1);
        var panelWatts = num(byId("pv-panel-watt").value, 550);

        var arrayKw = dailyKwh > 0 ? dailyKwh / (psh * pr) : 0;
        var panelCount = arrayKw > 0 ? Math.ceil((arrayKw * 1000) / panelWatts) : 0;
        var installedKw = (panelCount * panelWatts) / 1000;
        var dailyGen = installedKw * psh * pr;
        var monthlyGen = dailyGen * DAYS_PER_MONTH;
        var annualGen = dailyGen * DAYS_PER_YEAR;
        var areaM2 = installedKw > 0 ? (installedKw * 1000) / MODULE_WATTS_PER_M2 : 0;

        return {
            dailyKwh: dailyKwh,
            psh: psh,
            pr: pr,
            panelWatts: panelWatts,
            arrayKw: arrayKw,
            panelCount: panelCount,
            installedKw: installedKw,
            dailyGen: dailyGen,
            monthlyGen: monthlyGen,
            annualGen: annualGen,
            areaM2: areaM2,
            hasData: dailyKwh > 0
        };
    }

    function render(result) {
        var placeholder = byId("pv-placeholder");
        var results = byId("pv-results");
        var shareBox = byId("pv-share-box");

        if (!result.hasData) {
            placeholder.classList.remove("d-none");
            results.classList.add("d-none");
            shareBox.classList.add("d-none");
            return;
        }

        placeholder.classList.add("d-none");
        results.classList.remove("d-none");
        shareBox.classList.remove("d-none");

        byId("pv-out-array").textContent = fmt(result.arrayKw, 2);
        byId("pv-out-panels").textContent = fmt(result.panelCount);
        byId("pv-out-installed").textContent = fmt(result.installedKw, 2);
        byId("pv-out-area").textContent = fmt(result.areaM2, 1);
        byId("pv-out-daily").textContent = fmt(result.dailyGen, 1);
        byId("pv-out-monthly").textContent = fmt(result.monthlyGen, 0);
        byId("pv-out-annual").textContent = fmt(result.annualGen, 0);
        byId("pv-out-module-watts").textContent = fmt(result.panelWatts) + " W";
        byId("pv-out-psh-used").textContent = fmt(result.psh, 1) + " h";
        byId("pv-out-pr-used").textContent = fmt(result.pr * 100, 0) + "%";

        var summary = [
            "PVDESK - PV ARRAY SIZING SUMMARY",
            "--------------------------------",
            "Daily energy to generate: " + fmt(result.dailyKwh, 2) + " kWh/day",
            "Peak sun hours used: " + fmt(result.psh, 1) + " h/day",
            "Performance ratio used: " + fmt(result.pr * 100, 0) + "%",
            "Required array size: " + fmt(result.arrayKw, 2) + " kWp",
            "Modules needed: " + result.panelCount + " x " + result.panelWatts + " W",
            "Installed array: " + fmt(result.installedKw, 2) + " kWp",
            "Approximate module area: " + fmt(result.areaM2, 1) + " m2",
            "Estimated generation: " + fmt(result.dailyGen, 1) + " kWh/day, " +
                fmt(result.monthlyGen, 0) + " kWh/month, " + fmt(result.annualGen, 0) + " kWh/year",
            "",
            "Indicative estimate only - confirm with a full site-specific design.",
            "https://pvdesk.website/calculators/pv-sizing-calculator.html"
        ].join("\n");

        byId("pv-summary").textContent = summary;
        byId("pv-whatsapp").href = "https://wa.me/923485768439?text=" + encodeURIComponent(summary);
    }

    function init() {
        if (!byId("pv-calculator")) {
            return;
        }

        var fields = document.querySelectorAll("#pv-calculator input, #pv-calculator select");
        Array.prototype.forEach.call(fields, function (field) {
            field.addEventListener("input", function () {
                render(calculate());
            });
            field.addEventListener("change", function () {
                render(calculate());
            });
        });

        var copyButton = byId("pv-copy");
        if (copyButton && navigator.clipboard) {
            copyButton.addEventListener("click", function () {
                navigator.clipboard.writeText(byId("pv-summary").textContent).then(function () {
                    copyButton.innerHTML = '<i class="fas fa-check me-2"></i>Copied';
                    window.setTimeout(function () {
                        copyButton.innerHTML = '<i class="fas fa-copy me-2"></i>Copy Summary';
                    }, 2500);
                });
            });
        }

        render(calculate());
    }

    document.addEventListener("DOMContentLoaded", init);
})();
