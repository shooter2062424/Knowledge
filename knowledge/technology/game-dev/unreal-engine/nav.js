// 章節目錄與上一章/下一章;新增章節只需改 PAGES。
(function () {
  "use strict";
  var PAGES = [
    ["index.html", "總覽與學習路線"],
    ["01-rendering-pipeline.html", "1. 渲染管線"],
    ["02-geometry.html", "2. 幾何複雜度控制"],
    ["03-lighting-gi.html", "3. 全局光照與反射"],
    ["04-optimization.html", "4. 效能與優化"],
    ["05-history-practice.html", "5. 版本演進、案例與影片查證"],
    ["06-source-nanite.html", "6. 原始碼:Nanite"],
    ["07-source-lumen.html", "7. 原始碼:Lumen"],
    ["08-source-renderer.html", "8. 原始碼:Renderer、VSM、TSR"],
    ["09-compare-geometry-shadows.html", "9. 實拍對比:幾何與陰影"],
    ["10-compare-lighting-image.html", "10. 實拍對比:光照與畫面"],
    ["11-preproduction.html", "11. 開案前評估"]
  ];
  var here = location.pathname.split("/").pop() || "index.html";
  var nav = document.querySelector("nav.side");
  var current = 0;
  PAGES.forEach(function (page, i) {
    var link = document.createElement("a");
    link.href = page[0];
    link.textContent = page[1];
    nav.appendChild(link);
    if (page[0] !== here) return;
    current = i;
    link.className = "on";
    document.querySelectorAll("main h2[id]").forEach(function (h) {
      var sub = document.createElement("a");
      sub.href = "#" + h.id;
      sub.className = "sub";
      sub.textContent = h.textContent;
      nav.appendChild(sub);
    });
  });
  var pager = document.createElement("div");
  pager.className = "pager";
  [current - 1, current + 1].forEach(function (i) {
    var el = document.createElement(PAGES[i] ? "a" : "span");
    if (PAGES[i]) {
      el.href = PAGES[i][0];
      el.textContent = (i < current ? "← " : "") + PAGES[i][1] + (i > current ? " →" : "");
    }
    pager.appendChild(el);
  });
  document.querySelector("main").appendChild(pager);
})();
