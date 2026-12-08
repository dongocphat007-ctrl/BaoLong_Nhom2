/**
 * BaoLong 2-Act Center-Screen Parade Engine (Orchestrated by Django Admin)
 * Act 1: Current Year Zodiac Mascot (e.g. 2026 = Golden Horse prancing across center screen)
 * Act 2: Immediately after Act 1 finishes -> Current Season Character (Winter = Santa Claus & Reindeer Sleigh)
 */
(() => {
  const canvas = document.getElementById("bl-parade-canvas");
  const banner = document.getElementById("bl-parade-banner");
  if (!canvas) return;

  const prefersReduced =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const enabled = document.body.getAttribute("data-parade") === "1";
  if (prefersReduced || !enabled) {
    canvas.style.display = "none";
    return;
  }

  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  const isEnLang = (document.documentElement.getAttribute("lang") || "vi") === "en";
  const act1Code = document.body.getAttribute("data-parade-act1") || "horse";
  const act1Label = document.body.getAttribute("data-parade-act1-label") || (isEnLang ? "2026 Mascot • Golden Horse" : "Linh vật 2026 • Ngựa Vàng");
  const act2Code = document.body.getAttribute("data-parade-act2") || "santa";
  const act2Label = document.body.getAttribute("data-parade-act2-label") || (isEnLang ? "Santa Claus & Reindeer" : "Ông Già Noel");
  const repeatSec = Math.max(0, parseInt((document.body.getAttribute("data-parade-repeat") || "0").replace(",", "."), 10) || 0);

  const rootStyle = getComputedStyle(document.documentElement);
  const gold1 = (rootStyle.getPropertyValue("--bl-gold-1") || "#e0c25c").trim();
  const gold2 = (rootStyle.getPropertyValue("--bl-gold-2") || "#a88742").trim();
  const primary = (rootStyle.getPropertyValue("--bl-primary") || "#146187").trim();

  let width = 0;
  let height = 0;
  const resize = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = Math.floor(width * dpr);
    canvas.height = Math.floor(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  resize();
  window.addEventListener("resize", resize);

  const trail = [];
  const spawnTrail = (x, y, mode, sc = 1.8) => {
    const isSanta = mode === "santa";
    const isLion = mode === "lion_dance";
    const isSummer = mode === "summer_balloon";
    const isAutumn = mode === "lantern_carp";
    const isGala = mode === "newyear_gala";
    const originX = isSanta ? x - 86 * sc : mode === "horse" ? x - 48 * sc : x - 34 * sc;
    const count = isSanta || isGala ? 4 : 3;
    for (let i = 0; i < count; i += 1) {
      const r = Math.random();
      let kind = "spark";
      let color = r > 0.5 ? gold1 : primary;
      if (isSanta && r > 0.72) kind = "gift";
      else if (isSanta && r > 0.34) kind = "snow";
      else if (isLion && r > 0.72) kind = "hongbao";
      else if (isLion && r > 0.35) kind = "petal";
      else if (isSummer && r > 0.4) {
        kind = "bubble";
        color = r > 0.7 ? "#38bdf8" : "#fef08a";
      } else if (isAutumn && r > 0.45) {
        kind = "leaf";
        color = r > 0.72 ? "#ef4444" : "#f59e0b";
      } else if (isGala) {
        color = ["#fde047", "#38bdf8", "#f43f5e", "#f97316"][Math.floor(r * 4)];
      }
      trail.push({
        x: originX + (Math.random() - 0.5) * 34,
        y: y + (Math.random() - 0.5) * 34,
        vx: -1.5 - Math.random() * 1.9,
        vy: isSummer ? -0.4 - Math.random() * 1.1 : 0.45 + Math.random() * 1.4,
        size: kind === "gift" || kind === "hongbao" ? 12 + Math.random() * 4 : 4.5 + Math.random() * 4.5,
        rot: Math.random() * Math.PI * 2,
        vrot: (Math.random() - 0.5) * 0.08,
        life: 1.0,
        decay: kind === "gift" || kind === "hongbao" ? 0.013 : 0.019,
        kind,
        color,
      });
    }
  };

  const drawTrail = () => {
    for (let i = trail.length - 1; i >= 0; i -= 1) {
      const p = trail[i];
      p.x += p.vx;
      p.y += p.vy;
      p.vy += p.kind === "bubble" ? -0.015 : 0.02;
      p.rot += p.vrot;
      p.life -= p.decay;
      if (p.life <= 0) {
        trail.splice(i, 1);
        continue;
      }
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.rotate(p.rot);
      ctx.globalAlpha = Math.max(0, p.life);
      if (p.kind === "gift") {
        ctx.fillStyle = p.color === primary ? "#dc2626" : p.color;
        ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size);
        ctx.fillStyle = gold1;
        ctx.fillRect(-p.size / 2, -2, p.size, 4);
        ctx.fillRect(-2, -p.size / 2, 4, p.size);
      } else if (p.kind === "hongbao") {
        ctx.fillStyle = "#dc2626";
        ctx.fillRect(-7.5, -10, 15, 20);
        ctx.strokeStyle = gold1;
        ctx.lineWidth = 1.8;
        ctx.strokeRect(-7.5, -10, 15, 20);
      } else if (p.kind === "petal") {
        ctx.fillStyle = p.color === primary ? "#fb7185" : "#facc15";
        ctx.beginPath();
        ctx.ellipse(0, 0, p.size * 0.55, p.size * 0.95, 0, 0, Math.PI * 2);
        ctx.fill();
      } else if (p.kind === "bubble") {
        ctx.strokeStyle = p.color;
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.arc(0, 0, p.size * 0.72, 0, Math.PI * 2);
        ctx.stroke();
        ctx.fillStyle = "rgba(255, 255, 255, 0.7)";
        ctx.beginPath();
        ctx.arc(-p.size * 0.25, -p.size * 0.25, p.size * 0.2, 0, Math.PI * 2);
        ctx.fill();
      } else if (p.kind === "leaf") {
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.moveTo(0, -p.size);
        ctx.quadraticCurveTo(p.size * 0.85, 0, 0, p.size);
        ctx.quadraticCurveTo(-p.size * 0.85, 0, 0, -p.size);
        ctx.fill();
      } else if (p.kind === "snow") {
        ctx.fillStyle = "#e0f2fe";
        ctx.beginPath();
        ctx.arc(0, 0, p.size * 0.7, 0, Math.PI * 2);
        ctx.fill();
      } else {
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.moveTo(0, -p.size);
        ctx.lineTo(p.size * 0.45, 0);
        ctx.lineTo(0, p.size);
        ctx.lineTo(-p.size * 0.45, 0);
        ctx.closePath();
        ctx.fill();
      }
      ctx.restore();
    }
  };

  // --- Royal Illustrated Golden Pegasus Steed (2026 Bính Ngọ — BCTN Luxury Art) ---
  const drawHorse = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);

    const g1 = Math.sin(t * 9.5);
    const g2 = Math.sin(t * 9.5 + 1.15);
    const bob = Math.sin(t * 4.75) * -5;
    const pitch = Math.sin(t * 4.75 - 0.55) * 0.045;
    const flap = Math.sin(t * 6.8) * 0.14;

    ctx.translate(0, bob);
    ctx.rotate(pitch);

    // 1. Soft sunlit champagne aura + subtle rotating astrolabe halo
    const aura = ctx.createRadialGradient(4, -6, 6, 4, -6, 74);
    aura.addColorStop(0, "rgba(254, 249, 195, 0.72)");
    aura.addColorStop(0.5, "rgba(224, 194, 92, 0.24)");
    aura.addColorStop(1, "rgba(224, 194, 92, 0)");
    ctx.fillStyle = aura;
    ctx.beginPath();
    ctx.arc(4, -6, 74, 0, Math.PI * 2);
    ctx.fill();

    ctx.save();
    ctx.translate(6, -10);
    ctx.rotate(t * 0.55);
    ctx.strokeStyle = "rgba(212, 175, 55, 0.34)";
    ctx.lineWidth = 1;
    ctx.setLineDash([4, 5]);
    ctx.beginPath();
    ctx.arc(0, 0, 52, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();

    const drawHorseWing = (wingFlap, isFar) => {
      ctx.save();
      ctx.translate(isFar ? 8 : 3, isFar ? -15 : -11);
      ctx.rotate((isFar ? -0.22 : -0.06) + wingFlap * (isFar ? 0.8 : 1.0));
      const wGrad = ctx.createLinearGradient(-46, -42, 8, 4);
      if (isFar) {
        wGrad.addColorStop(0, "#d4a638");
        wGrad.addColorStop(1, "#8f6214");
        ctx.globalAlpha = 0.85;
      } else {
        wGrad.addColorStop(0, "#fffef4");
        wGrad.addColorStop(0.55, "#fae394");
        wGrad.addColorStop(1, "#c89626");
      }
      ctx.fillStyle = wGrad;
      ctx.strokeStyle = isFar ? "#7c5310" : "#9c6d18";
      ctx.lineWidth = 0.9;

      // Primary sculpted wing sweep with 5 scalloped feather tips
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.bezierCurveTo(-10, -24, -34, -44, -60, -48);
      ctx.quadraticCurveTo(-50, -34, -43, -32);
      ctx.quadraticCurveTo(-53, -26, -54, -22);
      ctx.quadraticCurveTo(-43, -17, -38, -16);
      ctx.quadraticCurveTo(-47, -10, -46, -6);
      ctx.quadraticCurveTo(-34, -4, -30, -4);
      ctx.quadraticCurveTo(-36, 3, -34, 6);
      ctx.bezierCurveTo(-20, 6, -8, 4, 0, 0);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Delicate inner feather vane highlights on foreground wing
      if (!isFar) {
        ctx.strokeStyle = "rgba(255, 255, 255, 0.72)";
        ctx.lineWidth = 0.9;
        for (let f = 0; f < 4; f += 1) {
          ctx.beginPath();
          ctx.moveTo(-4, -3 - f * 1.5);
          ctx.quadraticCurveTo(-22 - f * 3, -16 - f * 5, -44 - f * 4, -14 - f * 9);
          ctx.stroke();
        }
      }
      ctx.restore();
    };

    const drawHorseLeg = (hipX, hipY, thighAng, kneeAng, isHind, isFar) => {
      ctx.save();
      ctx.translate(hipX, hipY);
      ctx.rotate(thighAng);

      const upperGrad = ctx.createLinearGradient(0, 0, 0, 20);
      if (isFar) {
        upperGrad.addColorStop(0, "#b88222");
        upperGrad.addColorStop(1, "#875a12");
      } else {
        upperGrad.addColorStop(0, "#f5d77f");
        upperGrad.addColorStop(1, "#c99528");
      }
      ctx.fillStyle = upperGrad;
      ctx.strokeStyle = isFar ? "#6e480d" : "#8c5c12";
      ctx.lineWidth = 0.95;

      // Upper muscular leg tapering to joint
      const topW = isHind ? 6.2 : 4.8;
      ctx.beginPath();
      ctx.moveTo(-topW, -2);
      ctx.quadraticCurveTo(isHind ? -7.2 : -5.2, 8, -2.3, 17);
      ctx.lineTo(2.4, 17);
      ctx.quadraticCurveTo(isHind ? 4.8 : 4.4, 8, topW, -2);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Lower cannon + fetlock + sculpted sapphire-obsidian hoof
      ctx.translate(0, 16.5);
      ctx.rotate(kneeAng);
      ctx.fillStyle = upperGrad;
      ctx.beginPath();
      ctx.moveTo(-2.3, 0);
      ctx.quadraticCurveTo(-2.1, 8, -1.7, 15.5);
      ctx.lineTo(1.8, 15.5);
      ctx.quadraticCurveTo(2.2, 8, 2.3, 0);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Fetlock tuft + Sleek angled hoof
      ctx.fillStyle = isFar ? "#1e293b" : "#0f3c56";
      ctx.beginPath();
      ctx.moveTo(-1.8, 15);
      ctx.lineTo(2.1, 15);
      ctx.lineTo(3.9, 19.2);
      ctx.lineTo(-2.2, 19.2);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = gold1;
      ctx.lineWidth = 0.85;
      ctx.beginPath();
      ctx.moveTo(-2, 19);
      ctx.lineTo(3.7, 19);
      ctx.stroke();
      ctx.restore();
    };

    // 2. Far Wing & Far Legs (depth layer)
    drawHorseWing(flap, true);
    drawHorseLeg(-20, 7, 0.35 + g2 * 0.42, -0.35 - Math.max(0, g2) * 0.45, true, true);
    drawHorseLeg(18, 6, -0.45 - g1 * 0.48, Math.max(0, -g1) * 0.8 + 0.15, false, true);

    // 3. Cascading Flowing Silk Tail
    const tailWave1 = Math.sin(t * 8.5) * 6;
    const tailWave2 = Math.cos(t * 7.5) * 5;
    const tailStreams = [
      { dy: -1, w: 6, c1: "#9a6c18", c2: "#e0c25c", dx: 0 },
      { dy: 1.5, w: 4.5, c1: "#d4a638", c2: "#fef08a", dx: -4 },
      { dy: 0, w: 2.5, c1: "#fef9c3", c2: "#ffffff", dx: -6 },
    ];
    for (const s of tailStreams) {
      const tGrad = ctx.createLinearGradient(-30, -8, -72 + s.dx, 14);
      tGrad.addColorStop(0, s.c1);
      tGrad.addColorStop(1, s.c2);
      ctx.strokeStyle = tGrad;
      ctx.lineWidth = s.w;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(-29, -7 + s.dy);
      ctx.bezierCurveTo(
        -45,
        -16 + tailWave1 * 0.5,
        -56,
        6 + tailWave2,
        -71 + s.dx,
        4 + tailWave1 * 0.7 + s.dy
      );
      ctx.stroke();
    }

    // 4. Sculpted Continuous Equine Silhouette (Rump -> Arched Neck -> Noble Head -> Deep Chest)
    ctx.save();
    ctx.shadowColor = "rgba(180, 130, 30, 0.25)";
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 4;

    const coatGrad = ctx.createLinearGradient(-15, -48, 30, 18);
    coatGrad.addColorStop(0, "#fffef0");
    coatGrad.addColorStop(0.28, "#fbe28c");
    coatGrad.addColorStop(0.62, "#e0c25c");
    coatGrad.addColorStop(1, "#b88222");

    ctx.fillStyle = coatGrad;
    ctx.strokeStyle = "#8c5c12";
    ctx.lineWidth = 1.15;
    ctx.beginPath();
    ctx.moveTo(-29, -8); // croup / dock
    ctx.bezierCurveTo(-18, -14, -4, -12, 10, -14); // graceful saddle back & withers
    ctx.bezierCurveTo(19, -24, 24, -42, 34, -50); // proud arched stallion neck crest
    ctx.bezierCurveTo(40, -53, 47, -50, 52, -44); // forehead poll
    ctx.bezierCurveTo(58, -38, 63, -34, 62, -29); // bridge to velvet muzzle
    ctx.bezierCurveTo(59, -25, 51, -24, 46, -28); // curved chin & jawline
    ctx.bezierCurveTo(41, -27, 36, -18, 34, -7); // sculpted throatlatch
    ctx.bezierCurveTo(32, 7, 22, 15, 10, 14); // deep proud chest
    ctx.bezierCurveTo(-4, 13, -18, 13, -29, 10); // athletic belly & flank
    ctx.bezierCurveTo(-37, 6, -37, -4, -29, -8); // muscular hindquarters
    ctx.closePath();
    ctx.fill();
    ctx.restore();
    ctx.strokeStyle = "#8c5c12";
    ctx.lineWidth = 1.1;
    ctx.stroke();

    // Soft glossy shoulder & chest muscle sheen
    ctx.strokeStyle = "rgba(255, 255, 255, 0.55)";
    ctx.lineWidth = 1.6;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(27, -14);
    ctx.quadraticCurveTo(31, -4, 25, 6);
    ctx.moveTo(-24, -5);
    ctx.quadraticCurveTo(-30, 1, -26, 7);
    ctx.stroke();

    // 5. Imperial Bảo Long Sapphire & Gold Saddle Blanket
    const sadGrad = ctx.createLinearGradient(-13, -14, 7, 4);
    sadGrad.addColorStop(0, "#1975a3");
    sadGrad.addColorStop(1, "#0c3c56");
    ctx.fillStyle = sadGrad;
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    ctx.moveTo(-13, -11);
    ctx.quadraticCurveTo(-2, -13, 8, -11);
    ctx.lineTo(10, 2);
    ctx.quadraticCurveTo(-2, 4, -15, 2);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    // Tiny royal diamond emblem on saddle
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.moveTo(-2, -8);
    ctx.lineTo(1, -5);
    ctx.lineTo(-2, -2);
    ctx.lineTo(-5, -5);
    ctx.closePath();
    ctx.fill();

    // 6. Sculpted Twin Ears & Wind-Swept Silk Mane Locks
    // Far ear
    ctx.fillStyle = "#c99528";
    ctx.beginPath();
    ctx.moveTo(39, -49);
    ctx.quadraticCurveTo(41, -59, 44, -59);
    ctx.quadraticCurveTo(45, -53, 44, -48);
    ctx.closePath();
    ctx.fill();

    // Flowing 6-lock layered silk mane along neck crest
    for (let m = 0; m < 6; m += 1) {
      const mx = 34 - m * 3.8;
      const my = -49 + m * 6.2;
      const sway = Math.sin(t * 9 - m * 0.65) * 3.2;
      ctx.fillStyle = m % 2 === 0 ? "#fef9c3" : "#e0c25c";
      ctx.strokeStyle = "#b88222";
      ctx.lineWidth = 0.7;
      ctx.beginPath();
      ctx.moveTo(mx, my);
      ctx.bezierCurveTo(mx - 10, my - 4 + sway, mx - 18, my + 2 + sway, mx - 22, my + 7 + sway * 0.7);
      ctx.bezierCurveTo(mx - 13, my + 7 + sway * 0.5, mx - 6, my + 4, mx - 1, my + 3);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    // Forelock curl sweeping between ears
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.moveTo(39, -50);
    ctx.bezierCurveTo(45, -56, 53, -52, 55, -45);
    ctx.bezierCurveTo(49, -48, 43, -47, 40, -47);
    ctx.closePath();
    ctx.fill();

    // Near sculpted ear
    ctx.fillStyle = "#fae28c";
    ctx.strokeStyle = "#8c5c12";
    ctx.lineWidth = 0.9;
    ctx.beginPath();
    ctx.moveTo(35, -49);
    ctx.quadraticCurveTo(37, -60, 41, -59);
    ctx.quadraticCurveTo(42, -52, 40, -48);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#fef3c7";
    ctx.beginPath();
    ctx.moveTo(36.8, -50);
    ctx.quadraticCurveTo(38.2, -56, 40, -56);
    ctx.quadraticCurveTo(40.2, -52, 39, -49.5);
    ctx.closePath();
    ctx.fill();

    // 7. Crisp Golden Bridle, Expressive Eye, Nostril & Silk Rein
    ctx.strokeStyle = "#0f4c6c";
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    ctx.moveTo(41, -46);
    ctx.lineTo(48, -30); // cheek strap
    ctx.moveTo(54, -37);
    ctx.quadraticCurveTo(57, -33, 55, -27); // noseband
    ctx.stroke();

    // Gold bridle ring & flowing teal-gold rein
    ctx.fillStyle = gold1;
    ctx.beginPath();
    ctx.arc(48, -29, 2.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#e0c25c";
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.moveTo(48, -29);
    ctx.bezierCurveTo(32, -20, 18, -14, 6, -11);
    ctx.stroke();

    // Expressive dark eye + sparkle
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.ellipse(47.2, -41.5, 3, 2.1, -0.25, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#0f293a";
    ctx.beginPath();
    ctx.arc(47.6, -41.5, 1.85, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(48.3, -42.2, 0.75, 0, Math.PI * 2);
    ctx.fill();

    // Delicate nostril & serene smile
    ctx.fillStyle = "#8c5c12";
    ctx.beginPath();
    ctx.ellipse(58.5, -31.5, 1.4, 0.9, 0.5, 0, Math.PI * 2);
    ctx.fill();

    // 8. Foreground Galloping Legs & Foreground Celestial Wing
    drawHorseLeg(-22, 8, 0.35 + g1 * 0.45, -0.35 - Math.max(0, g1) * 0.48, true, false);
    drawHorseLeg(16, 7, -0.45 - g2 * 0.52, Math.max(0, -g2) * 0.85 + 0.14, false, false);
    drawHorseWing(flap, false);

    ctx.restore();
  };

  // --- Enchanted Storybook Santa Claus + Reindeer Sleigh (Winter Act 2) ---
  const drawSantaSleigh = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);

    const floatY = Math.sin(t * 5.2) * 4.5;
    const tilt = Math.sin(t * 5.2 - 0.5) * 0.025;
    ctx.translate(0, floatY);
    ctx.rotate(tilt);

    // 1. Enchanted Aurora Stardust Swirl under Sleigh & Reindeer
    const mistGrad = ctx.createLinearGradient(-115, 16, 125, -4);
    mistGrad.addColorStop(0, "rgba(186, 230, 253, 0)");
    mistGrad.addColorStop(0.35, "rgba(254, 240, 138, 0.36)");
    mistGrad.addColorStop(0.75, "rgba(125, 211, 252, 0.34)");
    mistGrad.addColorStop(1, "rgba(186, 230, 253, 0)");
    ctx.strokeStyle = mistGrad;
    ctx.lineWidth = 7;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(-110, 20);
    ctx.bezierCurveTo(-45, 29, 25, 6, 118, 12);
    ctx.stroke();

    // Soft glowing backdrop halo behind sleigh
    const sHalo = ctx.createRadialGradient(-42, -10, 10, -42, -10, 68);
    sHalo.addColorStop(0, "rgba(254, 243, 199, 0.55)");
    sHalo.addColorStop(1, "rgba(254, 243, 199, 0)");
    ctx.fillStyle = sHalo;
    ctx.beginPath();
    ctx.arc(-42, -10, 68, 0, Math.PI * 2);
    ctx.fill();

    // Helper: Graceful Leaping Stag Reindeer (anatomical silhouette + cream belly + antlers)
    const drawReindeer = (ox, oy, phase, isLead) => {
      ctx.save();
      const stride = Math.sin(t * 9.5 + phase);
      const bounce = Math.sin(t * 9.5 + phase - 0.4) * 3.2;
      ctx.translate(ox, oy + bounce);
      ctx.rotate(Math.sin(t * 9.5 + phase) * 0.04);

      const drawDeerLeg = (lx, ly, ang, kneeBend, isFore, isFar) => {
        ctx.save();
        ctx.translate(lx, ly);
        ctx.rotate(ang);
        ctx.fillStyle = isFar ? "#6b2e0a" : "#8f4010";
        ctx.strokeStyle = "#451a03";
        ctx.lineWidth = 0.75;
        ctx.beginPath();
        ctx.moveTo(-2.3, -1);
        ctx.quadraticCurveTo(-2.4, 5, -1.3, 10);
        ctx.lineTo(1.4, 10);
        ctx.quadraticCurveTo(2.1, 5, 2.2, -1);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        ctx.translate(0, 9.5);
        ctx.rotate(kneeBend);
        ctx.beginPath();
        ctx.moveTo(-1.2, 0);
        ctx.lineTo(1.2, 0);
        ctx.lineTo(0.9, 9.5);
        ctx.lineTo(-0.9, 9.5);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Dark hoof
        ctx.fillStyle = "#1c1917";
        ctx.beginPath();
        ctx.ellipse(isFore ? 0.8 : -0.5, 9.8, 1.8, 1.3, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      };

      // Far legs
      drawDeerLeg(-11, 4, 0.55 + stride * 0.45, -0.45, false, true);
      drawDeerLeg(10, 3, -0.6 - stride * 0.45, 0.55, true, true);

      // Fluffy cream tail puff
      ctx.fillStyle = "#fef3c7";
      ctx.beginPath();
      ctx.ellipse(-16, -2, 3.6, 2.2, -0.5, 0, Math.PI * 2);
      ctx.fill();

      // Continuous sculpted stag body + arched neck + refined head
      ctx.save();
      ctx.shadowColor = "rgba(120, 53, 15, 0.22)";
      ctx.shadowBlur = 6;
      const deerGrad = ctx.createLinearGradient(-15, -18, 22, 10);
      deerGrad.addColorStop(0, "#d97706");
      deerGrad.addColorStop(0.55, "#9a4510");
      deerGrad.addColorStop(1, "#6b2e0a");
      ctx.fillStyle = deerGrad;
      ctx.strokeStyle = "#451a03";
      ctx.lineWidth = 0.9;
      ctx.beginPath();
      ctx.moveTo(-15, -2); // tail base
      ctx.bezierCurveTo(-8, -7, 2, -5, 8, -7); // graceful curved back
      ctx.bezierCurveTo(13, -12, 16, -21, 20, -24); // slender arched neck
      ctx.bezierCurveTo(24, -26, 29, -23, 33, -19); // forehead & nose bridge
      ctx.bezierCurveTo(35, -17, 34, -14, 30, -14); // muzzle bottom
      ctx.bezierCurveTo(25, -14, 22, -16, 20, -13); // jaw & throat
      ctx.bezierCurveTo(19, -7, 17, 2, 11, 6); // proud chest
      ctx.bezierCurveTo(3, 8, -8, 7, -14, 4); // trim belly
      ctx.bezierCurveTo(-18, 2, -18, -1, -15, -2);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
      ctx.strokeStyle = "#451a03";
      ctx.lineWidth = 0.85;
      ctx.stroke();

      // Warm cream chest & belly highlight patch
      ctx.fillStyle = "#fde68a";
      ctx.beginPath();
      ctx.ellipse(2, 4.5, 8.5, 2.3, -0.05, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.ellipse(15.5, -5, 3.2, 5.5, 0.35, 0, Math.PI * 2);
      ctx.fill();

      // Festive Crimson Harness Collar & Gleaming Gold Jingle Bell
      ctx.strokeStyle = "#dc2626";
      ctx.lineWidth = 2.8;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(10.5, -8);
      ctx.quadraticCurveTo(15, -2, 16.5, 3.5);
      ctx.stroke();
      ctx.fillStyle = "#fef08a";
      ctx.strokeStyle = "#b45309";
      ctx.lineWidth = 0.6;
      ctx.beginPath();
      ctx.arc(17, 4.2, 2.3, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      // Sculpted Pointed Deer Ear
      ctx.fillStyle = "#9a4510";
      ctx.beginPath();
      ctx.moveTo(19, -23);
      ctx.quadraticCurveTo(15, -28, 13.5, -25);
      ctx.quadraticCurveTo(16, -21, 19, -21);
      ctx.closePath();
      ctx.fill();

      // Multi-Branching Golden Antlers
      const drawAntler = (dx, col) => {
        ctx.strokeStyle = col;
        ctx.lineWidth = 1.6;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(21 + dx, -23);
        ctx.quadraticCurveTo(19 + dx, -33, 12 + dx, -38); // main curved beam
        ctx.moveTo(19 + dx, -28);
        ctx.quadraticCurveTo(23 + dx, -33, 25 + dx, -34); // brow tine
        ctx.moveTo(16 + dx, -33);
        ctx.quadraticCurveTo(17 + dx, -39, 19 + dx, -40); // mid tine
        ctx.stroke();
      };
      drawAntler(2, "#b45309");
      drawAntler(0, "#fde047");

      // Expressive Doe Eye + White Catchlight
      ctx.fillStyle = "#1c1917";
      ctx.beginPath();
      ctx.arc(24.5, -20.5, 1.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(25, -21, 0.55, 0, Math.PI * 2);
      ctx.fill();

      // Rudolph Glowing Ruby Nose vs Ebony Nose
      if (isLead) {
        const pulse = 0.78 + Math.sin(t * 9) * 0.22;
        const rGlow = ctx.createRadialGradient(33.5, -16.5, 1, 33.5, -16.5, 11 * pulse);
        rGlow.addColorStop(0, "rgba(239, 68, 68, 0.85)");
        rGlow.addColorStop(1, "rgba(239, 68, 68, 0)");
        ctx.fillStyle = rGlow;
        ctx.beginPath();
        ctx.arc(33.5, -16.5, 11 * pulse, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#ef4444";
        ctx.beginPath();
        ctx.arc(33.5, -16.5, 2.8, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#fecaca";
        ctx.beginPath();
        ctx.arc(34.2, -17.3, 0.9, 0, Math.PI * 2);
        ctx.fill();
      } else {
        ctx.fillStyle = "#1c1917";
        ctx.beginPath();
        ctx.arc(33.2, -16.5, 1.7, 0, Math.PI * 2);
        ctx.fill();
      }

      // Near leaping legs
      drawDeerLeg(-12, 4, 0.55 - stride * 0.48, -0.4, false, false);
      drawDeerLeg(9, 4, -0.6 + stride * 0.48, 0.55, true, false);
      ctx.restore();
    };

    drawReindeer(36, 3, 1.1, false);
    drawReindeer(76, -3, 0, true);

    // 2. Twin Shimmering Golden Reins + Brass Jingle Bells
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    ctx.moveTo(-29, -15);
    ctx.quadraticCurveTo(10, -2, 46, -6);
    ctx.moveTo(-29, -15);
    ctx.quadraticCurveTo(22, -4, 86, -12);
    ctx.stroke();

    // 3. Baroque Sleigh & Jolly Storybook Santa (left assembly)
    ctx.save();
    ctx.translate(-52, 2);

    // Ornate Metallic Gold Sleigh Runners with Front Spiral Swirl
    ctx.strokeStyle = "#d97706";
    ctx.lineWidth = 3.4;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(-40, 22);
    ctx.lineTo(26, 22);
    ctx.bezierCurveTo(41, 22, 46, 10, 39, 5);
    ctx.bezierCurveTo(35, 2, 32, 6, 34, 9);
    ctx.stroke();

    // Highlight inner gleam along runner
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1.4;
    ctx.stroke();

    // Dual Curved Support Struts
    ctx.strokeStyle = "#e0c25c";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(-24, 22);
    ctx.quadraticCurveTo(-21, 16, -24, 12);
    ctx.moveTo(14, 22);
    ctx.quadraticCurveTo(17, 16, 13, 12);
    ctx.stroke();

    // Richly Filled Toy Sack & Stacked Wrapped Gifts (inside sleigh back)
    const sackGrad = ctx.createRadialGradient(-25, -20, 2, -25, -18, 16);
    sackGrad.addColorStop(0, "#15803d");
    sackGrad.addColorStop(1, "#064e3b");
    ctx.fillStyle = sackGrad;
    ctx.strokeStyle = "#022c22";
    ctx.lineWidth = 0.9;
    ctx.beginPath();
    ctx.ellipse(-25, -15, 11.5, 13, -0.15, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Stacked Festive Gift Boxes with Silk Bows
    const drawGiftBox = (gx, gy, w, h, rot, boxCol, ribCol) => {
      ctx.save();
      ctx.translate(gx, gy);
      ctx.rotate(rot);
      ctx.fillStyle = boxCol;
      ctx.strokeStyle = "rgba(0,0,0,0.22)";
      ctx.lineWidth = 0.7;
      ctx.fillRect(-w / 2, -h / 2, w, h);
      ctx.strokeRect(-w / 2, -h / 2, w, h);
      ctx.fillStyle = ribCol;
      ctx.fillRect(-w / 2, -1.2, w, 2.4);
      ctx.fillRect(-1.2, -h / 2, 2.4, h);
      // Bow loops on top
      ctx.beginPath();
      ctx.ellipse(-2.6, -h / 2 - 1.4, 2.5, 1.4, -0.4, 0, Math.PI * 2);
      ctx.ellipse(2.6, -h / 2 - 1.4, 2.5, 1.4, 0.4, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    };
    drawGiftBox(-21, -28, 11, 10, -0.22, "#0284c7", "#fef08a");
    drawGiftBox(-11, -24, 10, 10, 0.18, "#f59e0b", "#dc2626");

    // 4. Jolly Storybook Santa Claus (seated comfortably in front cockpit)
    ctx.save();
    ctx.translate(2, -10);

    // Santa's Far Arm holding Reins
    ctx.strokeStyle = "#b91c1c";
    ctx.lineWidth = 5.5;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(6, -6);
    ctx.quadraticCurveTo(15, -7, 21, -7);
    ctx.stroke();
    ctx.fillStyle = "#166534"; // cozy dark green mitten
    ctx.beginPath();
    ctx.arc(22, -7, 3.3, 0, Math.PI * 2);
    ctx.fill();

    // Plush Crimson Velvet Torso & Belly + Black Belt + Gold Buckle
    const coatGrad = ctx.createRadialGradient(-2, -6, 2, 0, -2, 16);
    coatGrad.addColorStop(0, "#ef4444");
    coatGrad.addColorStop(1, "#991b1b");
    ctx.fillStyle = coatGrad;
    ctx.beginPath();
    ctx.ellipse(-1, -1, 11.5, 12.5, 0, 0, Math.PI * 2);
    ctx.fill();

    // Black Belt & Gold Buckle
    ctx.fillStyle = "#1c1917";
    ctx.fillRect(-11, 2, 20, 3.6);
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.4;
    ctx.strokeRect(-1, 1.6, 5.2, 4.4);

    // Santa's Waving Arm (Cheerful friendly wave!)
    const waveAng = Math.sin(t * 10) * 0.25;
    ctx.save();
    ctx.translate(-8, -7);
    ctx.rotate(-0.55 + waveAng);
    ctx.strokeStyle = "#dc2626";
    ctx.lineWidth = 5.4;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.quadraticCurveTo(-5, -7, -6, -13);
    ctx.stroke();
    // Fluffy cuff + Mitten
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.ellipse(-6, -12, 3.6, 2.3, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#15803d";
    ctx.beginPath();
    ctx.arc(-6, -15.5, 3.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    // Warm Rosy Santa Head (with soft peach-rose gradient + rosy cheeks!)
    const faceGrad = ctx.createRadialGradient(2, -19, 1.5, 1, -18, 9.5);
    faceGrad.addColorStop(0, "#ffedd5");
    faceGrad.addColorStop(1, "#fdba74");
    ctx.fillStyle = faceGrad;
    ctx.strokeStyle = "#ea9e6c";
    ctx.lineWidth = 0.7;
    ctx.beginPath();
    ctx.arc(1, -18, 8.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Rosy Cheeks
    ctx.fillStyle = "rgba(244, 63, 94, 0.42)";
    ctx.beginPath();
    ctx.ellipse(-2.5, -16.5, 2.3, 1.5, 0, 0, Math.PI * 2);
    ctx.ellipse(5.5, -16.5, 2.3, 1.5, 0, 0, Math.PI * 2);
    ctx.fill();

    // Happy Twinkling Eyes + Tiny Specs + Eyebrows
    ctx.strokeStyle = "#7c2d12";
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    ctx.arc(-1, -19.2, 1.4, Math.PI * 1.1, Math.PI * 1.9);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(4.8, -19.2, 1.4, Math.PI * 1.1, Math.PI * 1.9);
    ctx.stroke();
    // Fluffy white eyebrows
    ctx.strokeStyle = "#ffffff";
    ctx.lineWidth = 2.1;
    ctx.beginPath();
    ctx.moveTo(-2.8, -21.5);
    ctx.lineTo(0.4, -21.8);
    ctx.moveTo(3.2, -21.8);
    ctx.lineTo(6.5, -21.4);
    ctx.stroke();

    // Pillowy Cloud-Lobe Beard (7 overlapping soft puffs, NO harsh semicircle!)
    ctx.fillStyle = "#ffffff";
    ctx.strokeStyle = "#cbd5e1";
    ctx.lineWidth = 0.65;
    const beardPuffs = [
      [-5.5, -13.5, 3.6],
      [-2.5, -10.5, 4.0],
      [1.5, -9.2, 4.4],
      [5.5, -10.8, 3.9],
      [7.8, -14.0, 3.4],
      [-0.5, -13.5, 3.5],
      [3.8, -13.5, 3.5],
    ];
    for (const [bx, by, br] of beardPuffs) {
      ctx.beginPath();
      ctx.arc(bx, by, br, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.ellipse(1.5, -12.5, 6.2, 4.2, 0, 0, Math.PI * 2);
    ctx.fill();

    // Curled Mustache Wings & Cute Button Nose
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.ellipse(-1.2, -15, 3.5, 1.7, -0.22, 0, Math.PI * 2);
    ctx.ellipse(4.8, -15, 3.5, 1.7, 0.22, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#fb7185";
    ctx.beginPath();
    ctx.arc(2.0, -17.2, 2.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#fff1f2";
    ctx.beginPath();
    ctx.arc(2.6, -17.8, 0.7, 0, Math.PI * 2);
    ctx.fill();

    // Swept Velvet Santa Hat + Fluffy Puff Trim + Bouncing Pom-Pom
    ctx.fillStyle = "#dc2626";
    ctx.strokeStyle = "#991b1b";
    ctx.lineWidth = 0.8;
    ctx.beginPath();
    ctx.moveTo(-7, -23);
    ctx.bezierCurveTo(-5, -35, 3, -39, 9, -32);
    ctx.bezierCurveTo(6, -30, 12, -28, 12.5, -26);
    ctx.lineTo(8, -23);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Cloud-puff fur hat trim
    ctx.fillStyle = "#ffffff";
    for (let hx = -6.5; hx <= 7.5; hx += 3.5) {
      ctx.beginPath();
      ctx.arc(hx, -23.5, 2.7, 0, Math.PI * 2);
      ctx.fill();
    }
    // Bouncing white pom-pom at hat tail
    const pomBob = Math.sin(t * 9) * 1.8;
    ctx.beginPath();
    ctx.arc(-11.5, -29 + pomBob, 3.4, 0, Math.PI * 2);
    ctx.fill();
    // Draw curved drooping tail toward pom-pom
    ctx.strokeStyle = "#dc2626";
    ctx.lineWidth = 4.6;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(-1, -33);
    ctx.quadraticCurveTo(-8, -35, -10.5, -29.5 + pomBob);
    ctx.stroke();

    ctx.restore(); // end Santa inside sleigh cockpit

    // 5. Ornate Baroque Sleigh Exterior Shell (Drawn in front of Santa's lower coat!)
    ctx.save();
    ctx.shadowColor = "rgba(153, 27, 27, 0.25)";
    ctx.shadowBlur = 7;
    const sleighGrad = ctx.createLinearGradient(-36, -18, 28, 16);
    sleighGrad.addColorStop(0, "#dc2626");
    sleighGrad.addColorStop(0.55, "#b91c1c");
    sleighGrad.addColorStop(1, "#7f1d1d");
    ctx.fillStyle = sleighGrad;
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 2.1;

    ctx.beginPath();
    ctx.moveTo(-36, -20); // high ornate backrest top curl
    ctx.quadraticCurveTo(-40, -10, -24, -4); // curved backrest waist
    ctx.quadraticCurveTo(-12, 1, 2, -2); // scooped arm cutaway
    ctx.quadraticCurveTo(16, -6, 25, -16); // rising prow
    ctx.bezierCurveTo(32, -20, 34, -12, 27, -6); // scrolled prow lip
    ctx.quadraticCurveTo(25, 10, 14, 14); // rounded front hull
    ctx.lineTo(-28, 14);
    ctx.quadraticCurveTo(-39, 10, -39, -6);
    ctx.quadraticCurveTo(-41, -18, -36, -20);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 2;
    ctx.stroke();

    // Gold decorative swirl scrollwork & star medallion on sleigh side panel
    ctx.strokeStyle = "rgba(254, 240, 138, 0.78)";
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    ctx.moveTo(-25, 6);
    ctx.bezierCurveTo(-12, 2, -2, 11, 14, 5);
    ctx.stroke();
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.arc(-5, 6, 1.8, 0, Math.PI * 2);
    ctx.fill();

    // Holly Leaf & Berries accent tucked on sleigh rim
    ctx.fillStyle = "#15803d";
    ctx.beginPath();
    ctx.ellipse(22, -11, 4, 2, -0.5, 0, Math.PI * 2);
    ctx.ellipse(25, -9, 3.6, 1.8, 0.4, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.arc(23.5, -9.5, 1.4, 0, Math.PI * 2);
    ctx.arc(25.2, -10.8, 1.3, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore(); // end sleigh assembly
    ctx.restore(); // end main Santa Sleigh coordinate system
  };

  // --- Jeweled Imperial Emerald-Gold Serpent (Zodiac Snake) ---
  const drawSnake = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);
    const bodyGrad = ctx.createLinearGradient(-44, -15, 36, 15);
    bodyGrad.addColorStop(0, "#b45309");
    bodyGrad.addColorStop(0.5, gold1);
    bodyGrad.addColorStop(1, "#fef08a");

    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    for (let i = -40; i <= 26; i += 2) {
      const ratio = (i + 40) / 66;
      const rad = 2.5 + Math.sin(ratio * Math.PI) * 6.5;
      const yy = Math.sin(i * 0.14 - t * 7.5) * 11;
      ctx.fillStyle = i % 6 === 0 ? "#0f766e" : bodyGrad;
      ctx.beginPath();
      ctx.arc(i, yy, rad, 0, Math.PI * 2);
      ctx.fill();
    }

    const hy = Math.sin(30 * 0.14 - t * 7.5) * 11;
    ctx.fillStyle = gold1;
    ctx.strokeStyle = "#92400e";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.ellipse(32, hy, 11.5, 7.5, -0.1, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    // Lotus gold crown crest & glowing emerald eye
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.moveTo(28, hy - 6);
    ctx.lineTo(31, hy - 13);
    ctx.lineTo(35, hy - 6);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#06b6d4";
    ctx.beginPath();
    ctx.arc(35.5, hy - 2, 2.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(36.2, hy - 2.6, 0.8, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  };

  // --- Festive Tết Southern Lion Dance & Lucky Gold Ingot (Spring Act 2) ---
  const drawLionDance = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);

    const bounce = Math.abs(Math.sin(t * 6.5)) * -10;
    const headTilt = Math.sin(t * 5.2) * 0.08;
    const jawOpen = (Math.sin(t * 7.5) * 0.5 + 0.5) * 6;
    ctx.translate(0, bounce);

    // Warm auspicious lantern radiance behind Lion Dance
    const glow = ctx.createRadialGradient(-4, -4, 8, -4, -4, 72);
    glow.addColorStop(0, "rgba(254, 240, 138, 0.72)");
    glow.addColorStop(0.55, "rgba(239, 68, 68, 0.16)");
    glow.addColorStop(1, "rgba(239, 68, 68, 0)");
    ctx.fillStyle = glow;
    ctx.beginPath();
    ctx.arc(-4, -4, 72, 0, Math.PI * 2);
    ctx.fill();

    // 1. Dancing Acrobat Legs & Embroidered Slippers (rear + front dancer)
    const drawDancerLeg = (lx, ly, phase, col) => {
      const kick = Math.sin(t * 10 + phase) * 0.42;
      ctx.save();
      ctx.translate(lx, ly);
      ctx.rotate(kick);
      ctx.strokeStyle = col;
      ctx.lineWidth = 6.5;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.quadraticCurveTo(3, 8, -2, 16);
      ctx.stroke();
      // White fluffy trouser cuff
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.ellipse(-2, 16, 4.2, 2.3, 0, 0, Math.PI * 2);
      ctx.fill();
      // Gold-tipped embroidered slipper
      ctx.fillStyle = "#f59e0b";
      ctx.beginPath();
      ctx.ellipse(0, 19.5, 5.2, 2.6, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    };
    drawDancerLeg(-38, 12, 0.8, "#991b1b");
    drawDancerLeg(-28, 13, 2.4, "#dc2626");
    drawDancerLeg(-2, 14, 1.4, "#b91c1c");
    drawDancerLeg(10, 14, 3.1, "#ef4444");

    // 2. Sculpted Flowing Crimson Silk Body Cape with Golden Dragon-Scale Embroidery
    const waveTail = Math.sin(t * 8) * 6;
    ctx.save();
    ctx.shadowColor = "rgba(185, 28, 28, 0.25)";
    ctx.shadowBlur = 8;
    const capeGrad = ctx.createLinearGradient(-56, -12, 8, 18);
    capeGrad.addColorStop(0, "#991b1b");
    capeGrad.addColorStop(0.5, "#dc2626");
    capeGrad.addColorStop(1, "#ef4444");
    ctx.fillStyle = capeGrad;
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(10, -14);
    ctx.bezierCurveTo(-12, -20, -34, -14, -56, -4 + waveTail * 0.6);
    ctx.quadraticCurveTo(-64, 4 + waveTail, -54, 15 + waveTail * 0.5);
    ctx.bezierCurveTo(-36, 17, -14, 18, 10, 14);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    ctx.restore();

    // Embroidered golden dorsal fin & shimmering scale scallops on silk cape
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.3;
    for (let sx = -42; sx <= -10; sx += 10) {
      ctx.beginPath();
      ctx.arc(sx, 2 + Math.sin(sx * 0.2) * 2, 5, Math.PI * 0.15, Math.PI * 0.85);
      ctx.stroke();
    }
    // Fluffy white wool hem fringe along tail & back
    ctx.fillStyle = "#ffffff";
    for (let fx = -52; fx <= -12; fx += 8) {
      ctx.beginPath();
      ctx.arc(fx, 14 + (fx === -52 ? waveTail * 0.4 : 0), 3.6, 0, Math.PI * 2);
      ctx.fill();
    }
    // Fluffy upturned lion tail tuft
    ctx.fillStyle = "#fde047";
    ctx.beginPath();
    ctx.arc(-58, -5 + waveTail * 0.7, 5.5, 0, Math.PI * 2);
    ctx.fill();

    // 3. Detailed Ornate Lacquered Southern Tết Lion Head (Đầu Lân facing right)
    ctx.save();
    ctx.translate(18, -4);
    ctx.rotate(headTilt);

    // Lower Animated Hinged Chin/Jaw + Silver Beard (inside face stack)
    ctx.save();
    ctx.translate(0, jawOpen);
    // Flowing silvery lion beard wisps
    ctx.fillStyle = "#ffffff";
    ctx.strokeStyle = "#e2e8f0";
    ctx.lineWidth = 0.7;
    for (let b = -8; b <= 14; b += 5.5) {
      ctx.beginPath();
      ctx.ellipse(b, 17, 4, 6.5, b * 0.03, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }
    // Red open mouth interior & pearl bottom teeth row
    ctx.fillStyle = "#7f1d1d";
    ctx.beginPath();
    ctx.ellipse(7, 8, 13, 6.5, 0, 0, Math.PI);
    ctx.fill();
    ctx.fillStyle = "#fef9c3";
    for (let tx = -2; tx <= 15; tx += 4.2) {
      ctx.beginPath();
      ctx.arc(tx, 11, 2.1, 0, Math.PI * 2);
      ctx.fill();
    }
    // Chin rim
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(6, 7, 13, 0.15, Math.PI - 0.15);
    ctx.stroke();
    ctx.restore();

    // Lush Back Lion Collar Mane (Ivory-Gold Wool Puffs)
    const ruffPuffs = [
      [-16, -12, 6.2],
      [-19, -2, 6.5],
      [-16, 8, 6.0],
      [-10, -19, 6.0],
      [0, -22, 6.2],
      [10, -19, 5.8],
    ];
    for (const [px, py, pr] of ruffPuffs) {
      ctx.fillStyle = "#ffffff";
      ctx.strokeStyle = "#fcd34d";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(px, py, pr, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }

    // Lacquered Crimson & Gold Cranial Dome
    const headGrad = ctx.createRadialGradient(8, -10, 3, 4, -2, 24);
    headGrad.addColorStop(0, "#ef4444");
    headGrad.addColorStop(0.6, "#dc2626");
    headGrad.addColorStop(1, "#991b1b");
    ctx.fillStyle = headGrad;
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-12, -8);
    ctx.bezierCurveTo(-10, -24, 10, -26, 20, -12);
    ctx.bezierCurveTo(27, -2, 25, 10, 16, 10);
    ctx.quadraticCurveTo(4, 13, -10, 8);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Sculpted Curved Golden Unicorn Horn atop Forehead
    const hornGrad = ctx.createLinearGradient(8, -22, 16, -34);
    hornGrad.addColorStop(0, "#b45309");
    hornGrad.addColorStop(0.5, "#fef08a");
    hornGrad.addColorStop(1, "#f59e0b");
    ctx.fillStyle = hornGrad;
    ctx.beginPath();
    ctx.moveTo(6, -19);
    ctx.quadraticCurveTo(10, -33, 18, -33);
    ctx.quadraticCurveTo(14, -23, 13, -17);
    ctx.closePath();
    ctx.fill();

    // Glowing Central Forehead Phoenix Mirror (Bát Quái Gold Mirror)
    ctx.fillStyle = "#fef9c3";
    ctx.strokeStyle = "#f59e0b";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.arc(14, -14, 4.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Fluffy Pink-Gold Bouncing Pom-Pom Ear
    const earBob = Math.sin(t * 11) * 2;
    ctx.fillStyle = "#f43f5e";
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    ctx.ellipse(-6, -16 + earBob, 5.5, 7, -0.35, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(-7, -18 + earBob, 2.5, 0, Math.PI * 2);
    ctx.fill();

    // Fluffy White Eyelash-Arch Eyebrows & Expressive Giant Eye
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.ellipse(9, -11, 8.5, 3.2, -0.15, 0, Math.PI * 2);
    ctx.fill();

    // Giant Gleaming Lion Eye
    ctx.fillStyle = "#ffffff";
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.ellipse(12, -3, 6.8, 5.6, -0.1, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#1c1917";
    ctx.beginPath();
    ctx.arc(13.8, -3, 3.6, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(15, -4.4, 1.35, 0, Math.PI * 2);
    ctx.fill();

    // Cute Rounded Turquoise/Gold Snout Bulb
    ctx.fillStyle = "#10b981";
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.ellipse(22.5, 2, 4.6, 4.2, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Golden Cheek Pom-Pom & Upper Pearl Teeth Trim
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.arc(-1, 5, 4.5, 0, Math.PI * 2);
    ctx.fill();

    // Suspended Lucky Golden Ingot / Tết Coin Orb in Front
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.moveTo(26, -2);
    ctx.quadraticCurveTo(34, 4, 34, 14);
    ctx.stroke();
    ctx.fillStyle = "#facc15";
    ctx.strokeStyle = "#b45309";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.arc(34, 17, 6.2, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#991b1b";
    ctx.fillRect(32, 15, 4, 4); // traditional square coin center hole

    ctx.restore(); // end Lion Head
    ctx.restore();
  };

  // --- Festive New Year Countdown Gala: Golden Skyrocket & Firework Blooms (New Year Act 2) ---
  const drawNewYearGala = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);
    ctx.translate(0, Math.sin(t * 4.5) * 6);

    // Radiant Starburst Aura Halo
    const aura = ctx.createRadialGradient(0, -4, 8, 0, -4, 72);
    aura.addColorStop(0, "rgba(254, 240, 138, 0.78)");
    aura.addColorStop(0.5, "rgba(56, 189, 248, 0.24)");
    aura.addColorStop(1, "rgba(254, 240, 138, 0)");
    ctx.fillStyle = aura;
    ctx.beginPath();
    ctx.arc(0, -4, 72, 0, Math.PI * 2);
    ctx.fill();

    // Animated Chrysanthemum Firework Bursts flanking centerpiece
    const drawBurst = (bx, by, rMax, phaseOffset, pal) => {
      const prog = ((t * 0.75 + phaseOffset) % 1);
      const r = 6 + prog * rMax;
      const alpha = 1 - Math.pow(prog, 1.8);
      ctx.save();
      ctx.translate(bx, by);
      ctx.globalAlpha = Math.max(0.15, alpha);
      for (let i = 0; i < 12; i += 1) {
        const ang = (Math.PI * 2 * i) / 12 + phaseOffset;
        const innerR = r * 0.45;
        ctx.strokeStyle = pal[i % pal.length];
        ctx.lineWidth = 1.6;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(Math.cos(ang) * innerR, Math.sin(ang) * innerR);
        ctx.lineTo(Math.cos(ang) * r, Math.sin(ang) * r);
        ctx.stroke();
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(Math.cos(ang) * r, Math.sin(ang) * r, 1.6, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    };
    drawBurst(-34, -22, 26, 0.1, ["#fbbf24", "#f43f5e", "#38bdf8"]);
    drawBurst(36, -18, 22, 0.55, ["#38bdf8", "#fef08a", "#fb923c"]);

    // Tilted Festive New Year Rocket & Crossed Sparkler Ring
    ctx.save();
    ctx.rotate(0.42);
    // Fiery sparkler exhaust tail
    const flameGrad = ctx.createLinearGradient(-4, 18, -4, 48);
    flameGrad.addColorStop(0, "#fef08a");
    flameGrad.addColorStop(0.5, "#f97316");
    flameGrad.addColorStop(1, "rgba(239, 68, 68, 0)");
    ctx.fillStyle = flameGrad;
    ctx.beginPath();
    ctx.moveTo(-7, 18);
    ctx.lineTo(7, 18);
    ctx.lineTo(0, 44 + Math.sin(t * 20) * 5);
    ctx.closePath();
    ctx.fill();

    // Rocket cylindrical gold-crimson stripes
    const rGrad = ctx.createLinearGradient(-10, -18, 10, 18);
    rGrad.addColorStop(0, "#dc2626");
    rGrad.addColorStop(0.5, "#f59e0b");
    rGrad.addColorStop(1, "#991b1b");
    ctx.fillStyle = rGrad;
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1.5;
    ctx.fillRect(-10, -18, 20, 34);
    ctx.strokeRect(-10, -18, 20, 34);

    // Diagonal gold celebratory bands
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.moveTo(-10, 4);
    ctx.lineTo(10, -8);
    ctx.lineTo(10, -2);
    ctx.lineTo(-10, 10);
    ctx.closePath();
    ctx.fill();

    // Side stabilizing fins
    ctx.fillStyle = "#0284c7";
    ctx.beginPath();
    ctx.moveTo(-10, 6);
    ctx.lineTo(-19, 18);
    ctx.lineTo(-10, 16);
    ctx.moveTo(10, 6);
    ctx.lineTo(19, 18);
    ctx.lineTo(10, 16);
    ctx.fill();

    // Pointed Golden Nose Cone
    ctx.fillStyle = "#fde047";
    ctx.strokeStyle = "#b45309";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.moveTo(-13, -18);
    ctx.lineTo(13, -18);
    ctx.lineTo(0, -38);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Sparkling 4-point Star Crest on Rocket Center
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(0, -6, 3.6, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    ctx.restore();
  };

  // --- Tropical Ocean Hot-Air Balloon, Seagulls & Summer Sun (Summer Act 2) ---
  const drawSummerBalloon = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);

    const bob = Math.sin(t * 3.4) * 7.5;
    const sway = Math.sin(t * 2.2) * 0.045;
    ctx.translate(0, bob);

    // 1. Warm Radiant Sunlight Halo
    const sunGlow = ctx.createRadialGradient(-8, -22, 6, 0, -14, 72);
    sunGlow.addColorStop(0, "rgba(254, 240, 138, 0.78)");
    sunGlow.addColorStop(0.55, "rgba(56, 189, 248, 0.24)");
    sunGlow.addColorStop(1, "rgba(56, 189, 248, 0)");
    ctx.fillStyle = sunGlow;
    ctx.beginPath();
    ctx.arc(0, -14, 72, 0, Math.PI * 2);
    ctx.fill();

    // Soft Ivory Summer Cumulus Cloud Puff beneath basket
    const drawCloud = (cx, cy, cs) => {
      ctx.save();
      ctx.translate(cx, cy);
      ctx.scale(cs, cs);
      ctx.fillStyle = "rgba(255, 255, 255, 0.92)";
      ctx.strokeStyle = "rgba(186, 230, 253, 0.85)";
      ctx.lineWidth = 1;
      const blobs = [
        [-12, 2, 7.5],
        [-4, -3, 9.5],
        [6, -1, 8.5],
        [14, 3, 6.5],
      ];
      ctx.beginPath();
      for (const [bx, by, br] of blobs) {
        ctx.moveTo(bx + br, by);
        ctx.arc(bx, by, br, 0, Math.PI * 2);
      }
      ctx.fill();
      ctx.restore();
    };
    drawCloud(-44, 24, 0.85);
    drawCloud(46, 18, 0.7);

    // 2. Sculpted Teardrop Hot-Air Balloon Assembly
    ctx.save();
    ctx.rotate(sway);

    // Subtle teardrop balloon silhouette path
    const balloonOutline = () => {
      ctx.beginPath();
      ctx.moveTo(0, -49);
      ctx.bezierCurveTo(28, -49, 34, -22, 26, -4);
      ctx.bezierCurveTo(21, 7, 13, 14, 10, 18);
      ctx.lineTo(-10, 18);
      ctx.bezierCurveTo(-13, 14, -21, 7, -26, -4);
      ctx.bezierCurveTo(-34, -22, -28, -49, 0, -49);
      ctx.closePath();
    };

    ctx.save();
    ctx.shadowColor = "rgba(2, 132, 199, 0.25)";
    ctx.shadowBlur = 9;
    balloonOutline();
    const skyGrad = ctx.createLinearGradient(-28, -48, 28, 18);
    skyGrad.addColorStop(0, "#0ea5e9");
    skyGrad.addColorStop(0.5, "#0284c7");
    skyGrad.addColorStop(1, "#0369a1");
    ctx.fillStyle = skyGrad;
    ctx.fill();
    ctx.restore();

    // Clip vertical sun-and-ocean striped gores inside teardrop balloon
    ctx.save();
    balloonOutline();
    ctx.clip();

    // Gold center-left gore
    ctx.fillStyle = "#fbbf24";
    ctx.beginPath();
    ctx.moveTo(-2, -52);
    ctx.bezierCurveTo(-18, -32, -19, 0, -7, 20);
    ctx.lineTo(0, 20);
    ctx.bezierCurveTo(-6, -2, -5, -32, 0, -52);
    ctx.fill();

    // Turquoise vibrant right gore
    ctx.fillStyle = "#06b6d4";
    ctx.beginPath();
    ctx.moveTo(2, -52);
    ctx.bezierCurveTo(18, -32, 19, 0, 7, 20);
    ctx.lineTo(13, 20);
    ctx.bezierCurveTo(28, -4, 29, -32, 8, -52);
    ctx.fill();

    // Ivory sunlit center panel
    ctx.fillStyle = "#fffbeb";
    ctx.beginPath();
    ctx.moveTo(0, -52);
    ctx.bezierCurveTo(-7, -30, -7, 0, -3, 20);
    ctx.lineTo(4, 20);
    ctx.bezierCurveTo(8, 0, 8, -30, 0, -52);
    ctx.fill();

    // Warm Coral accent upper band
    ctx.fillStyle = "rgba(249, 115, 22, 0.85)";
    ctx.beginPath();
    ctx.ellipse(0, -18, 34, 4.5, 0, 0, Math.PI * 2);
    ctx.fill();

    // Celebratory Bunting Flag Garland curving across balloon middle
    const flagCols = ["#fde047", "#ffffff", "#f97316", "#22d3ee", "#fde047"];
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(-28, -10);
    ctx.quadraticCurveTo(0, 0, 28, -10);
    ctx.stroke();
    for (let fi = -2; fi <= 2; fi += 1) {
      const fx = fi * 10;
      const fy = -5.5 - Math.abs(fi) * 1.4;
      ctx.fillStyle = flagCols[fi + 2];
      ctx.beginPath();
      ctx.moveTo(fx - 3.5, fy);
      ctx.lineTo(fx + 3.5, fy);
      ctx.lineTo(fx, fy + 6.2);
      ctx.closePath();
      ctx.fill();
    }

    ctx.restore(); // remove balloon clip

    // Crisp gold crown finial & outline rim
    balloonOutline();
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.6;
    ctx.stroke();
    ctx.fillStyle = "#f59e0b";
    ctx.beginPath();
    ctx.arc(0, -50, 3.2, 0, Math.PI * 2);
    ctx.fill();

    // Glowing Burner Flame under envelope throat
    const flamePulse = 0.8 + Math.sin(t * 14) * 0.2;
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.ellipse(0, 21, 3.2 * flamePulse, 4.5 * flamePulse, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#f97316";
    ctx.beginPath();
    ctx.ellipse(0, 22, 1.8 * flamePulse, 3 * flamePulse, 0, 0, Math.PI * 2);
    ctx.fill();

    // Suspension Ropes to Wicker Gondola Basket
    ctx.strokeStyle = "#d97706";
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    ctx.moveTo(-9, 18);
    ctx.lineTo(-7, 29);
    ctx.moveTo(9, 18);
    ctx.lineTo(7, 29);
    ctx.stroke();

    // Cheerful Little Summer Traveler with Sunglasses + Flag inside Basket!
    ctx.fillStyle = "#ffe0c4";
    ctx.beginPath();
    ctx.arc(-1, 26, 4.2, 0, Math.PI * 2);
    ctx.fill();
    // Cool Summer Sunglasses
    ctx.fillStyle = "#0f172a";
    ctx.fillRect(-4, 24.5, 3, 1.8);
    ctx.fillRect(0.2, 24.5, 3, 1.8);
    // Waving Turquoise Travel Flag
    ctx.strokeStyle = "#b45309";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(7, 29);
    ctx.lineTo(13, 18);
    ctx.stroke();
    ctx.fillStyle = "#06b6d4";
    ctx.beginPath();
    ctx.moveTo(13, 18);
    ctx.lineTo(22, 20.5 + Math.sin(t * 10) * 1.4);
    ctx.lineTo(12, 23);
    ctx.closePath();
    ctx.fill();

    // Woven Honey-Amber Wicker Gondola Basket + Sandbags
    const bGrad = ctx.createLinearGradient(-10, 28, 10, 41);
    bGrad.addColorStop(0, "#d97706");
    bGrad.addColorStop(1, "#78350f");
    ctx.fillStyle = bGrad;
    ctx.strokeStyle = "#fde68a";
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.roundRect ? ctx.roundRect(-10, 28, 20, 12, 3) : ctx.rect(-10, 28, 20, 12);
    ctx.fill();
    ctx.stroke();
    // Crosshatch wicker weave line
    ctx.strokeStyle = "rgba(254, 243, 199, 0.5)";
    ctx.lineWidth = 0.8;
    ctx.beginPath();
    ctx.moveTo(-9, 34);
    ctx.lineTo(9, 34);
    ctx.stroke();
    // Side ballast sandbags
    ctx.fillStyle = "#f59e0b";
    ctx.beginPath();
    ctx.arc(-10.5, 33, 2.4, 0, Math.PI * 2);
    ctx.arc(10.5, 33, 2.4, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore(); // end balloon sway

    // 3. Two Graceful White Ocean Seagulls Flanking Balloon
    const drawSeagull = (gx, gy, gScale, ph) => {
      const wingY = Math.sin(t * 7.5 + ph) * 5;
      ctx.save();
      ctx.translate(gx, gy + Math.sin(t * 4 + ph) * 2.5);
      ctx.scale(gScale, gScale);
      ctx.strokeStyle = "#0284c7";
      ctx.fillStyle = "#ffffff";
      ctx.lineWidth = 1.4;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(-12, -4 + wingY);
      ctx.quadraticCurveTo(-5, -9, 0, -2);
      ctx.quadraticCurveTo(6, -10, 13, -5 + wingY);
      ctx.stroke();
      ctx.restore();
    };
    drawSeagull(42, -28, 1.05, 0.2);
    drawSeagull(-40, -16, 0.82, 1.6);

    ctx.restore();
  };

  // --- Mid-Autumn Moon Festival Koi Carp & Vietnamese Red-Gold Star Lantern (Autumn Act 2) ---
  const drawLanternCarp = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);

    const floatY = Math.sin(t * 3.8) * 6;
    const tailWag = Math.sin(t * 7.2) * 5;
    ctx.translate(0, floatY);

    // 1. Luminous Harvest Full Moon Halo & Silk Mid-Autumn Cloud Ribbons
    const moonGrad = ctx.createRadialGradient(8, -14, 10, 8, -14, 58);
    moonGrad.addColorStop(0, "rgba(254, 249, 195, 0.92)");
    moonGrad.addColorStop(0.55, "rgba(253, 224, 71, 0.36)");
    moonGrad.addColorStop(1, "rgba(253, 224, 71, 0)");
    ctx.fillStyle = moonGrad;
    ctx.beginPath();
    ctx.arc(8, -14, 58, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "rgba(254, 240, 138, 0.55)";
    ctx.strokeStyle = "rgba(245, 158, 11, 0.45)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.arc(8, -18, 28, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Flowing ivory moon cloud curl
    ctx.fillStyle = "rgba(255, 255, 255, 0.85)";
    ctx.beginPath();
    ctx.ellipse(-28, -28, 14, 5, 0, 0, Math.PI * 2);
    ctx.ellipse(-22, -32, 8, 4.5, 0, 0, Math.PI * 2);
    ctx.fill();

    // 2. Flowing Double-Lobed Silk Veil Tailfin & Fins of Koi Carp
    const koiGroup = () => {
      // Top & Bottom Flowing Veil Tail Fins
      const tailGrad = ctx.createLinearGradient(-18, 0, -64, 0);
      tailGrad.addColorStop(0, "#f97316");
      tailGrad.addColorStop(0.6, "#fbbf24");
      tailGrad.addColorStop(1, "rgba(254, 249, 195, 0.88)");
      ctx.fillStyle = tailGrad;
      ctx.strokeStyle = "#fde68a";
      ctx.lineWidth = 0.8;

      // Upper tail veil ribbon
      ctx.beginPath();
      ctx.moveTo(-22, -2);
      ctx.bezierCurveTo(-36, -18, -50, -24 + tailWag, -64, -14 + tailWag);
      ctx.bezierCurveTo(-52, -6 + tailWag * 0.6, -40, 0, -22, 2);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Lower tail veil ribbon
      ctx.beginPath();
      ctx.moveTo(-22, 2);
      ctx.bezierCurveTo(-36, 18, -50, 24 + tailWag, -62, 15 + tailWag);
      ctx.bezierCurveTo(-50, 7 + tailWag * 0.6, -38, 1, -22, 0);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Translucent Flowing Dorsal Crest Fin
      ctx.fillStyle = "rgba(253, 224, 71, 0.72)";
      ctx.beginPath();
      ctx.moveTo(-14, -12);
      ctx.bezierCurveTo(-8, -26, 8, -26, 14, -11);
      ctx.quadraticCurveTo(0, -14, -14, -12);
      ctx.closePath();
      ctx.fill();

      // Continuous Sculpted Koi Body
      ctx.save();
      ctx.shadowColor = "rgba(180, 83, 9, 0.25)";
      ctx.shadowBlur = 7;
      const koiGrad = ctx.createLinearGradient(0, -18, 0, 16);
      koiGrad.addColorStop(0, "#dc2626");
      koiGrad.addColorStop(0.45, "#f59e0b");
      koiGrad.addColorStop(0.82, "#fde68a");
      koiGrad.addColorStop(1, "#fffbeb");
      ctx.fillStyle = koiGrad;
      ctx.strokeStyle = "#b45309";
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      ctx.moveTo(-24, -1); // tail peduncle
      ctx.bezierCurveTo(-16, -15, 6, -18, 22, -10); // arched golden back
      ctx.bezierCurveTo(32, -5, 34, 4, 24, 9); // rounded carp nose & cheek
      ctx.bezierCurveTo(10, 16, -12, 14, -24, 3); // pearlescent belly curve
      ctx.closePath();
      ctx.fill();
      ctx.restore();
      ctx.strokeStyle = "#b45309";
      ctx.lineWidth = 1;
      ctx.stroke();

      // Intricate Golden Scale Filigree Rows
      ctx.strokeStyle = "rgba(255, 255, 255, 0.65)";
      ctx.lineWidth = 0.9;
      for (let row = -1; row <= 1; row += 1) {
        for (let sx = -12; sx <= 10; sx += 7) {
          ctx.beginPath();
          ctx.arc(sx + Math.abs(row) * 2.5, row * 4.8, 3.6, -0.9, 0.9);
          ctx.stroke();
        }
      }

      // Flowing Pectoral Ribbon Fin
      ctx.fillStyle = "rgba(254, 243, 199, 0.82)";
      ctx.strokeStyle = "#f59e0b";
      ctx.beginPath();
      ctx.moveTo(8, 5);
      ctx.bezierCurveTo(0, 16, -12, 22, -14, 15);
      ctx.bezierCurveTo(-6, 10, 2, 7, 8, 5);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Delicate Curved Golden Koi Barbels & Glossy Eye
      ctx.strokeStyle = "#fde047";
      ctx.lineWidth = 1.15;
      ctx.beginPath();
      ctx.moveTo(30, 2);
      ctx.quadraticCurveTo(38, 6, 40, 2);
      ctx.moveTo(29, 5);
      ctx.quadraticCurveTo(35, 11, 38, 9);
      ctx.stroke();

      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(21, -4, 3.1, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#1c1917";
      ctx.beginPath();
      ctx.arc(22, -4, 1.9, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(22.7, -4.6, 0.7, 0, Math.PI * 2);
      ctx.fill();
    };
    ctx.save();
    ctx.translate(-8, 6);
    koiGroup();
    ctx.restore();

    // 3. Vietnamese Red-Gold 5-Point Star Lantern (Đèn Ông Sao) floating aloft on ribbon!
    ctx.save();
    const lanternSway = Math.sin(t * 4.8) * 0.08;
    ctx.translate(40, -18);
    ctx.rotate(lanternSway);

    // Golden silk lantern handle & ribbon
    ctx.strokeStyle = "#d97706";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.moveTo(-18, 22);
    ctx.quadraticCurveTo(-8, 12, 0, 14);
    ctx.stroke();

    // Bamboo-gold circular ring framing the 5-point star
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.arc(0, 0, 16, 0, Math.PI * 2);
    ctx.stroke();

    // Radiant crimson-cellophane 5-point Star
    const starGrad = ctx.createRadialGradient(0, 0, 2, 0, 0, 17);
    starGrad.addColorStop(0, "#fef08a");
    starGrad.addColorStop(0.5, "#ef4444");
    starGrad.addColorStop(1, "#991b1b");
    ctx.fillStyle = starGrad;
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    for (let s = 0; s < 10; s += 1) {
      const ang = -Math.PI / 2 + (Math.PI / 5) * s;
      const rad = s % 2 === 0 ? 17 : 7;
      const px = Math.cos(ang) * rad;
      const py = Math.sin(ang) * rad;
      if (s === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Hanging crimson silk tassel below star lantern
    ctx.strokeStyle = "#dc2626";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(0, 16);
    ctx.lineTo(-2, 27);
    ctx.moveTo(2, 16);
    ctx.lineTo(3, 27);
    ctx.stroke();
    ctx.restore();

    ctx.restore();
  };

  // --- BCTN 2025 Luxury 3D Armillary Astrolabe & Shield Crest (Standard Theme Act 2) ---
  const drawConstellationStar = (t, scale) => {
    ctx.save();
    ctx.scale(scale, scale);
    ctx.translate(0, Math.sin(t * 3.8) * 6);

    // Sapphire & Imperial Gold Halo
    const aura = ctx.createRadialGradient(0, 0, 6, 0, 0, 62);
    aura.addColorStop(0, "rgba(224, 194, 92, 0.55)");
    aura.addColorStop(0.55, "rgba(20, 97, 135, 0.25)");
    aura.addColorStop(1, "rgba(20, 97, 135, 0)");
    ctx.fillStyle = aura;
    ctx.beginPath();
    ctx.arc(0, 0, 62, 0, Math.PI * 2);
    ctx.fill();

    // Counter-rotating 3D-tilted Golden Astrolabe Elliptical Orbits
    const drawOrbit = (rotTilt, col, rx, ry, orbPhase) => {
      ctx.save();
      ctx.rotate(rotTilt + t * 0.28);
      ctx.strokeStyle = col;
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.ellipse(0, 0, rx, ry, 0, 0, Math.PI * 2);
      ctx.stroke();
      const ang = t * 2.1 + orbPhase;
      const ox = Math.cos(ang) * rx;
      const oy = Math.sin(ang) * ry;
      ctx.fillStyle = "#fef08a";
      ctx.beginPath();
      ctx.arc(ox, oy, 3, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    };
    drawOrbit(0.48, "rgba(224, 194, 92, 0.85)", 46, 17, 0);
    drawOrbit(-0.52, "rgba(14, 165, 233, 0.78)", 44, 16, 2.2);

    // Faceted Sapphire Glass Hexagon Medallion Core
    const hexPath = (r) => {
      ctx.beginPath();
      for (let i = 0; i < 6; i += 1) {
        const a = -Math.PI / 2 + (Math.PI / 3) * i;
        const px = Math.cos(a) * r;
        const py = Math.sin(a) * r;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.closePath();
    };
    const coreGrad = ctx.createLinearGradient(-22, -24, 22, 24);
    coreGrad.addColorStop(0, "#0ea5e9");
    coreGrad.addColorStop(0.5, "#146187");
    coreGrad.addColorStop(1, "#082f49");
    hexPath(26);
    ctx.fillStyle = coreGrad;
    ctx.fill();
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 2.2;
    ctx.stroke();

    // Inner Beveled Gold Hex Frame + Embossed Laurel Arcs + Radiant Star Crest
    hexPath(21);
    ctx.strokeStyle = "rgba(254, 240, 138, 0.72)";
    ctx.lineWidth = 0.9;
    ctx.stroke();

    ctx.font = "800 14px 'Plus Jakarta Sans', Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillStyle = "#fef08a";
    ctx.fillText("BL", 0, 1);

    ctx.restore();
  };

  const drawMedallionCrest = (code, t, scale) => {
    if (code === "horse") return drawHorse(t, scale);
    if (code === "santa") return drawSantaSleigh(t, scale);
    if (code === "snake") return drawSnake(t, scale);
    if (code === "lion_dance") return drawLionDance(t, scale);
    if (code === "summer_balloon") return drawSummerBalloon(t, scale);
    if (code === "lantern_carp") return drawLanternCarp(t, scale);
    if (code === "newyear_gala") return drawNewYearGala(t, scale);
    if (code === "constellation_star") return drawConstellationStar(t, scale);

    // Other 10 Zodiac Animals on Embossed Imperial Sapphire & Gold Coin Medallion
    const icons = {
      goat: "🐐", dragon: "🐉", cat: "🐈", tiger: "🐅", ox: "🐂",
      rat: "🐭", monkey: "🐒", rooster: "🐓", dog: "🐕", pig: "🐖",
    };
    ctx.save();
    ctx.scale(scale, scale);
    ctx.translate(0, Math.sin(t * 4.5) * 6);

    const halo = ctx.createRadialGradient(0, 0, 10, 0, 0, 50);
    halo.addColorStop(0, "rgba(254, 240, 138, 0.6)");
    halo.addColorStop(1, "rgba(254, 240, 138, 0)");
    ctx.fillStyle = halo;
    ctx.beginPath();
    ctx.arc(0, 0, 50, 0, Math.PI * 2);
    ctx.fill();

    ctx.save();
    ctx.rotate(t * 0.9);
    ctx.strokeStyle = "#fde047";
    ctx.lineWidth = 1.8;
    ctx.setLineDash([5, 4]);
    ctx.beginPath();
    ctx.arc(0, 0, 36, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();

    const coinGrad = ctx.createLinearGradient(-26, -26, 26, 26);
    coinGrad.addColorStop(0, "#1975a3");
    coinGrad.addColorStop(0.55, "#146187");
    coinGrad.addColorStop(1, "#082f49");
    ctx.fillStyle = coinGrad;
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.arc(0, 0, 29, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.font = "28px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(icons[code] || "✦", 0, 2);
    ctx.restore();
  };

  // Sequential Timeline State Machine: Act 1 -> Act 2
  let phase = "idle"; // "act1" | "act2" | "idle"
  let phaseStart = 0;
  let rafId = null;
  let repeatTimer = null;

  const setBanner = (text, visible) => {
    if (!banner) return;
    if (visible && text) {
      banner.textContent = text;
      banner.classList.add("active");
    } else {
      banner.classList.remove("active");
    }
  };

  const ACT1_MS = 5800;
  const ACT2_MS = 6600;
  const showcaseEase = (u) => u + 0.11 * Math.sin(Math.PI * 2 * u);
  const flightRibbon = [];
  const fgBokeh = Array.from({ length: 7 }, (_, idx) => ({
    rx: (idx + 0.5) / 7,
    ry: 0.25 + ((idx * 37) % 50) / 100,
    rad: 22 + (idx % 4) * 11,
    speed: 1.4 + (idx % 3) * 0.55,
    gold: idx % 2 === 0,
  }));

  const drawCinemaAtmosphere = (u, cx, cy, sc, mode, tSec) => {
    const env = Math.sin(Math.max(0, Math.min(1, u)) * Math.PI);
    if (env <= 0.01) return;

    // 1. Subtle Stage Vignette Band raising contrast across center spotlight
    ctx.save();
    ctx.globalAlpha = env * 0.85;
    const band = ctx.createLinearGradient(0, height * 0.2, 0, height * 0.82);
    const tint =
      mode === "lion_dance"
        ? "rgba(254, 226, 226, 0.24)"
        : mode === "summer_balloon"
          ? "rgba(224, 242, 254, 0.28)"
          : mode === "lantern_carp"
            ? "rgba(254, 243, 199, 0.28)"
            : mode === "newyear_gala"
              ? "rgba(224, 231, 255, 0.26)"
              : "rgba(241, 245, 249, 0.24)";
    band.addColorStop(0, "rgba(255, 255, 255, 0)");
    band.addColorStop(0.5, tint);
    band.addColorStop(1, "rgba(255, 255, 255, 0)");
    ctx.fillStyle = band;
    ctx.fillRect(0, height * 0.18, width, height * 0.66);

    // 2. Volumetric Stage Floor Reflection Glow beneath character
    const spot = ctx.createRadialGradient(cx, cy + 52 * sc * 0.45, 8, cx, cy + 52 * sc * 0.45, 110 * sc * 0.5);
    spot.addColorStop(0, "rgba(254, 240, 138, 0.48)");
    spot.addColorStop(0.55, "rgba(224, 194, 92, 0.18)");
    spot.addColorStop(1, "rgba(224, 194, 92, 0)");
    ctx.fillStyle = spot;
    ctx.beginPath();
    ctx.ellipse(cx, cy + 52 * sc * 0.45, 110 * sc * 0.5, 26 * sc * 0.5, 0, 0, Math.PI * 2);
    ctx.fill();

    // 3. Silky Motion Aurora Comet Ribbon behind flight trajectory
    if (flightRibbon.length > 3) {
      for (let pass = 0; pass < 2; pass += 1) {
        ctx.strokeStyle = pass === 0 ? "rgba(254, 240, 138, 0.34)" : "rgba(255, 255, 255, 0.48)";
        ctx.lineWidth = pass === 0 ? 12 : 4;
        ctx.lineCap = "round";
        ctx.beginPath();
        for (let i = 0; i < flightRibbon.length; i += 1) {
          const pt = flightRibbon[i];
          const py = pt.y + (pass === 0 ? 6 : -4);
          if (i === 0) ctx.moveTo(pt.x, py);
          else ctx.lineTo(pt.x, py);
        }
        ctx.stroke();
      }
    }
    ctx.restore();

    // Return env for foreground DoF bokeh pass after character draw
    return env * (0.45 + 0.15 * Math.sin(tSec * 2));
  };

  const drawForegroundBokeh = (opacity, tSec) => {
    if (!opacity || opacity <= 0.01) return;
    ctx.save();
    for (const b of fgBokeh) {
      const bx = ((b.rx * width + tSec * 75 * b.speed) % (width + 120)) - 60;
      const by = b.ry * height + Math.sin(tSec * 1.4 + b.rx * 9) * 18;
      const bGrad = ctx.createRadialGradient(bx, by, 1, bx, by, b.rad);
      bGrad.addColorStop(0, b.gold ? `rgba(254, 240, 138, ${opacity * 0.48})` : `rgba(186, 230, 253, ${opacity * 0.45})`);
      bGrad.addColorStop(1, "rgba(255, 255, 255, 0)");
      ctx.fillStyle = bGrad;
      ctx.beginPath();
      ctx.arc(bx, by, b.rad, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  };

  const tick = (now) => {
    ctx.clearRect(0, 0, width, height);
    const tSec = now / 1000;

    const act1Scale = width < 640 ? 1.35 : Math.min(2.35, Math.max(1.85, width / 650));
    const act2Scale = width < 640 ? 1.15 : Math.min(2.15, Math.max(1.75, width / 700));
    let fgOpacity = 0;

    if (phase === "act1") {
      const elapsed = now - phaseStart;
      const u = Math.min(1, elapsed / ACT1_MS);
      const pos = showcaseEase(u);
      const x = -220 + (width + 460) * pos;
      const centerHop = Math.exp(-Math.pow((pos - 0.5) * 4.5, 2)) * -30;
      const y = height * 0.5 + Math.sin(pos * Math.PI * 5) * 18 + centerHop;

      flightRibbon.push({ x: x - 42 * act1Scale, y: y + 4 });
      if (flightRibbon.length > 22) flightRibbon.shift();
      fgOpacity = drawCinemaAtmosphere(u, x, y, act1Scale, act1Code, tSec);
      drawTrail();

      ctx.save();
      ctx.translate(x, y);
      drawMedallionCrest(act1Code, tSec, act1Scale);
      ctx.restore();
      spawnTrail(x, y + 10, act1Code, act1Scale);

      if (u >= 1) {
        flightRibbon.length = 0;
        if (act2Code && act2Code !== "none") {
          phase = "act2";
          phaseStart = now;
          setBanner(act2Label, true);
        } else {
          phase = "idle";
          setBanner("", false);
        }
      }
    } else if (phase === "act2") {
      const elapsed = now - phaseStart;
      const u = Math.min(1, elapsed / ACT2_MS);
      const pos = showcaseEase(u);
      const x = -340 + (width + 680) * pos;
      const y = height * 0.49 + Math.sin(pos * Math.PI * 3.5) * 22;

      const tailShift = act2Code === "santa" ? 82 * act2Scale : 34 * act2Scale;
      flightRibbon.push({ x: x - tailShift, y: y + 8 });
      if (flightRibbon.length > 26) flightRibbon.shift();
      fgOpacity = drawCinemaAtmosphere(u, x, y, act2Scale, act2Code, tSec);
      drawTrail();

      ctx.save();
      ctx.translate(x, y);
      drawMedallionCrest(act2Code, tSec, act2Scale);
      ctx.restore();
      spawnTrail(x, y + 12, act2Code, act2Scale);

      if (u >= 1) {
        flightRibbon.length = 0;
        phase = "idle";
        setBanner("", false);
        if (repeatSec > 0) {
          clearTimeout(repeatTimer);
          repeatTimer = setTimeout(startParade, repeatSec * 1000);
        }
      }
    } else {
      drawTrail();
    }

    drawForegroundBokeh(fgOpacity, tSec);

    if (phase !== "idle" || trail.length > 0) {
      rafId = requestAnimationFrame(tick);
    } else {
      rafId = null;
    }
  };

  const startParade = () => {
    if (document.hidden) return;
    clearTimeout(repeatTimer);
    flightRibbon.length = 0;
    if (act1Code && act1Code !== "none") {
      phase = "act1";
      phaseStart = performance.now();
      setBanner(act1Label, true);
    } else if (act2Code && act2Code !== "none") {
      phase = "act2";
      phaseStart = performance.now();
      setBanner(act2Label, true);
    } else {
      return;
    }
    if (!rafId) rafId = requestAnimationFrame(tick);
  };

  const comboKey = `${act1Code}:${act2Code}`;
  const isHomePage = window.location.pathname === "/";

  const readSeenCombos = () => {
    try {
      const raw = sessionStorage.getItem("bl_parade_seen_v1");
      const parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed : [];
    } catch (_) {
      return [];
    }
  };

  const markComboSeen = () => {
    try {
      const list = readSeenCombos();
      if (!list.includes(comboKey)) {
        list.push(comboKey);
        sessionStorage.setItem("bl_parade_seen_v1", JSON.stringify(list));
      }
    } catch (_) {
      // Ignore storage restrictions
    }
  };

  window.replayBaoLongParade = startParade;

  // Auto-perform strictly once per session on Homepage without repeating across pages
  if (isHomePage && !readSeenCombos().includes(comboKey)) {
    markComboSeen();
    const preloaderEl = document.getElementById("bl-preloader");
    const hasPreloaderDelay = preloaderEl && !preloaderEl.classList.contains("is-done");
    setTimeout(startParade, hasPreloaderDelay ? 850 : 250);
  }
})();
