document.addEventListener("DOMContentLoaded", () => {
  // 0. SVG Preloader & Split Curtain Reveal (BCTN 2025 style, once per session or on preview switch)
  const preloader = document.getElementById("bl-preloader");
  const isPreview = Boolean(document.body.getAttribute("data-preview-theme"));
  const alreadyLoaded = sessionStorage.getItem("bl_preloaded_once") === "1";

  const revealHeroLetters = () => {
    document.querySelectorAll("[data-letter-reveal]").forEach((el) => {
      const text = (el.textContent || "").trim();
      if (!text || el.dataset.splitDone === "1") return;
      el.dataset.splitDone = "1";
      el.textContent = "";
      [...text].forEach((ch, idx) => {
        const span = document.createElement("span");
        span.className = "hero-char";
        span.textContent = ch === " " ? "\u00A0" : ch;
        el.appendChild(span);
        setTimeout(() => span.classList.add("move"), Math.min(idx * 24, 700));
      });
    });
  };

  if (preloader) {
    if (alreadyLoaded && !isPreview) {
      preloader.classList.add("is-done");
      revealHeroLetters();
    } else {
      sessionStorage.setItem("bl_preloaded_once", "1");
      setTimeout(() => {
        preloader.classList.add("is-opening");
        revealHeroLetters();
        setTimeout(() => preloader.classList.add("is-done"), 750);
      }, 650);
    }
  } else {
    revealHeroLetters();
  }

  // 1. Scroll Reading Progress Bar + Mouse Cursor Glow
  const progressBar = document.getElementById("bl-scroll-progress");
  const scrollCue = document.querySelector(".hero-scroll-cue");
  const updateScroll = () => {
    const docH = document.documentElement.scrollHeight - window.innerHeight;
    const pct = docH > 0 ? Math.min(100, (window.scrollY / docH) * 100) : 0;
    if (progressBar) progressBar.style.width = `${pct}%`;
    if (scrollCue) scrollCue.style.opacity = window.scrollY > 80 ? "0" : "1";
  };
  window.addEventListener("scroll", updateScroll, { passive: true });
  updateScroll();

  const cursorGlow = document.getElementById("bl-cursor-glow");
  if (cursorGlow && document.body.getAttribute("data-cursor-glow") === "1") {
    window.addEventListener("mousemove", (e) => {
      cursorGlow.style.left = `${e.clientX}px`;
      cursorGlow.style.top = `${e.clientY}px`;
      cursorGlow.classList.add("active");
    });
  }

  // 2. 3D Tilt on Hero Polygonal Medallion + Click-to-Parade + Card Cursor Spotlight + Magnetic Buttons
  document.querySelectorAll("[data-tilt-card]").forEach((card) => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      const x = ((e.clientX - rect.left) / rect.width - 0.5) * 14;
      const y = ((e.clientY - rect.top) / rect.height - 0.5) * -14;
      card.style.transform = `perspective(800px) rotateX(${y}deg) rotateY(${x}deg)`;
    });
    card.addEventListener("mouseleave", () => {
      card.style.transform = "perspective(800px) rotateX(0deg) rotateY(0deg)";
    });
    card.addEventListener("click", () => {
      if (typeof window.replayBaoLongParade === "function") {
        window.replayBaoLongParade();
      }
    });
  });

  document.querySelectorAll(".kpi-card, .card-luxury").forEach((card) => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - rect.left}px`);
      card.style.setProperty("--my", `${e.clientY - rect.top}px`);
    });
  });

  document.querySelectorAll("[data-magnetic]").forEach((el) => {
    el.addEventListener("mousemove", (e) => {
      const rect = el.getBoundingClientRect();
      const dx = (e.clientX - (rect.left + rect.width / 2)) * 0.16;
      const dy = (e.clientY - (rect.top + rect.height / 2)) * 0.22;
      el.style.transform = `translate3d(${dx.toFixed(1)}px, ${dy.toFixed(1)}px, 0)`;
    });
    el.addEventListener("mouseleave", () => {
      el.style.transform = "";
    });
  });

  // 3. IntersectionObserver Scroll Reveal + Stagger (also reveals passed sections cleanly on anchor jump)
  const reveals = Array.from(document.querySelectorAll(".js-reveal"));
  const revealVisibleOrPassed = () => {
    const cutoff = window.innerHeight * 0.96;
    reveals.forEach((el) => {
      if (!el.classList.contains("revealed") && el.getBoundingClientRect().top <= cutoff) {
        el.classList.add("revealed");
      }
    });
  };
  if ("IntersectionObserver" in window && reveals.length > 0) {
    const revObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("revealed");
            revObs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08 }
    );
    reveals.forEach((el, idx) => {
      el.style.transitionDelay = `${(idx % 4) * 60}ms`;
      revObs.observe(el);
    });
    window.addEventListener("scroll", revealVisibleOrPassed, { passive: true });
    window.addEventListener("hashchange", () => setTimeout(revealVisibleOrPassed, 80));
    revealVisibleOrPassed();
  } else {
    reveals.forEach((el) => el.classList.add("revealed"));
  }

  // 4. Waypoint Animated KPI Number Counters (BCTN 2025 style)
  const counters = Array.from(document.querySelectorAll("[data-count-target]"));
  const animateCounter = (el) => {
    if (el.dataset.counted === "1") return;
    el.dataset.counted = "1";
    const target = parseInt(el.getAttribute("data-count-target") || "0", 10);
    const duration = 1000;
    const start = performance.now();
    const tick = (now) => {
      const ratio = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - ratio, 3);
      const val = Math.round(target * eased);
      el.textContent = val.toLocaleString("vi-VN");
      if (ratio < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if ("IntersectionObserver" in window && counters.length > 0) {
    const cntObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            cntObs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.35 }
    );
    counters.forEach((c) => cntObs.observe(c));
  }

  // 5. Floating Center Sub-Nav Scroll-Spy
  const spyLinks = Array.from(document.querySelectorAll("[data-spy-link]"));
  if (spyLinks.length > 0 && "IntersectionObserver" in window) {
    const sections = spyLinks
      .map((l) => document.querySelector(l.getAttribute("href")))
      .filter(Boolean);
    const spyObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = `#${entry.target.id}`;
            spyLinks.forEach((l) => l.classList.toggle("active", l.getAttribute("href") === id));
          }
        });
      },
      { rootMargin: "-30% 0px -55% 0px" }
    );
    sections.forEach((s) => spyObs.observe(s));
  }

  // 6. Scroll-driven SVG Line-Draw, Hero Wireframe Parallax & Investor Animated Bars
  const lineDrawEnabled = document.body.getAttribute("data-line-draw") === "1";
  const scrollPaths = lineDrawEnabled ? Array.from(document.querySelectorAll("[data-scroll-draw]")) : [];
  scrollPaths.forEach((p) => {
    try {
      const len = p.getTotalLength();
      p.dataset.totalLen = String(len);
      p.style.strokeDasharray = `${len}`;
      p.style.strokeDashoffset = `${len}`;
    } catch (_) {
      // Ignore non-geometry elements
    }
  });
  const parallaxEls = lineDrawEnabled ? Array.from(document.querySelectorAll("[data-parallax]")) : [];

  const updateScrollMotion = () => {
    const winH = window.innerHeight || 800;
    scrollPaths.forEach((p) => {
      const len = parseFloat(p.dataset.totalLen || "0");
      if (!len) return;
      const rect = p.getBoundingClientRect();
      // Start drawing early for Hero paths; otherwise scrub smoothly as element enters viewport
      const progress = Math.max(0, Math.min(1, (winH * 0.92 - rect.top) / (winH * 0.65 + rect.height * 0.35)));
      p.style.strokeDashoffset = `${len * (1 - progress)}`;
    });
    parallaxEls.forEach((el) => {
      const factor = parseFloat(el.getAttribute("data-parallax") || "0.15");
      el.style.transform = `translate3d(0, ${Math.min(90, window.scrollY * factor)}px, 0)`;
    });
  };
  if (scrollPaths.length > 0 || parallaxEls.length > 0) {
    window.addEventListener("scroll", updateScrollMotion, { passive: true });
    updateScrollMotion();
  }

  const barEls = Array.from(document.querySelectorAll("[data-bar-pct]"));
  if ("IntersectionObserver" in window && barEls.length > 0) {
    const barObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.style.height = `${entry.target.getAttribute("data-bar-pct") || 50}%`;
            barObs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.25 }
    );
    barEls.forEach((b) => barObs.observe(b));
  } else {
    barEls.forEach((b) => {
      b.style.height = `${b.getAttribute("data-bar-pct") || 50}%`;
    });
  }

  // 7. Season Switcher Quick Dock Toggle
  const seasonDock = document.getElementById("bl-season-dock");
  const seasonToggle = document.getElementById("blSeasonToggle");
  seasonToggle?.addEventListener("click", () => {
    const isOpen = seasonDock?.classList.toggle("open");
    seasonToggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
  });
  document.addEventListener("click", (e) => {
    if (seasonDock && !seasonDock.contains(e.target)) {
      seasonDock.classList.remove("open");
      seasonToggle?.setAttribute("aria-expanded", "false");
    }
  });

  // 7. Hero banner slider (< / > + dots)
  const slides = Array.from(document.querySelectorAll(".hero-slide"));
  const dots = Array.from(document.querySelectorAll(".slider-dot"));
  if (slides.length > 0) {
    let idx = 0;
    const showSlide = (nextIdx) => {
      slides[idx].classList.remove("active");
      dots[idx]?.classList.remove("active");
      idx = (nextIdx + slides.length) % slides.length;
      slides[idx].classList.add("active");
      dots[idx]?.classList.add("active");
    };
    document.querySelector(".slider-arrow.prev")?.addEventListener("click", () => showSlide(idx - 1));
    document.querySelector(".slider-arrow.next")?.addEventListener("click", () => showSlide(idx + 1));
    dots.forEach((d) =>
      d.addEventListener("click", () => showSlide(parseInt(d.dataset.slideIndex || "0", 10)))
    );
    setInterval(() => showSlide(idx + 1), 6500);
  }

  // 8. Generic tab switchers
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

  // 9. FAQ / Detail accordions
  document.querySelectorAll(".accordion-trigger").forEach((trigger) => {
    trigger.addEventListener("click", () => {
      trigger.closest(".accordion-item")?.classList.toggle("open");
    });
  });

  // 10. Leadership bio XEM THÊM / RÚT GỌN
  const isEn = (document.documentElement.getAttribute("lang") || "vi") === "en";
  document.querySelectorAll("[data-bio-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const box = btn.previousElementSibling;
      if (!box) return;
      const hidden = box.style.display === "none" || !box.style.display;
      box.style.display = hidden ? "block" : "none";
      btn.textContent = hidden ? (isEn ? "SHOW LESS" : "RÚT GỌN") : (isEn ? "READ MORE" : "XEM THÊM");
    });
  });

  // 11. Mobile drawer (#mobileMenu)
  const drawer = document.getElementById("mobileMenu");
  document.getElementById("mobileToggle")?.addEventListener("click", () => drawer?.classList.add("open"));
  document.getElementById("mobileClose")?.addEventListener("click", () => drawer?.classList.remove("open"));
  drawer?.addEventListener("click", (e) => {
    if (e.target === drawer) drawer.classList.remove("open");
  });

  // 12. Back-to-top button
  document.querySelector(".float-top")?.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  // 13. Bao Tam An auto fee preview calculator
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
      feeOutput.value = val ? `${Number(val).toLocaleString(isEn ? "en-US" : "vi-VN")} ${isEn ? "VND" : "VNĐ"}` : `0 ${isEn ? "VND" : "VNĐ"}`;
    };
    planSelect?.addEventListener("change", updateFee);
    cycleSelect?.addEventListener("change", updateFee);
    updateFee();
  }

  // 14. Cascading Province -> Ward JSON fetch (Network & Agent Registration)
  document.querySelectorAll("select[data-wards-api]").forEach((provSelect) => {
    const targetId = provSelect.getAttribute("data-ward-target");
    const wardSelect = document.getElementById(targetId);
    const apiUrl = provSelect.getAttribute("data-wards-api");
    if (!wardSelect || !apiUrl) return;
    provSelect.addEventListener("change", async () => {
      const pid = provSelect.value;
      wardSelect.innerHTML = isEn ? '<option value="">-- All Wards / Communes --</option>' : '<option value="">-- Tất cả Phường/Xã --</option>';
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

  // 15. Network Branch -> Embedded Google Map Switcher
  const mapFrame = document.getElementById("bl-network-map");
  if (mapFrame) {
    document.querySelectorAll("[data-map-lat][data-map-lng]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const lat = btn.getAttribute("data-map-lat");
        const lng = btn.getAttribute("data-map-lng");
        if (!lat || !lng) return;
        const langParam = isEn ? "en" : "vi";
        mapFrame.src = `https://maps.google.com/maps?q=${encodeURIComponent(lat)},${encodeURIComponent(lng)}&hl=${langParam}&z=15&output=embed`;
        mapFrame.scrollIntoView({ behavior: "smooth", block: "nearest" });
      });
    });
  }

  // 16. Recruitment Inline Job Accordion & HR News Carousel
  document.querySelectorAll("[data-job-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetId = btn.getAttribute("data-job-toggle");
      const panelRow = targetId ? document.getElementById(targetId) : null;
      if (!panelRow) return;
      panelRow.classList.toggle("open");
    });
  });

  const hrTrack = document.getElementById("hrNewsCarousel");
  if (hrTrack) {
    document.querySelector("[data-hr-prev]")?.addEventListener("click", () => {
      hrTrack.scrollBy({ left: -320, behavior: "smooth" });
    });
    document.querySelector("[data-hr-next]")?.addEventListener("click", () => {
      hrTrack.scrollBy({ left: 320, behavior: "smooth" });
    });
  }

  // 17. Client-side CV File Upload Validation (.rar/.zip/.doc/.docx/.pdf, strictly < 1MB)
  document.querySelectorAll('input[type="file"][name="cv_file"]').forEach((fileInput) => {
    fileInput.addEventListener("change", () => {
      const wrap = fileInput.closest(".form-group");
      let errBox = wrap?.querySelector(".bl-file-error");
      if (!errBox && wrap) {
        errBox = document.createElement("div");
        errBox.className = "bl-file-error";
        wrap.appendChild(errBox);
      }
      if (errBox) errBox.textContent = "";
      const file = fileInput.files?.[0];
      if (!file) return;
      const ext = file.name.slice(((file.name.lastIndexOf(".") - 1) >>> 0) + 2).toLowerCase();
      const allowed = new Set(["rar", "zip", "doc", "docx", "pdf"]);
      if (!allowed.has(ext)) {
        fileInput.value = "";
        if (errBox) {
          errBox.textContent = isEn
            ? "Only .rar, .zip, .doc, .docx, or .pdf files are accepted."
            : "Chỉ chấp nhận tệp định dạng: .rar, .zip, .doc, .docx, .pdf.";
        }
        return;
      }
      if (file.size >= 1024 * 1024) {
        fileInput.value = "";
        if (errBox) {
          errBox.textContent = isEn
            ? "Attachment size must be strictly under 1MB."
            : "Dung lượng tệp đính kèm phải nhỏ hơn 1MB.";
        }
      }
    });
  });

  // 18. Investor Relations Per-Section AJAX Year Filter
  document.querySelectorAll("select.ir-section-year").forEach((sel) => {
    sel.addEventListener("change", async () => {
      const api = sel.getAttribute("data-api");
      const category = sel.getAttribute("data-category");
      const targetId = sel.getAttribute("data-target");
      const container = targetId ? document.getElementById(targetId) : null;
      if (!api || !category || !container) return;
      const res = await fetch(
        `${api}?category=${encodeURIComponent(category)}&year=${encodeURIComponent(sel.value)}`
      );
      if (!res.ok) return;
      const data = await res.json();
      const docs = data.documents || [];
      container.innerHTML = "";
      if (docs.length === 0) {
        const emptyP = document.createElement("p");
        emptyP.style.color = "var(--bl-muted)";
        emptyP.textContent = isEn
          ? "No documents match the selected year filter."
          : "Không có tài liệu phù hợp với bộ lọc năm đã chọn.";
        container.appendChild(emptyP);
        return;
      }
      docs.forEach((doc) => {
        const card = document.createElement("div");
        card.className = "card card-luxury js-reveal revealed";

        const top = document.createElement("div");
        const meta = document.createElement("small");
        meta.className = "news-meta";
        meta.textContent = `${doc.year_prefix} ${doc.year} • ${doc.published_label} ${doc.published_date}`;
        const h3 = document.createElement("h3");
        h3.style.margin = "6px 0";
        h3.textContent = doc.title;
        top.appendChild(meta);
        top.appendChild(h3);
        if (doc.summary) {
          const p = document.createElement("p");
          p.className = "card-summary";
          p.textContent = doc.summary;
          top.appendChild(p);
        }

        const actions = document.createElement("div");
        actions.style.display = "flex";
        actions.style.gap = "8px";
        actions.style.flexWrap = "wrap";
        const a = document.createElement("a");
        a.target = "_blank";
        a.rel = "noopener";
        if (doc.external_url) {
          a.className = "btn btn-gold-gradient";
          a.href = doc.external_url;
          a.textContent = doc.open_online_label;
        } else if (doc.pdf_url) {
          a.className = "btn btn-primary";
          a.href = doc.pdf_url;
          a.textContent = doc.download_label;
        }
        actions.appendChild(a);
        card.appendChild(top);
        card.appendChild(actions);
        container.appendChild(card);
      });
    });
  });

  // 19. Claim Form Dynamic Validation (no static DOM error leak) & Attachment Validation (<= 5MB)
  const setFieldError = (group, msg) => {
    if (!group) return;
    let errEl = group.querySelector(".bl-field-error");
    if (!msg) {
      errEl?.remove();
      return;
    }
    if (!errEl) {
      errEl = document.createElement("div");
      errEl.className = "bl-field-error";
      errEl.setAttribute("role", "alert");
      group.appendChild(errEl);
    }
    errEl.textContent = msg;
  };

  const claimAttachmentAllowed = new Set(["jpg", "jpeg", "png", "pdf", "doc", "docx"]);
  const validateClaimAttachment = (input) => {
    const group = input.closest(".form-group");
    const file = input.files?.[0];
    if (!file) {
      setFieldError(group, "");
      return true;
    }
    const ext = file.name.slice(((file.name.lastIndexOf(".") - 1) >>> 0) + 2).toLowerCase();
    if (!claimAttachmentAllowed.has(ext)) {
      input.value = "";
      setFieldError(
        group,
        isEn
          ? "Invalid file format (.doc, .docx, .jpeg, .jpg, .pdf, .png)."
          : "Định dạng tệp không hợp lệ (.doc, .docx, .jpeg, .jpg, .pdf, .png)."
      );
      return false;
    }
    if (file.size > 5 * 1024 * 1024) {
      input.value = "";
      setFieldError(
        group,
        isEn ? "Maximum file size is 5MB." : "Dung lượng tệp tối đa là 5MB."
      );
      return false;
    }
    setFieldError(group, "");
    return true;
  };

  document.querySelectorAll('form[data-claim-form]').forEach((claimForm) => {
    const attInput = claimForm.querySelector('input[type="file"][name="attachment"]');
    attInput?.addEventListener("change", () => validateClaimAttachment(attInput));

    const refreshBtn = claimForm.querySelector("[data-verify-refresh]");
    refreshBtn?.addEventListener("click", async () => {
      const url = refreshBtn.getAttribute("data-refresh-url");
      const qEl = claimForm.querySelector("[data-verify-question]");
      const codeInput = claimForm.querySelector('[name="verification_code"]');
      if (!url || !qEl) return;
      try {
        const res = await fetch(url, { headers: { Accept: "application/json" } });
        if (!res.ok) return;
        const data = await res.json();
        if (data.question) qEl.textContent = data.question;
        if (codeInput) {
          codeInput.value = "";
          setFieldError(codeInput.closest(".form-group"), "");
        }
      } catch (_) {
        // Keep form intact if offline
      }
    });

    claimForm.addEventListener("submit", (e) => {
      let valid = true;
      const phoneRe = /^(0|\+?84)[1-9][0-9]{7,9}$/;
      const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

      const requiredMessages = {
        full_name: isEn ? "Please enter your Full Name." : "Vui lòng nhập Họ và tên.",
        phone: isEn ? "Please enter your Phone Number." : "Vui lòng nhập Số điện thoại.",
        email: isEn ? "Please enter your Email address." : "Vui lòng nhập Email.",
        title: isEn ? "Please enter a Subject." : "Vui lòng nhập Tiêu đề.",
        content: isEn ? "Please enter the Claim Details / Message." : "Vui lòng nhập Nội dung.",
      };

      Object.entries(requiredMessages).forEach(([fieldName, msg]) => {
        const input = claimForm.querySelector(`[name="${fieldName}"]`);
        if (!input) return;
        const group = input.closest(".form-group");
        const val = (input.value || "").trim();
        if (!val) {
          setFieldError(group, msg);
          valid = false;
          return;
        }
        if (fieldName === "phone") {
          const norm = val.replace(/[\s().-]/g, "");
          if (!phoneRe.test(norm)) {
            setFieldError(
              group,
              isEn
                ? "Invalid phone number (e.g., 0901234567 or +84 28 3823 9219)."
                : "Số điện thoại không hợp lệ (ví dụ: 0901234567 hoặc +84 28 3823 9219)."
            );
            valid = false;
            return;
          }
        }
        if (fieldName === "email" && !emailRe.test(val)) {
          setFieldError(group, isEn ? "Invalid email address." : "Email không hợp lệ.");
          valid = false;
          return;
        }
        setFieldError(group, "");
      });

      const verifyInput = claimForm.querySelector('[name="verification_code"]');
      if (verifyInput) {
        const group = verifyInput.closest(".form-group");
        if (!(verifyInput.value || "").trim()) {
          setFieldError(
            group,
            isEn ? "Please enter the verification code." : "Vui lòng nhập mã xác thực."
          );
          valid = false;
        } else {
          setFieldError(group, "");
        }
      }

      if (attInput && !validateClaimAttachment(attInput)) {
        valid = false;
      }

      if (!valid) {
        e.preventDefault();
      }
    });
  });
});
