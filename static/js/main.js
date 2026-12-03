document.addEventListener("DOMContentLoaded", () => {
  // 1. Hero banner slider (< / >)
  const slides = Array.from(document.querySelectorAll(".hero-slide"));
  if (slides.length > 0) {
    let idx = 0;
    const showSlide = (nextIdx) => {
      slides[idx].classList.remove("active");
      idx = (nextIdx + slides.length) % slides.length;
      slides[idx].classList.add("active");
    };
    document.querySelector(".slider-arrow.prev")?.addEventListener("click", () => showSlide(idx - 1));
    document.querySelector(".slider-arrow.next")?.addEventListener("click", () => showSlide(idx + 1));
    setInterval(() => showSlide(idx + 1), 6000);
  }

  // 2. Generic tab switchers
  document.querySelectorAll("[data-tab-group]").forEach((group) => {
    const buttons = group.querySelectorAll(".tab-btn[data-tab-target]");
    const panels = group.querySelectorAll(".tab-panel");
    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-tab-target");
        buttons.forEach((b) => b.classList.remove("active"));
        panels.forEach((p) => p.classList.toggle("active", p.id === target));
        btn.classList.add("active");
      });
    });
  });

  // 3. FAQ / Detail accordions
  document.querySelectorAll(".accordion-trigger").forEach((trigger) => {
    trigger.addEventListener("click", () => {
      trigger.closest(".accordion-item")?.classList.toggle("open");
    });
  });

  // 4. Leadership bio XEM THÊM / RÚT GỌN
  document.querySelectorAll("[data-bio-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const box = btn.previousElementSibling;
      if (!box) return;
      const hidden = box.style.display === "none" || !box.style.display;
      box.style.display = hidden ? "block" : "none";
      btn.textContent = hidden ? "RÚT GỌN" : "XEM THÊM";
    });
  });

  // 5. Mobile drawer (#mobileMenu)
  const drawer = document.getElementById("mobileMenu");
  document.getElementById("mobileToggle")?.addEventListener("click", () => drawer?.classList.add("open"));
  document.getElementById("mobileClose")?.addEventListener("click", () => drawer?.classList.remove("open"));
  drawer?.addEventListener("click", (e) => {
    if (e.target === drawer) drawer.classList.remove("open");
  });

  // 6. Back-to-top button
  document.querySelector(".float-top")?.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  // 7. Bao Tam An auto fee preview calculator
  const pricingEl = document.getElementById("bta-pricing-data");
  if (pricingEl) {
    const pricing = JSON.parse(pricingEl.textContent || "{}");
    const planSelect = document.getElementById("id_plan");
    const cycleSelect = document.getElementById("id_billing_cycle");
    const feeOutput = document.getElementById("bta_fee_preview");
    const updateFee = () => {
      if (!planSelect || !cycleSelect || !feeOutput) return;
      const p = pricing[planSelect.value];
      const val = p ? p[cycleSelect.value] : 0;
      feeOutput.value = val ? `${Number(val).toLocaleString("vi-VN")} VNĐ` : "0 VNĐ";
    };
    planSelect?.addEventListener("change", updateFee);
    cycleSelect?.addEventListener("change", updateFee);
    updateFee();
  }

  // 8. Cascading Province -> Ward JSON fetch (Network & Agent Registration)
  document.querySelectorAll("select[data-wards-api]").forEach((provSelect) => {
    const targetId = provSelect.getAttribute("data-ward-target");
    const wardSelect = document.getElementById(targetId);
    const apiUrl = provSelect.getAttribute("data-wards-api");
    if (!wardSelect || !apiUrl) return;
    provSelect.addEventListener("change", async () => {
      const pid = provSelect.value;
      wardSelect.innerHTML = '<option value="">-- Tất cả Phường/Xã --</option>';
      if (!pid) return;
      const res = await fetch(`${apiUrl}?province=${encodeURIComponent(pid)}`);
      if (!res.ok) return;
      const data = await res.json();
      (data.wards || []).forEach((w) => {
        const opt = document.createElement("option");
        opt.value = w.id;
        opt.textContent = w.name;
        wardSelect.appendChild(opt);
      });
    });
  });
});

