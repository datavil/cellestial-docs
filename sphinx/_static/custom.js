document.addEventListener("DOMContentLoaded", function () {
    console.log("Cellestial documentation: soft styling and parameter formatting active.");

    // Replace the annoying en-dash (\u2013) with a newline and indentation in parameter lists
    const paramDescriptions = document.querySelectorAll('.field-list dd li p, .field-list dd p');
    paramDescriptions.forEach(p => {
        // Use regex for en-dash (\u2013) with surrounding spaces
        const enDashRegex = / \u2013 /g;
        if (p.innerHTML.match(enDashRegex)) {
            p.innerHTML = p.innerHTML.replace(enDashRegex, '<br>&nbsp;&nbsp;&nbsp;&nbsp;');
        }
    });

    // Type hint toggle — only on pages that have a function signature
    const pageH1 = document.querySelector('article.bd-article h1');
    if (pageH1 && document.querySelector('dt.sig')) {
        const hidden = localStorage.getItem('cellestial-hide-types') === 'true';
        if (hidden) document.body.classList.add('hide-types');

        const btn = document.createElement('button');
        btn.className = 'type-toggle';
        btn.textContent = hidden ? 'show types' : 'hide types';

        btn.addEventListener('click', () => {
            const nowHidden = document.body.classList.toggle('hide-types');
            btn.textContent = nowHidden ? 'show types' : 'hide types';
            localStorage.setItem('cellestial-hide-types', nowHidden);
        });

        pageH1.appendChild(btn);
    }

    // Mark interactive examples that have mobile SVG companions.
    const mobilePlots = document.querySelectorAll(".mobile-plot");
    mobilePlots.forEach(plot => {
        const desktopPlot = plot.previousElementSibling;
        if (desktopPlot && desktopPlot.classList.contains("jupyter_cell")) {
            desktopPlot.classList.add("desktop-plot");
        }
    });

    // "Copy code" next to each "Show code" toggle, so the code can be copied without opening it.
    document.querySelectorAll("details.sd-dropdown").forEach(dropdown => {
        const summary = dropdown.querySelector("summary.sd-summary-title");
        const code = dropdown.querySelector(".sd-summary-content pre");
        if (!summary || !code) {
            return;
        }

        const copyButton = document.createElement("button");
        copyButton.type = "button";
        copyButton.className = "cl-copy-code";
        copyButton.textContent = "Copy code";
        copyButton.addEventListener("click", event => {
            event.preventDefault(); // keep the dropdown as it is
            navigator.clipboard.writeText(code.textContent.replace(/\n$/, "")).then(() => {
                copyButton.textContent = "Copied";
                window.setTimeout(() => { copyButton.textContent = "Copy code"; }, 1500);
            });
        });
        summary.appendChild(copyButton);
    });

    // Thumbnails of each function's first example, rendered at build time
    // by sphinx/_ext/api_thumbnails.py. Hover shows one; touch screens get them inline.
    const apiLinks = document.querySelectorAll("table.autosummary a.reference.internal");
    if (!apiLinks.length) {
        return;
    }
    const contentRoot = new URL(document.documentElement.dataset.content_root || "./", window.location.href);
    const thumbnailRoot = new URL("_static/api-thumbnails/", contentRoot);
    fetch(new URL("manifest.json", thumbnailRoot))
        .then(response => (response.ok ? response.json() : {}))
        .then(manifest => attachThumbnails(apiLinks, manifest, thumbnailRoot))
        .catch(() => {});
});

