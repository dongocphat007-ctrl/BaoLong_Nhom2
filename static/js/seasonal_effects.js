/**
 * BaoLong Seasonal Canvas Engine (orchestrated via Django Admin SeasonalTheme)
 * Modes: constellation | petals | fireworks | sunbeams | leaves | snowflakes | none
 */
(() => {
  const canvas = document.getElementById("bl-seasonal-canvas");
  if (!canvas) return;

  const prefersReduced =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const effect = document.body.getAttribute("data-effect") || "constellation";
  if (prefersReduced || effect === "none") {
    canvas.style.display = "none";
    return;
  }

  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  const rootStyle = getComputedStyle(document.documentElement);
  const gold1 = (rootStyle.getPropertyValue("--bl-gold-1") || "#e0c25c").trim();
  const gold2 = (rootStyle.getPropertyValue("--bl-gold-2") || "#a88742").trim();
  const primary = (rootStyle.getPropertyValue("--bl-primary") || "#146187").trim();

  const rawDensity = parseInt((document.body.getAttribute("data-density") || "42").replace(",", "."), 10);
  const rawSpeed = parseFloat((document.body.getAttribute("data-speed") || "1.0").replace(",", "."));
  const baseSpeed = Math.max(0.25, Math.min(2.5, Number.isFinite(rawSpeed) ? rawSpeed : 1.0));
  const isMobile = window.innerWidth < 768;
  const count = Math.max(12, Math.min(110, isMobile ? Math.round(rawDensity * 0.55) : rawDensity));

  let width = 0;
  let height = 0;
  const pointer = { x: -9999, y: -9999, active: false };

  const resize = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = Math.floor(width * dpr);
    canvas.height = Math.floor(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  resize();
  window.addEventListener("resize", resize);

  window.addEventListener("mousemove", (e) => {
    pointer.x = e.clientX;
    pointer.y = e.clientY;
    pointer.active = true;
  });
  window.addEventListener("mouseleave", () => {
    pointer.active = false;
  });

  const rand = (min, max) => min + Math.random() * (max - min);
  const particles = [];
  const sparks = [];

  const createParticle = (initial = false) => {
    const p = {
      x: rand(0, width),
      y: initial ? rand(0, height) : rand(-60, -10),
      r: rand(5.2, 10.8),
      vx: rand(-0.45, 0.45) * baseSpeed,
      vy: rand(0.55, 1.45) * baseSpeed,
      rot: rand(0, Math.PI * 2),
      vrot: rand(-0.025, 0.025),
      alpha: rand(0.55, 0.94),
      phase: rand(0, Math.PI * 2),
      kind: Math.random(),
    };
    if (effect === "constellation") {
      p.y = rand(0, height);
      p.r = rand(2.8, 5.4);
      p.vx = rand(-0.45, 0.45) * baseSpeed;
      p.vy = rand(-0.45, 0.45) * baseSpeed;
    } else if (effect === "sunbeams") {
      p.y = initial ? rand(0, height) : rand(height + 10, height + 60);
      p.vy = -rand(0.45, 1.2) * baseSpeed;
      p.r = rand(12, 30);
      p.alpha = rand(0.24, 0.50);
    }
    return p;
  };

  for (let i = 0; i < count; i += 1) {
    particles.push(createParticle(true));
  }

  const spawnFirework = () => {
    const cx = rand(width * 0.15, width * 0.85);
    const cy = rand(height * 0.14, height * 0.48);
    const palette = [gold1, "#f97316", "#ef4444", "#38bdf8", "#fef08a"];
    const color = palette[Math.floor(Math.random() * palette.length)];
    const burstCount = isMobile ? 22 : 36;
    for (let i = 0; i < burstCount; i += 1) {
      const ang = (Math.PI * 2 * i) / burstCount + rand(-0.08, 0.08);
      const spd = rand(1.8, 5.4) * baseSpeed;
      sparks.push({
        x: cx,
        y: cy,
        vx: Math.cos(ang) * spd,
        vy: Math.sin(ang) * spd,
        life: 1.0,
        decay: rand(0.011, 0.022),
        color,
        size: rand(3.2, 5.6),
      });
    }
  };

  const drawPetal = (p) => {
    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.rotate(p.rot);
    ctx.globalAlpha = p.alpha;
    if (p.kind > 0.36) {
      // 5-petal golden apricot blossom (Hoa mai vàng) with radial depth
      const maiGrad = ctx.createRadialGradient(0, 0, 0, 0, 0, p.r * 1.4);
      maiGrad.addColorStop(0, "#fef08a");
      maiGrad.addColorStop(0.65, "#facc15");
      maiGrad.addColorStop(1, "#eab308");
      ctx.fillStyle = maiGrad;
      for (let i = 0; i < 5; i += 1) {
        ctx.rotate((Math.PI * 2) / 5);
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.bezierCurveTo(p.r * 0.55, p.r * 0.45, p.r * 0.65, p.r * 1.35, 0, p.r * 1.45);
        ctx.bezierCurveTo(-p.r * 0.65, p.r * 1.35, -p.r * 0.55, p.r * 0.45, 0, 0);
        ctx.fill();
      }
      ctx.fillStyle = "#b45309";
      ctx.beginPath();
      ctx.arc(0, 0, p.r * 0.28, 0, Math.PI * 2);
      ctx.fill();
    } else {
      // Notched cherry-pink peach petal (Hoa đào)
      const daoGrad = ctx.createLinearGradient(0, -p.r, 0, p.r);
      daoGrad.addColorStop(0, "#ffe4e6");
      daoGrad.addColorStop(0.5, "#fda4af");
      daoGrad.addColorStop(1, "#fb7185");
      ctx.fillStyle = daoGrad;
      ctx.beginPath();
      ctx.moveTo(0, -p.r * 1.15);
      ctx.bezierCurveTo(p.r * 0.78, -p.r * 0.7, p.r * 0.65, p.r * 0.7, 0, p.r * 1.1);
      ctx.bezierCurveTo(-p.r * 0.65, p.r * 0.7, -p.r * 0.78, -p.r * 0.7, 0, -p.r * 1.15);
      ctx.fill();
    }
    ctx.restore();
  };

  const drawLeaf = (p) => {
    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.rotate(p.rot);
    ctx.globalAlpha = p.alpha;
    if (p.kind > 0.45) {
      // 5-Point Autumn Maple Leaf (Lá Phong Đỏ & Hổ Phách)
      const mapleGrad = ctx.createLinearGradient(0, -p.r * 1.4, 0, p.r * 1.3);
      mapleGrad.addColorStop(0, p.kind > 0.72 ? "#ef4444" : "#f59e0b");
      mapleGrad.addColorStop(1, "#b45309");
      ctx.fillStyle = mapleGrad;
      ctx.beginPath();
      ctx.moveTo(0, -p.r * 1.45);
      ctx.lineTo(p.r * 0.35, -p.r * 0.6);
      ctx.lineTo(p.r * 1.25, -p.r * 0.75);
      ctx.lineTo(p.r * 0.72, -p.r * 0.05);
      ctx.lineTo(p.r * 1.15, p.r * 0.55);
      ctx.lineTo(p.r * 0.25, p.r * 0.45);
      ctx.lineTo(0, p.r * 0.85);
      ctx.lineTo(-p.r * 0.25, p.r * 0.45);
      ctx.lineTo(-p.r * 1.15, p.r * 0.55);
      ctx.lineTo(-p.r * 0.72, -p.r * 0.05);
      ctx.lineTo(-p.r * 1.25, -p.r * 0.75);
      ctx.lineTo(-p.r * 0.35, -p.r * 0.6);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#78350f";
      ctx.lineWidth = 1.05;
      ctx.beginPath();
      ctx.moveTo(0, -p.r * 0.9);
      ctx.lineTo(0, p.r * 1.35);
      ctx.stroke();
    } else {
      // Scalloped Golden Ginkgo Fan Leaf (Lá Ngân Hạnh Vàng)
      const ginkgoGrad = ctx.createRadialGradient(0, p.r * 0.5, 0, 0, -p.r * 0.2, p.r * 1.4);
      ginkgoGrad.addColorStop(0, "#fef08a");
      ginkgoGrad.addColorStop(1, "#d97706");
      ctx.fillStyle = ginkgoGrad;
      ctx.beginPath();
      ctx.moveTo(0, p.r * 0.75);
      ctx.quadraticCurveTo(-p.r * 1.35, 0, -p.r * 0.95, -p.r * 0.95);
      ctx.quadraticCurveTo(-p.r * 0.3, -p.r * 1.15, 0, -p.r * 0.55);
      ctx.quadraticCurveTo(p.r * 0.3, -p.r * 1.15, p.r * 0.95, -p.r * 0.95);
      ctx.quadraticCurveTo(p.r * 1.35, 0, 0, p.r * 0.75);
      ctx.fill();
      ctx.strokeStyle = "#92400e";
      ctx.lineWidth = 1.05;
      ctx.beginPath();
      ctx.moveTo(0, p.r * 0.72);
      ctx.lineTo(0, p.r * 1.32);
      ctx.stroke();
    }
    ctx.restore();
  };

  const drawSnowflake = (p) => {
    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.rotate(p.rot);
    ctx.globalAlpha = p.alpha * 0.92;
    const isGold = p.kind > 0.75;
    ctx.strokeStyle = isGold ? gold1 : "#60a5fa";
    ctx.lineWidth = isGold ? 2.0 : 1.75;
    const arm = p.r * 1.45;
    for (let i = 0; i < 6; i += 1) {
      ctx.rotate(Math.PI / 3);
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(0, arm);
      ctx.moveTo(0, arm * 0.55);
      ctx.lineTo(arm * 0.25, arm * 0.78);
      ctx.moveTo(0, arm * 0.55);
      ctx.lineTo(-arm * 0.25, arm * 0.78);
      ctx.stroke();
    }
    ctx.restore();
  };

  const drawSunbeam = (p) => {
    ctx.save();
    ctx.globalAlpha = p.alpha;
    const grad = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r);
    if (p.kind > 0.42) {
      grad.addColorStop(0, "#fef08a");
      grad.addColorStop(0.55, gold1);
      grad.addColorStop(1, "rgba(224, 194, 92, 0)");
    } else {
      grad.addColorStop(0, "#bae6fd");
      grad.addColorStop(0.55, "#0ea5e9");
      grad.addColorStop(1, "rgba(14, 165, 233, 0)");
    }
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
    ctx.fill();

    // Rotating 4-point sun-glint diamond inside luminous gold orbs
    if (p.kind > 0.55) {
      ctx.translate(p.x, p.y);
      ctx.rotate(p.rot);
      ctx.fillStyle = "rgba(255, 255, 255, 0.85)";
      const sr = p.r * 0.55;
      ctx.beginPath();
      ctx.moveTo(0, -sr);
      ctx.lineTo(sr * 0.22, -sr * 0.22);
      ctx.lineTo(sr, 0);
      ctx.lineTo(sr * 0.22, sr * 0.22);
      ctx.lineTo(0, sr);
      ctx.lineTo(-sr * 0.22, sr * 0.22);
      ctx.lineTo(-sr, 0);
      ctx.lineTo(-sr * 0.22, -sr * 0.22);
      ctx.closePath();
      ctx.fill();
    }
    ctx.restore();
  };

  let tick = 0;
  let rafId = null;

  const frame = () => {
    tick += 1;
    ctx.clearRect(0, 0, width, height);

    if (effect === "constellation") {
      const linkDist = isMobile ? 105 : 145;
      for (let i = 0; i < particles.length; i += 1) {
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0 || p.x > width) p.vx *= -1;
        if (p.y < 0 || p.y > height) p.vy *= -1;

        // Subtle pointer attraction
        if (pointer.active) {
          const dx = pointer.x - p.x;
          const dy = pointer.y - p.y;
          const d = Math.hypot(dx, dy);
          if (d < 160 && d > 1) {
            ctx.beginPath();
            ctx.strokeStyle = `rgba(224, 194, 92, ${(1 - d / 160) * 0.35})`;
            ctx.lineWidth = 1;
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(pointer.x, pointer.y);
            ctx.stroke();
          }
        }

        for (let j = i + 1; j < particles.length; j += 1) {
          const q = particles[j];
          const dist = Math.hypot(p.x - q.x, p.y - q.y);
          if (dist < linkDist) {
            ctx.beginPath();
            ctx.strokeStyle = `rgba(20, 97, 135, ${(1 - dist / linkDist) * 0.16})`;
            ctx.lineWidth = 0.9;
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(q.x, q.y);
            ctx.stroke();
          }
        }

        ctx.beginPath();
        ctx.fillStyle = p.kind > 0.45 ? gold2 : primary;
        ctx.globalAlpha = 0.45;
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
        ctx.globalAlpha = 1;
      }
    } else if (effect === "fireworks") {
      if (tick % 46 === 1 || sparks.length < 6) {
        spawnFirework();
      }
      for (let i = sparks.length - 1; i >= 0; i -= 1) {
        const s = sparks[i];
        s.x += s.vx;
        s.y += s.vy;
        s.vy += 0.032;
        s.vx *= 0.985;
        s.life -= s.decay;
        if (s.life <= 0) {
          sparks.splice(i, 1);
          continue;
        }
        ctx.save();
        ctx.globalAlpha = Math.max(0, s.life);
        ctx.strokeStyle = s.color;
        ctx.lineWidth = s.size * 0.72;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(s.x - s.vx * 2.6, s.y - s.vy * 2.6);
        ctx.lineTo(s.x, s.y);
        ctx.stroke();
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.size * 0.52, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
      // Subtle rising golden sparkles
      for (const p of particles) {
        p.y += p.vy * 0.6;
        p.x += Math.sin(tick * 0.02 + p.phase) * 0.35;
        if (p.y > height + 20) Object.assign(p, createParticle(false));
        ctx.save();
        ctx.globalAlpha = 0.5;
        ctx.fillStyle = gold1;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 2.8, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
    } else {
      for (const p of particles) {
        p.phase += 0.02;
        p.x += p.vx + Math.sin(p.phase) * 0.45 * baseSpeed;
        p.y += p.vy;
        p.rot += p.vrot * baseSpeed;

        if (pointer.active) {
          const dx = p.x - pointer.x;
          const dy = p.y - pointer.y;
          const dist = Math.hypot(dx, dy);
          if (dist < 110 && dist > 1) {
            p.x += (dx / dist) * 1.4;
            p.y += (dy / dist) * 0.7;
          }
        }

        if (effect === "sunbeams") {
          if (p.y < -40) Object.assign(p, createParticle(false));
          drawSunbeam(p);
        } else {
          if (p.y > height + 30 || p.x < -40 || p.x > width + 40) {
            Object.assign(p, createParticle(false));
          }
          if (effect === "petals") drawPetal(p);
          else if (effect === "leaves") drawLeaf(p);
          else drawSnowflake(p);
        }
      }
    }

    rafId = requestAnimationFrame(frame);
  };

  document.addEventListener("visibilitychange", () => {
    if (document.hidden && rafId) {
      cancelAnimationFrame(rafId);
      rafId = null;
    } else if (!document.hidden && !rafId) {
      rafId = requestAnimationFrame(frame);
    }
  });

  rafId = requestAnimationFrame(frame);
})();
