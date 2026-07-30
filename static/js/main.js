/* ===== Wanderlust — interactions: 3D globe, tilt, counters, reveal ===== */
(function () {
  "use strict";

  /* --- Navbar shrink on scroll --- */
  var navbar = document.getElementById("navbar");
  if (navbar) {
    window.addEventListener("scroll", function () {
      navbar.classList.toggle("scrolled", window.scrollY > 40);
    });
  }

  /* --- Mobile menu toggle --- */
  var toggle = document.getElementById("navToggle");
  var links = document.getElementById("navLinks");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      links.classList.toggle("open");
    });
  }

  /* --- Scroll reveal via IntersectionObserver --- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* --- Animated counters --- */
  function runCounter(el) {
    var target = parseInt(el.getAttribute("data-count"), 10) || 0;
    var dur = 1400, start = null;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var val = Math.floor(p * target);
      el.textContent = val >= 1000 ? (val / 1000).toFixed(val >= 10000 ? 0 : 1) + "k" : val;
      if (p < 1) requestAnimationFrame(step);
      else el.textContent = target >= 1000 ? (target / 1000).toFixed(target >= 10000 ? 0 : 1) + "k" : target;
    }
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { runCounter(e.target); cio.unobserve(e.target); }
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { cio.observe(el); });
  } else {
    counters.forEach(runCounter);
  }

  /* --- 3D tilt cards --- */
  if (window.VanillaTilt) {
    VanillaTilt.init(document.querySelectorAll("[data-tilt]"), {
      speed: 400, glare: true, "max-glare": 0.18, scale: 1.02
    });
  }

  /* --- 3D rotating globe (Three.js wireframe) --- */
  var canvas = document.getElementById("globe");
  if (canvas && window.THREE) {
    try { initGlobe(canvas); } catch (err) { /* fail silently */ }
  }

  function initGlobe(canvas) {
    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(45, 1, 0.1, 1000);
    camera.position.z = 3.2;

    var renderer = new THREE.WebGLRenderer({ canvas: canvas, alpha: true, antialias: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    var globe = new THREE.Group();

    // Wireframe sphere
    var sphere = new THREE.Mesh(
      new THREE.SphereGeometry(1, 34, 34),
      new THREE.MeshBasicMaterial({ color: 0xffffff, wireframe: true, transparent: true, opacity: 0.28 })
    );
    globe.add(sphere);

    // Glowing points on the surface
    var count = 700, positions = new Float32Array(count * 3);
    for (var i = 0; i < count; i++) {
      var phi = Math.acos(2 * Math.random() - 1);
      var theta = 2 * Math.PI * Math.random();
      positions[i * 3]     = 1.02 * Math.sin(phi) * Math.cos(theta);
      positions[i * 3 + 1] = 1.02 * Math.cos(phi);
      positions[i * 3 + 2] = 1.02 * Math.sin(phi) * Math.sin(theta);
    }
    var geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    var points = new THREE.Points(geo, new THREE.PointsMaterial({
      color: 0xffd166, size: 0.02, transparent: true, opacity: 0.9
    }));
    globe.add(points);

    globe.rotation.z = 0.4;
    scene.add(globe);

    function resize() {
      var w = canvas.clientWidth, h = canvas.clientHeight;
      if (w === 0 || h === 0) return;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }
    window.addEventListener("resize", resize);
    resize();

    (function animate() {
      requestAnimationFrame(animate);
      globe.rotation.y += 0.0025;
      renderer.render(scene, camera);
    })();
  }
})();
