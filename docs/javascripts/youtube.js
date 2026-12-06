/*
 * SPDX-FileCopyrightText: 2026 Marcus Baw
 * SPDX-License-Identifier: CC-BY-SA-4.0
 *
 * Click-to-play for the episode cards on the YouTube pages. Each card is a
 * link to the episode on YouTube; with JavaScript, selecting it swaps the
 * card for a player in place instead, so nothing loads from YouTube until a
 * visitor chooses an episode. Ctrl-, Cmd- and Shift-click still open
 * YouTube, as for any link.
 */
document.addEventListener("click", function (event) {
  var card = event.target.closest("a.yt-card[data-yt]");
  if (!card || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) {
    return;
  }
  event.preventDefault();
  var id = card.getAttribute("data-yt");
  var title = card.querySelector(".yt-title").textContent;

  var player = document.createElement("div");
  player.className = "yt-card yt-playing";

  var frame = document.createElement("iframe");
  frame.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0";
  frame.title = title;
  frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
  frame.allowFullscreen = true;

  var caption = document.createElement("a");
  caption.className = "yt-title";
  caption.href = card.href;
  caption.textContent = title;

  var meta = card.querySelector(".yt-meta").cloneNode(true);

  player.append(frame, caption, meta);
  card.replaceWith(player);
  frame.focus();
});
