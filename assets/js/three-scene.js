/* ============================================================
   three-scene.js — Homepage 3D hero (v2)
   Rotating wireframe sphere + orbit rings + satellites +
   particle field + drag-to-rotate + mouse parallax.
   Graceful fallback: reduced-motion, no WebGL, or CDN failure
   → CSS floating-orb fallback (set on .hero-visual.no-webgl).
   ============================================================ */
(function () {
  "use strict";

  var host = document.querySelector(".hero-visual");
  if (!host) return;

  var reduced = window.KD && KD.reducedMotion ? KD.reducedMotion() : false;

  function useFallback() { host.classList.add("no-webgl"); }

  if (reduced) { useFallback(); return; }
  if (typeof window.THREE === "undefined") { useFallback(); return; }

  var canvas = document.getElementById("hero-canvas");
  if (!canvas) { useFallback(); return; }

  try {
    var renderer = new THREE.WebGLRenderer({ canvas: canvas, alpha: true, antialias: true });
    if (!renderer.getContext()) throw new Error("no webgl");
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
    camera.position.set(0, 0, 7.4);

    /* --- Core group: sphere + rings --- */
    var group = new THREE.Group();
    scene.add(group);

    var icoGeo = new THREE.IcosahedronGeometry(2.25, 1);
    var wire = new THREE.LineSegments(
      new THREE.WireframeGeometry(icoGeo),
      new THREE.LineBasicMaterial({ color: 0x2463EB, transparent: true, opacity: 0.55 })
    );
    group.add(wire);

    /* Inner translucent core */
    var core = new THREE.Mesh(
      new THREE.IcosahedronGeometry(1.5, 2),
      new THREE.MeshBasicMaterial({ color: 0x13B8C8, transparent: true, opacity: 0.10 })
    );
    group.add(core);

    /* Two orbit rings (tilted) */
    function makeRing(radius, color, opacity, tiltX, tiltZ) {
      var ring = new THREE.Mesh(
        new THREE.TorusGeometry(radius, 0.018, 8, 140),
        new THREE.MeshBasicMaterial({ color: color, transparent: true, opacity: opacity })
      );
      ring.rotation.x = tiltX;
      ring.rotation.z = tiltZ;
      return ring;
    }
    var ring1 = makeRing(3.0, 0x2463EB, 0.5, Math.PI / 2.15, 0.25);
    var ring2 = makeRing(3.45, 0x13B8C8, 0.4, Math.PI / 1.8, -0.5);
    group.add(ring1);
    group.add(ring2);

    /* Small satellites travelling the rings */
    var sat1 = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 12),
      new THREE.MeshBasicMaterial({ color: 0x2463EB }));
    var sat2 = new THREE.Mesh(new THREE.SphereGeometry(0.055, 12, 12),
      new THREE.MeshBasicMaterial({ color: 0x13B8C8 }));
    group.add(sat1);
    group.add(sat2);

    /* Node dots on the sphere */
    var nodeGeo = new THREE.BufferGeometry();
    var verts = icoGeo.getAttribute("position");
    var seen = {}, pts = [];
    for (var i = 0; i < verts.count; i++) {
      var x = verts.getX(i), y = verts.getY(i), z = verts.getZ(i);
      var k = x.toFixed(3) + "|" + y.toFixed(3) + "|" + z.toFixed(3);
      if (seen[k]) continue;
      seen[k] = 1;
      pts.push(new THREE.Vector3(x, y, z));
    }
    var nodeArr = new Float32Array(pts.length * 3);
    pts.forEach(function (p, idx) {
      nodeArr[idx * 3] = p.x; nodeArr[idx * 3 + 1] = p.y; nodeArr[idx * 3 + 2] = p.z;
    });
    nodeGeo.setAttribute("position", new THREE.BufferAttribute(nodeArr, 3));
    var nodes = new THREE.Points(nodeGeo, new THREE.PointsMaterial({
      color: 0x10284A, size: 0.07, transparent: true, opacity: 0.9
    }));
    group.add(nodes);

    /* --- Ambient particle field --- */
    var N = 210, pGeo = new THREE.BufferGeometry();
    var pArr = new Float32Array(N * 3);
    for (var j = 0; j < N; j++) {
      pArr[j * 3] = (Math.random() - 0.5) * 12;
      pArr[j * 3 + 1] = (Math.random() - 0.5) * 8.5;
      pArr[j * 3 + 2] = (Math.random() - 0.5) * 6 - 1.5;
    }
    pGeo.setAttribute("position", new THREE.BufferAttribute(pArr, 3));
    var particles = new THREE.Points(pGeo, new THREE.PointsMaterial({
      color: 0x2463EB, size: 0.045, transparent: true, opacity: 0.42
    }));
    scene.add(particles);

    scene.add(new THREE.AmbientLight(0xffffff, 0.9));

    /* --- Mouse parallax --- */
    var mx = 0, my = 0, tx = 0, ty = 0;
    window.addEventListener("mousemove", function (e) {
      mx = (e.clientX / window.innerWidth - 0.5);
      my = (e.clientY / window.innerHeight - 0.5);
    }, { passive: true });

    /* --- Drag to rotate (pointer events) --- */
    var dragging = false, lastX = 0, lastY = 0, dragVX = 0, dragVY = 0;
    canvas.style.cursor = "grab";
    canvas.addEventListener("pointerdown", function (e) {
      dragging = true;
      canvas.style.cursor = "grabbing";
      lastX = e.clientX; lastY = e.clientY;
      try { canvas.setPointerCapture(e.pointerId); } catch (err) {}
    });
    window.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      dragVX += (e.clientX - lastX) * 0.00035;
      dragVY += (e.clientY - lastY) * 0.00035;
      lastX = e.clientX; lastY = e.clientY;
    }, { passive: true });
    window.addEventListener("pointerup", function () {
      dragging = false;
      canvas.style.cursor = "grab";
    });
    window.addEventListener("pointercancel", function () {
      dragging = false;
      canvas.style.cursor = "grab";
    });

    /* --- Resize --- */
    function resize() {
      var w = host.clientWidth || 600, h = host.clientHeight || 420;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }
    window.addEventListener("resize", resize);
    resize();

    /* --- Render loop: pause when hidden or hero off-screen --- */
    var running = true, visible = true;
    document.addEventListener("visibilitychange", function () {
      running = !document.hidden;
      if (running) last = performance.now();
    });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (en) {
        visible = en[0].isIntersecting;
      }, { threshold: 0.05 }).observe(host);
    }

    var clock = new THREE.Clock();
    var last = performance.now();
    var a1 = 0.4, a2 = 2.1;

    function tick(now) {
      requestAnimationFrame(tick);
      if (!running || !visible) return;
      if (now - last < 1000 / 40) return; /* cap ~40fps */
      var dt = Math.min(now - last, 50); last = now;
      var t = clock.getElapsedTime();

      group.rotation.y += dt * 0.00026;
      group.rotation.x = Math.sin(t * 0.22) * 0.12;

      /* drag inertia */
      group.rotation.y += dragVX;
      group.rotation.x += dragVY;
      dragVX *= 0.94; dragVY *= 0.94;

      ring1.rotation.z += dt * 0.00016;
      ring2.rotation.z -= dt * 0.00011;
      a1 += dt * 0.0009; a2 -= dt * 0.0013;
      sat1.position.set(Math.cos(a1) * 3.0, 0, Math.sin(a1) * 3.0);
      sat1.rotation.set(ring1.rotation.x, 0, 0);
      sat1.position.y = Math.sin(a1) * 3.0 * Math.cos(ring1.rotation.x) * 0.45;
      sat2.position.set(Math.cos(a2) * 3.45, 0, Math.sin(a2) * 3.45);
      sat2.rotation.set(ring2.rotation.x, 0, 0);
      sat2.position.y = Math.sin(a2) * 3.45 * Math.cos(ring2.rotation.x) * 0.5;

      core.scale.setScalar(1 + Math.sin(t * 1.35) * 0.04);
      particles.rotation.y += dt * 0.00006;

      tx += (mx - tx) * 0.045;
      ty += (my - ty) * 0.045;
      camera.position.x = tx * 0.7;
      camera.position.y = -ty * 0.55;
      camera.lookAt(0, 0, 0);

      renderer.render(scene, camera);
    }
    requestAnimationFrame(tick);

    /* Verify a frame actually rendered; otherwise fall back */
    setTimeout(function () {
      try {
        if (!renderer.info.render.frame) useFallback();
      } catch (e) { useFallback(); }
    }, 1200);
  } catch (err) {
    useFallback();
  }
})();
