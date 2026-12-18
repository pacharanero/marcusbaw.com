/*
 * SPDX-FileCopyrightText: 2026 Marcus Baw
 * SPDX-License-Identifier: CC-BY-SA-4.0
 */
(() => {
  const template = document.querySelector("#share-buttons");
  const canonical = document.querySelector('link[rel="canonical"]').href;

  function addButtons(after, title, url) {
    const group = template.content.firstElementChild.cloneNode(true);
    group.setAttribute("aria-label", `Share ${title}`);
    for (const link of group.querySelectorAll("a")) {
      link.href += encodeURIComponent(`${title} ${url}`);
    }

    const status = group.querySelector('[role="status"]');
    let reset;
    group.querySelector("button").addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(url);
        status.textContent = "Copied";
        clearTimeout(reset);
        reset = setTimeout(() => { status.textContent = ""; }, 2500);
      } catch {
        window.prompt("Copy this link:", url);
      }
    });
    after.after(group);
  }

  if (template.hasAttribute("data-single")) {
    const heading = document.querySelector(".md-content__inner h1");
    const title = heading.cloneNode(true);
    title.querySelector(".headerlink")?.remove();
    addButtons(heading, title.textContent.trim(), canonical);
  }

  // Resolve relative links against the public URL, including on local previews.
  for (const link of document.querySelectorAll(".talk-list li > a:first-child, .md-post--excerpt h2:first-child > a.toclink")) {
    const url = new URL(link.getAttribute("href"), canonical).href;
    addButtons(link.closest("h2") || link.parentElement.querySelector(".talk-meta"), link.textContent.trim(), url);
  }
})();
