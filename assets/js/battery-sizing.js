/**
 * PVDesk - Battery Bank Sizing Calculator
 *
 * Estimates the nominal battery bank capacity (kWh and Ah), the number of
 * batteries required for a chosen battery unit, the usable storage and a
 * rough backup duration from daily energy use, autonomy days, depth of
 * discharge and round-trip efficiency.
 *
 * Results are indicative estimates for early-stage planning only. They are
 * not a substitute for a full engineering design.
 */

(function () {
    "use strict";

    var BATTERY_UNITS = {
        "12v-100ah": { label: "12 V 100 Ah", voltage: 12, capacityAh: 100, kwh: 1.2 },
        "12v-200ah": { label: "12 V 200 Ah", voltage: 12, capacityAh: 200, kwh: 2.4 },
        "24v-100ah": { label: "24 V 100 Ah", voltage: 24, capacityAh: 100, kwh: 2.4 },
        "48v-100ah": { label: "48 V 100 Ah", voltage: 48, capacityAh: 100, kwh: 4.8 },
        "48v-200ah": { label: "48 V 200 Ah", voltage: 48, capacityAh: 200, kwh: 9.6 }
    };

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
        var dailyKwh = num(byId("bat-energy").value, 0);
        var autonomyDays = clamp(num(byId("bat-autonomy").value, 1), 0.25, 10);
        var dod = clamp(num(byId("bat-dod").value, 80), 20, 100) / 100;
        var efficiency = clamp(num(byId("bat-efficiency").value, 90), 50, 100) / 100;
        var systemVoltage = num(byId("bat-voltage").value, 48);
        var unitKey = byId("bat-unit").value;
        var unit = BATTERY_UNITS[unitKey] || BATTERY_UNITS["48v-200ah"];

        var usableNeeded = dailyKwh * autonomyDays;
        var nominalKwh = usableNeeded / (dod * efficiency);
        var capacityAh = systemVoltage > 0 ? (nominalKwh * 1000) / systemVoltage : 0;
        var batteryCount = nominalKwh > 0 ? Math.ceil(nominalKwh / unit.kwh) : 0;
        var installedKwh = batteryCount * unit.kwh;
        var usableKwh = installedKwh * dod * efficiency;
        var backupHours = dailyKwh > 0 ? (usableKwh / dailyKwh) * 24 : 0;
        var chargeCurrent = capacityAh * 0.2; // conservative 0.2C charge rate

        return {
            dailyKwh: dailyKwh,
            autonomyDays: autonomyDays,
            dod: dod,
            efficiency: efficiency,
            systemVoltage: systemVoltage,
            unit: unit,
            usableNeeded: usableNeeded,
            nominalKwh: nominalKwh,
            capacityAh: capacityAh,
            batteryCount: batteryCount,
            installedKwh: installedKwh,
            usableKwh: usableKwh,
            backupHours: backupHours,
            chargeCurrent: chargeCurrent,
            hasData: dailyKwh > 0
        };
    }

    function render(result) {
        var placeholder = byId("bat-placeholder");
        var results = byId("bat-results");
        var shareBox = byId("bat-share-box");

        if (!result.hasData) {
            placeholder.classList.remove("d-none");
            results.classList.add("d-none");
            shareBox.classList.add("d-none");
            return;
        }

        placeholder.classList.add("d-none");
        results.classList.remove("d-none");
        shareBox.classList.remove("d-none");

        byId("bat-out-nominal").textContent = fmt(result.nominalKwh, 1);
        byId("bat-out-ah").textContent = fmt(result.capacityAh, 0);
        byId("bat-out-count").textContent = fmt(result.batteryCount);
        byId("bat-out-unit-label").textContent = result.unit.label;
        byId("bat-out-installed").textContent = fmt(result.installedKwh, 1);
        byId("bat-out-usable").textContent = fmt(result.usableKwh, 1);
        byId("bat-out-hours").textContent = fmt(result.backupHours, 1);
        byId("bat-out-charge").textContent = fmt(result.chargeCurrent, 0);
        byId("bat-out-voltage").textContent = fmt(result.systemVoltage) + " V";
        byId("bat-out-dod").textContent = fmt(result.dod * 100, 0) + "%";

        var summary = [
            "PVDESK - BATTERY BANK SIZING SUMMARY",
            "-------------------------------------",
            "Daily energy covered: " + fmt(result.dailyKwh, 2) + " kWh/day",
            "Days of autonomy: " + fmt(result.autonomyDays, 2),
            "Depth of discharge: " + fmt(result.dod * 100, 0) + "%",
            "Round-trip efficiency: " + fmt(result.efficiency * 100, 0) + "%",
            "Required nominal battery capacity: " + fmt(result.nominalKwh, 1) + " kWh",
            "Capacity at " + fmt(result.systemVoltage) + " V: " + fmt(result.capacityAh, 0) + " Ah",
            "Batteries needed: " + result.batteryCount + " x " + result.unit.label +
                " (installed " + fmt(result.installedKwh, 1) + " kWh, usable " + fmt(result.usableKwh, 1) + " kWh)",
            "Approximate backup at current daily use: " + fmt(result.backupHours, 1) + " hours",
            "Typical charge current (0.2C): about " + fmt(result.chargeCurrent, 0) + " A",
            "",
            "Indicative estimate only - confirm with a full site-specific design.",
            "https://pvdesk.website/calculators/battery-calculator.html"
        ].join("\n");

        byId("bat-summary").textContent = summary;
        byId("bat-whatsapp").href = "https://wa.me/923485768439?text=" + encodeURIComponent(summary);
    }

    function init() {
        if (!byId("bat-calculator")) {
            return;
        }

        var fields = document.querySelectorAll("#bat-calculator input, #bat-calculator select");
        Array.prototype.forEach.call(fields, function (field) {
            field.addEventListener("input", function () {
                render(calculate());
            });
            field.addEventListener("change", function () {
                render(calculate());
            });
        });

        var copyButton = byId("bat-copy");
        if (copyButton && navigator.clipboard) {
            copyButton.addEventListener("click", function () {
                navigator.clipboard.writeText(byId("bat-summary").textContent).then(function () {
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