function attachThumbnails(apiLinks, manifest, thumbnailRoot) {
    const thumbnailFor = link => {
        const name = new URL(link.href).hash.replace(/^#cellestial\./, "");
        return name in manifest ? new URL(`${name}.png?v=${manifest[name]}`, thumbnailRoot).href : null;
    };

    if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
        apiLinks.forEach(link => {
            const source = thumbnailFor(link);
            if (source) {
                const image = document.createElement("img");
                image.className = "api-thumbnail-inline";
                image.src = source;
                image.alt = `Example of ${link.textContent.trim()}`;
                image.loading = "lazy";
                link.after(image);
            }
        });
        return;
    }

    const tooltip = document.createElement("div");
    tooltip.className = "api-figure-tooltip";
    tooltip.setAttribute("role", "tooltip");
    tooltip.setAttribute("aria-hidden", "true");
    const image = document.createElement("img");
    image.alt = "";
    tooltip.appendChild(image);
    document.body.appendChild(tooltip);

    let showTimer = null;
    let activeLink = null;

    function positionTooltip(link) {
        const linkBounds = link.getBoundingClientRect();
        const gap = 12;
        const padding = 12;
        const width = tooltip.offsetWidth;
        const height = tooltip.offsetHeight;
        let left = linkBounds.right + gap;
        if (left + width > window.innerWidth - padding) {
            left = linkBounds.left - gap - width;
        }
        left = Math.max(padding, Math.min(left, window.innerWidth - width - padding));
        const centredTop = linkBounds.top + linkBounds.height / 2 - height / 2;
        const top = Math.max(padding, Math.min(centredTop, window.innerHeight - height - padding));
        tooltip.style.left = `${left}px`;
        tooltip.style.top = `${top}px`;
    }

    function hideTooltip() {
        window.clearTimeout(showTimer);
        activeLink = null;
        tooltip.classList.remove("is-visible");
        tooltip.setAttribute("aria-hidden", "true");
    }

    function showTooltip(link) {
        const source = thumbnailFor(link);
        if (!source) {
            return;
        }
        window.clearTimeout(showTimer);
        activeLink = link;
        showTimer = window.setTimeout(() => {
            image.src = source;
            image.decode().catch(() => {}).then(() => {
                if (activeLink !== link) {
                    return; // the pointer left while the image was loading
                }
                positionTooltip(link);
                tooltip.classList.add("is-visible");
                tooltip.setAttribute("aria-hidden", "false");
            });
        }, 150);
    }

    apiLinks.forEach(link => {
        link.removeAttribute("title");
        link.addEventListener("mouseenter", () => showTooltip(link));
        link.addEventListener("mouseleave", hideTooltip);
        link.addEventListener("focus", () => showTooltip(link));
        link.addEventListener("blur", hideTooltip);
    });

    document.addEventListener("keydown", event => {
        if (event.key === "Escape") {
            hideTooltip();
        }
    });
}

/* Showcase on the landing page: step through the plots of a card */
document.addEventListener("DOMContentLoaded", () => {
    for (const card of document.querySelectorAll(".cl-show-card")) {
        const plots = [...card.querySelectorAll(".cl-show-plot")];
        if (plots.length < 2) continue;
        let current = 0;

        const count = document.createElement("span");
        count.className = "cl-show-count";
        const load = (index) => {
            plots.at(index % plots.length).querySelector("img").loading = "eager";
        };
        const show = (index) => {
            plots[current].hidden = true;
            current = (index + plots.length) % plots.length;
            plots[current].hidden = false;
            count.textContent = `${current + 1}/${plots.length}`;
        };
        const addButton = (name, label, sign, step) => {
            const button = document.createElement("button");
            button.type = "button";
            button.className = `cl-show-step cl-show-${name}`;
            button.setAttribute("aria-label", `${label} plot, ${card.getAttribute("aria-label")}`);
            button.textContent = sign;
            button.addEventListener("click", () => {
                show(current + step);
                load(current + step);
            });
            card.append(button);
        };
        addButton("previous", "Previous", "\u276E", -1);
        addButton("next", "Next", "\u276F", 1);
        card.append(count);
        show(0);

        // fetch the neighbor once the card has attention, so that a click shows it at once
        card.addEventListener("pointerenter", () => load(current + 1));
    }
});
